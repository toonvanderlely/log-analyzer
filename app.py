from flask import Flask, request, render_template, jsonify, flash, redirect, url_for
import os
import re
from collections import defaultdict
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'log', 'txt'}
MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50MB max file size

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_CONTENT_LENGTH

# Create uploads directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Regex om timestamps te herkennen (dd-mm-yyyy HH:MM:SS.mmm)
TIMESTAMP_RE = re.compile(r"(\d{2}-\d{2}-\d{4} \d{2}:\d{2}:\d{2}\.\d+)")

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def parse_timestamp(line: str):
    """Haal timestamp uit een logregel (of None als niet aanwezig)."""
    match = TIMESTAMP_RE.search(line)
    if match:
        try:
            return datetime.strptime(match.group(1), "%d-%m-%Y %H:%M:%S.%f")
        except ValueError:
            return None
    return None

def normalize_line(line: str) -> str:
    """Maak een patroon door variabele stukken te vervangen."""
    line = re.sub(r"\d+\.\d+\.\d+\.\d+", "<IP>", line)  # IP-adressen
    line = re.sub(r"\d+", "<NUM>", line)                # getallen
    return line.strip()

def analyze_log_file(filepath: str, top_n: int = 10):
    """Analyze log file and return results."""
    stats = defaultdict(lambda: {
        "count": 0,
        "first": None,
        "last": None
    })
    
    errors = []
    warnings = []
    total_lines = 0
    
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                total_lines += 1
                if not line.strip():
                    continue

                ts = parse_timestamp(line)
                norm = normalize_line(line)

                stats[norm]["count"] += 1
                if ts:
                    if stats[norm]["first"] is None or ts < stats[norm]["first"]:
                        stats[norm]["first"] = ts
                    if stats[norm]["last"] is None or ts > stats[norm]["last"]:
                        stats[norm]["last"] = ts
                
                # Check for errors and warnings
                if re.search(r"error|fail|exception|critical", line, re.IGNORECASE):
                    errors.append(line.strip())
                elif re.search(r"warn", line, re.IGNORECASE):
                    warnings.append(line.strip())

        # Sort patterns by count
        sorted_patterns = sorted(stats.items(), key=lambda x: x[1]["count"], reverse=True)
        
        # Format results
        patterns = []
        for pattern, info in sorted_patterns[:top_n]:
            duration = None
            if info["first"] and info["last"]:
                duration = str(info["last"] - info["first"])
            
            patterns.append({
                "pattern": pattern,
                "count": info["count"],
                "first": info["first"].strftime("%d-%m-%Y %H:%M:%S.%f")[:-3] if info["first"] else None,
                "last": info["last"].strftime("%d-%m-%Y %H:%M:%S.%f")[:-3] if info["last"] else None,
                "duration": duration
            })
        
        return {
            "success": True,
            "total_lines": total_lines,
            "patterns": patterns,
            "errors": errors[:50],  # Limit to first 50 errors
            "warnings": warnings[:50],  # Limit to first 50 warnings
            "error_count": len(errors),
            "warning_count": len(warnings)
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(request.url)
    
    file = request.files['file']
    if file.filename == '':
        flash('No file selected')
        return redirect(request.url)
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Analyze the file
        results = analyze_log_file(filepath)
        
        # Clean up the uploaded file
        try:
            os.remove(filepath)
        except:
            pass
        
        return jsonify(results)
    else:
        return jsonify({"success": False, "error": "Invalid file type. Please upload .log or .txt files."})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)

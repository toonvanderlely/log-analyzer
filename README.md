# 📊 Log Analyzer Web Application

A modern web interface for analyzing log files, built with Flask and featuring a beautiful, responsive design.

## ✨ Features

- **Drag & Drop Upload**: Easy file upload with drag and drop support
- **Pattern Analysis**: Identifies the most common log patterns with timestamps
- **Error Detection**: Automatically finds errors, exceptions, and critical issues
- **Warning Detection**: Identifies warning messages in your logs
- **Duration Tracking**: Shows when patterns first and last occurred
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **Real-time Analysis**: Fast processing with progress indicators

## 🚀 Quick Start

### Option 1: Using the startup script (Recommended)
```bash
./start.sh
```

### Option 2: Manual startup
```bash
# Activate virtual environment
source venv/bin/activate

# Start the Flask application
python app.py
```

### Option 3: Using Python directly
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## 🌐 Usage

1. **Start the server** using one of the methods above
2. **Open your browser** and go to `http://localhost:5001`
3. **Upload a log file** by dragging and dropping or clicking to browse
4. **Click "Analyze Log File"** to process your log
5. **View results** including patterns, errors, and warnings

## 📁 Supported File Types

- `.log` files
- `.txt` files
- Maximum file size: 50MB

## 🛠️ Technical Details

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **File Processing**: Real-time analysis with pattern normalization
- **Security**: Secure file upload with validation
- **Performance**: Optimized for large log files

## 📊 Analysis Features

### Pattern Recognition
- Normalizes variable parts (numbers, IP addresses) to `<NUM>` and `<IP>`
- Groups similar log entries together
- Shows frequency and time span for each pattern

### Error Detection
- Identifies lines containing: error, fail, exception, critical
- Case-insensitive matching
- Shows up to 50 most recent errors

### Warning Detection
- Identifies lines containing: warn
- Case-insensitive matching
- Shows up to 50 most recent warnings

### Timestamp Analysis
- Parses timestamps in format: `dd-mm-yyyy HH:MM:SS.mmm`
- Calculates duration between first and last occurrence
- Shows start and end times for patterns

## 🔧 Configuration

The application can be configured by modifying `app.py`:

- **Upload folder**: Change `UPLOAD_FOLDER` variable
- **File size limit**: Modify `MAX_CONTENT_LENGTH`
- **Allowed extensions**: Update `ALLOWED_EXTENSIONS`
- **Server settings**: Modify host, port, and debug settings

## 📱 Mobile Support

The interface is fully responsive and works great on:
- Desktop computers
- Tablets
- Mobile phones

## 🎨 Design Features

- Modern gradient backgrounds
- Smooth animations and transitions
- Intuitive drag and drop interface
- Clean, readable typography
- Professional color scheme
- Loading indicators and progress feedback

## 🚨 Troubleshooting

### Port already in use
If port 5001 is already in use, modify the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5002)  # Change to 5002 or another port
```

### File upload issues
- Ensure your file is under 50MB
- Check that the file has a `.log` or `.txt` extension
- Try refreshing the page if upload fails

### Python environment issues
- Make sure you're using Python 3.7 or higher
- Use the virtual environment to avoid package conflicts
- Reinstall requirements if needed: `pip install -r requirements.txt`

## 📄 License

This project is open source and available under the MIT License.

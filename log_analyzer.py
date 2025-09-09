import re
from collections import defaultdict
from datetime import datetime

# Regex om timestamps te herkennen (uit jouw logfile: dd-mm-yyyy HH:MM:SS.mmm)
TIMESTAMP_RE = re.compile(r"(\d{2}-\d{2}-\d{4} \d{2}:\d{2}:\d{2}\.\d+)")

def parse_timestamp(line: str):
    """Haal timestamp uit een logregel (of None als niet aanwezig)."""
    match = TIMESTAMP_RE.search(line)
    if match:
        return datetime.strptime(match.group(1), "%d-%m-%Y %H:%M:%S.%f")
    return None

def normalize_line(line: str) -> str:
    """Maak een patroon door variabele stukken te vervangen."""
    line = re.sub(r"\d+\.\d+\.\d+\.\d+", "<IP>", line)  # IP-adressen
    line = re.sub(r"\d+", "<NUM>", line)                # getallen
    return line.strip()

def summarize_log(filepath: str, top_n: int = 10):
    # Opslag: patroon -> info
    stats = defaultdict(lambda: {
        "count": 0,
        "first": None,
        "last": None
    })

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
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

    # Sorteer op aantal
    sorted_patterns = sorted(stats.items(), key=lambda x: x[1]["count"], reverse=True)

    print("\n=== Top {} patronen met duur ===".format(top_n))
    for pattern, info in sorted_patterns[:top_n]:
        duration = None
        if info["first"] and info["last"]:
            duration = info["last"] - info["first"]
        print(f"[{info['count']}x] {pattern}")
        if duration:
            print(f"    Start: {info['first']}  Eind: {info['last']}  Duur: {duration}")

if __name__ == "__main__":
    
    logfile = "adw-p-b-rds-136_lely004_3.log"
    summarize_log(logfile, top_n=10)

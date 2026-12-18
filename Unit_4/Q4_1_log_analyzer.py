# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

from collections import Counter
from datetime import datetime
from pathlib import Path

folder = Path(__file__).parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

if not log_file.exists():
    sample = []
    levels = ["INFO", "WARNING", "ERROR"]
    for i in range(24):
        sample.append(f"2026-12-18 09:{i:02d}:00 {levels[i % 3]} Sample server event number {i + 1}")
    with open(log_file, "w", encoding="utf-8") as f:
        f.write("\\n".join(sample) + "\\n")

with open(log_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

words = []
counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
for line in lines:
    words.extend(line.split())
    for level in counts:
        if f" {level} " in line:
            counts[level] += 1

top_words = Counter(w.strip(".,:;!?").lower() for w in words).most_common(5)
characters = sum(len(line) for line in lines)
report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {characters}",
    f"INFO: {counts['INFO']}",
    f"WARNING: {counts['WARNING']}",
    f"ERROR: {counts['ERROR']}",
    f"Top 5 words: {top_words}"
]
with open(report_file, "w", encoding="utf-8") as f:
    f.write("\\n".join(report))
with open(audit_file, "a", encoding="utf-8") as f:
    f.write("Executed: " + datetime.now().isoformat(timespec="seconds") + "\\n")
print("\\n".join(report))
print("Saved report.txt and updated audit.txt")

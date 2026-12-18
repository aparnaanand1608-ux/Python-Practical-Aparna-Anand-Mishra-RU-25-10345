# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

import csv, json
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict

folder = Path(__file__).parent
rows = []
with open(folder / "students.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = float(input("Enter minimum score threshold (default 60): ") or 60)
cleaned = [r for r in rows if r["Score"] >= threshold]
scores = [r["Score"] for r in rows]
groups = defaultdict(list)
for row in rows:
    groups[row["Branch"]].append(row["Score"])

summary = {
    "count": len(rows), "mean": round(sum(scores) / len(scores), 2),
    "min": min(scores), "max": max(scores),
    "count_per_branch": {k: len(v) for k, v in groups.items()}
}
with open(folder / "students.json", "w", encoding="utf-8") as f:
    json.dump({"summary": summary, "records": cleaned}, f, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(folder / "students.xml", encoding="utf-8", xml_declaration=True)

html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:25px}table{border-collapse:collapse}",
        "th,td{border:1px solid #888;padding:8px}th{background:#dce8f5}",
        "</style></head><body><h2>Filtered Student Report</h2><table>"]
html.append("<tr>" + "".join(f"<th>{k}</th>" for k in cleaned[0]) + "</tr>")
for row in cleaned:
    html.append("<tr>" + "".join(f"<td>{v}</td>" for v in row.values()) + "</tr>")
html.append("</table></body></html>")
(folder / "students.html").write_text("\\n".join(html), encoding="utf-8")

print("Summary:", summary)
print("Filtered records:", len(cleaned))
print("Created students.json, students.xml and students.html")

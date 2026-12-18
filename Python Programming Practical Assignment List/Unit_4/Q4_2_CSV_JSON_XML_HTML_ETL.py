# Name: __________  Roll No: __________  Unit: 4  Question: 4.2
import csv, json
import xml.etree.ElementTree as ET
from html import escape

records = [
    [1, "Aman", "CSE", 85, "Pass"], [2, "Riya", "ECE", 72, "Pass"],
    [3, "Karan", "CSE", 91, "Pass"], [4, "Neha", "ME", 45, "Fail"],
    [5, "Raj", "ECE", 66, "Pass"], [6, "Sara", "CSE", 78, "Pass"],
    [7, "Dev", "ME", 55, "Pass"], [8, "Maya", "ECE", 88, "Pass"],
    [9, "Ish", "CSE", 39, "Fail"], [10, "Tina", "ME", 95, "Pass"]
]
fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(fields)
    writer.writerows(records)

with open("students.csv", newline="") as f:
    data = list(csv.DictReader(f))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

scores = [r["Score"] for r in data]
print("Count:", len(scores), "Mean:", sum(scores) / len(scores),
      "Min:", min(scores), "Max:", max(scores))

groups = {}
for row in data:
    groups.setdefault(row["Branch"], []).append(row["Score"])
for branch, values in groups.items():
    print(branch, "count =", len(values), "average =", sum(values) / len(values))

clean = [r for r in data if r["Score"] >= 60]
with open("students.json", "w") as f:
    json.dump(clean, f, indent=4)

root = ET.Element("Students")
for row in clean:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="unicode", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in row.values()) + "</tr>"
    for row in clean
)
html = """<html><head><style>
body{font-family:Arial} table{border-collapse:collapse}
td,th{border:1px solid #777;padding:8px} th{background:#ddd}
</style></head><body><h2>Student Score Report</h2>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + html_rows + "</table></body></html>"
with open("students.html", "w") as f:
    f.write(html)

print("Exported students.json, students.xml and students.html")

# Name: __________  Roll No: __________  Unit: 4  Question: 4.1
from collections import Counter
from datetime import datetime

sample = [
    "2026-12-01 09:00 INFO Server started successfully",
    "2026-12-01 09:01 INFO User login successful",
    "2026-12-01 09:02 WARNING High memory usage",
    "2026-12-01 09:03 ERROR Database connection failed",
    "2026-12-01 09:04 INFO Request received",
    "2026-12-01 09:05 INFO Request completed",
    "2026-12-01 09:06 WARNING CPU usage high",
    "2026-12-01 09:07 ERROR File not found",
    "2026-12-01 09:08 INFO Backup started",
    "2026-12-01 09:09 INFO Backup completed",
    "2026-12-01 09:10 WARNING Disk space low",
    "2026-12-01 09:11 INFO User logout",
    "2026-12-01 09:12 ERROR Network timeout",
    "2026-12-01 09:13 INFO Server running",
    "2026-12-01 09:14 INFO Request received",
    "2026-12-01 09:15 WARNING Slow response",
    "2026-12-01 09:16 ERROR Service unavailable",
    "2026-12-01 09:17 INFO Cache cleared",
    "2026-12-01 09:18 INFO Server running",
    "2026-12-01 09:19 INFO Task completed"
]

with open("server.log", "w") as f:
    f.write("\n".join(sample) + "\n")

with open("server.log", "r") as f:
    lines = f.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []
for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1
    words.extend(word.strip(".,:;!?").lower() for word in line.split())

report = [
    "SERVER LOG ANALYSIS",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    f"Severity counts: {severity}",
    f"Top 5 words: {Counter(words).most_common(5)}"
]
with open("report.txt", "w") as f:
    f.write("\n".join(report))

with open("audit.txt", "a") as f:
    f.write("Executed at: " + datetime.now().isoformat(timespec="seconds") + "\n")

print("\n".join(report))
print("Created server.log, report.txt and audit.txt")

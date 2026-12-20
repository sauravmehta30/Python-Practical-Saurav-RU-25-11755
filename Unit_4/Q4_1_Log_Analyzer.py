
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 4
# Question: 4.1

from datetime import datetime
from collections import Counter

# Generate sample log file
logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:05:00 INFO User logged in",
    "2026-12-20 09:10:00 WARNING High memory usage",
    "2026-12-20 09:15:00 ERROR Database connection failed",
    "2026-12-20 09:20:00 INFO Request received",
    "2026-12-20 09:25:00 INFO Server running normally",
    "2026-12-20 09:30:00 WARNING Disk space low",
    "2026-12-20 09:35:00 ERROR File not found",
    "2026-12-20 09:40:00 INFO User logged out",
    "2026-12-20 09:45:00 INFO Backup completed",
    "2026-12-20 09:50:00 WARNING CPU usage high",
    "2026-12-20 09:55:00 ERROR Network connection failed",
    "2026-12-20 10:00:00 INFO Server checked",
    "2026-12-20 10:05:00 INFO Data saved",
    "2026-12-20 10:10:00 WARNING Slow response",
    "2026-12-20 10:15:00 ERROR Access denied",
    "2026-12-20 10:20:00 INFO Process completed",
    "2026-12-20 10:25:00 INFO User logged in",
    "2026-12-20 10:30:00 ERROR Server error detected",
    "2026-12-20 10:35:00 INFO System running"
]

with open("server.log", "w") as file:
    file.write("\n".join(logs))

# Read log file
with open("server.log", "r") as file:
    lines = file.readlines()

total_lines = len(lines)
total_words = 0
total_chars = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

for line in lines:
    words = line.split()
    total_words += len(words)
    total_chars += len(line)

    for level in severity:
        if level in words:
            severity[level] += 1

    all_words.extend(
        word.lower().strip(".,:!?") for word in words
    )

top_words = Counter(all_words).most_common(5)

# Generate report
report = f"""
========== SERVER LOG REPORT ==========

Total Lines: {total_lines}
Total Words: {total_words}
Total Characters: {total_chars}

Severity Report:
INFO: {severity['INFO']}
WARNING: {severity['WARNING']}
ERROR: {severity['ERROR']}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

with open("report.txt", "w") as file:
    file.write(report)

# Append audit log
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved successfully in report.txt")
print("Audit log updated successfully!")

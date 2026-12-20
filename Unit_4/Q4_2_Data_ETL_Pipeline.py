
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
import statistics

# Create CSV file
records = [
    [1, "Rahul", "CSE", 85, "Pass"],
    [2, "Aman", "IT", 72, "Pass"],
    [3, "Ravi", "CSE", 45, "Pass"],
    [4, "Priya", "ECE", 92, "Pass"],
    [5, "Neha", "IT", 38, "Fail"],
    [6, "Karan", "ECE", 78, "Pass"],
    [7, "Anjali", "CSE", 95, "Pass"],
    [8, "Vikas", "IT", 55, "Pass"],
    [9, "Pooja", "ECE", 88, "Pass"],
    [10, "Amit", "CSE", 30, "Fail"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(records)

# Read CSV file
data = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        data.append(row)

# Calculate statistics
scores = [row["Score"] for row in data]

print("--- SUMMARY STATISTICS ---")
print("Mean:", statistics.mean(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Total Records:", len(data))

print("\n--- BRANCH WISE COUNT ---")

branches = {}

for row in data:
    branch = row["Branch"]
    branches[branch] = branches.get(branch, 0) + 1

for branch, count in branches.items():
    print(branch, ":", count)

# Filter students scoring 60 or above
filtered = [row for row in data if row["Score"] >= 60]

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered, file, indent=4)

# Export XML
root = ET.Element("Students")

for row in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="unicode", xml_declaration=True)

# Export HTML
with open("report.html", "w") as file:
    file.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    table {border-collapse: collapse; width: 80%;}
    th, td {border: 1px solid black; padding: 10px;}
    th {background-color: lightblue;}
    </style>
    </head>
    <body>
    <h2>Student Performance Report</h2>
    <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th>
    <th>Score</th><th>Status</th></tr>
    """)

    for row in filtered:
        file.write("<tr>")
        for key in ["ID", "Name", "Branch", "Score", "Status"]:
            file.write(f"<td>{row[key]}</td>")
        file.write("</tr>")

    file.write("</table></body></html>")

print("\nFiltered Records:", len(filtered))
print("CSV, JSON, XML and HTML files created successfully!")

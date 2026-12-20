
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    "Name": [
        "Rahul", "Aman", "Ravi", "Priya", "Neha",
        "Karan", "Anjali", "Vikas", "Pooja", "Amit",
        "Rohit", "Sneha", "Arjun", "Simran", "Varun",
        "Meena", "Raj", "Kavya", "Mohit", "Riya"
    ],
    "Math": [90, 75, 45, 88, 65, 92, 95, 55, 80, 35,
             78, 85, 60, 72, 89, 94, 50, 68, 82, 91],
    "Science": [85, 80, 50, 90, 70, 88, 96, 60, 82, 40,
                75, 89, 65, 78, 85, 92, 55, 72, 84, 95],
    "English": [88, 70, 55, 92, 75, 85, 90, 65, 78, 45,
                80, 87, 68, 74, 90, 93, 60, 76, 86, 89],
    "Computer": [95, 85, 60, 94, 72, 90, 98, 68, 88, 50,
                 82, 91, 70, 80, 92, 96, 65, 78, 89, 94],
    "Agriculture": [80, 78, 48, 85, 68, 92, 94, 58, 84, 38,
                    76, 88, 62, 75, 87, 95, 52, 70, 83, 90]
}

df = pd.DataFrame(data)

subjects = ["Math", "Science", "English", "Computer", "Agriculture"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

# Assign grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("--- STUDENT PERFORMANCE REPORT ---")
print(df)

# Subject averages
averages = df[subjects].mean()

print("\nSubject Averages:")
print(averages)

# Grade distribution
grade_counts = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

# Chart 1: Bar Chart
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average Marks")

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("subject_bar.png", dpi=300)
plt.close()

# Chart 2: Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    explode=[0.1, 0, 0, 0, 0],
    startangle=90
)
plt.title("Grade Distribution")
plt.legend(grade_counts.index)
plt.tight_layout()
plt.savefig("grade_pie.png", dpi=300)
plt.close()

# Chart 3: Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black",
         label="Student Percentage")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nAll three charts saved successfully!")

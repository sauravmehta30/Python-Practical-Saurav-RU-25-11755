
# Name: Saurav Kumar
# ERP ID: RU-25-11755
# Unit: 1
# Question: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\nStudent", i + 1)
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    marks = tuple(float(input(f"Enter Subject {j+1} marks: ")) for j in range(4))

    students.append((roll, name, marks))

students = tuple(students)

results = []
subject_total = [0] * 4
pass_count = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(m >= 40 for m in marks):
        pass_count += 1

    for j in range(4):
        subject_total[j] += marks[j]

    results.append((name, total, percentage, grade))

    print(f"{name}: Total={total}, Percentage={percentage:.2f}%, Grade={grade}")

topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\n--- CLASS ANALYSIS ---")
print("Class Topper:", topper[0], "-", topper[2], "%")
print("Lowest Scorer:", lowest[0], "-", lowest[2], "%")

print("\nSubject-wise Averages:")
for i in range(4):
    print(f"Subject {i+1}: {subject_total[i]/n:.2f}")

print("Students Passed All Subjects:", pass_count)

ranked = tuple(sorted(results, key=lambda x: x[2], reverse=True))

print("\n--- RANKING ---")
for rank, student in enumerate(ranked, 1):
    print(rank, student[0], "-", f"{student[2]:.2f}%")

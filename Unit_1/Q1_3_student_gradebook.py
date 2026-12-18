# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

students = []
n = int(input("Number of students: "))
for i in range(n):
    print(f"\\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (0-100): ")) for j in range(4))
    students.append((roll, name, marks))

results = []
subject_totals = [0] * 4
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    grade = "A" if percentage >= 80 else "B" if percentage >= 70 else "C" if percentage >= 60 else "D" if percentage >= 40 else "F"
    if all(m >= 40 for m in marks):
        passed_all += 1
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    results.append((roll, name, marks, total, percentage, grade))

ranked = sorted(results, key=lambda x: x[4], reverse=True)
print("\\nROLL   NAME             TOTAL  PERCENT  GRADE")
for r in ranked:
    print(f"{r[0]:<6} {r[1]:<16} {r[3]:>5.1f}  {r[4]:>6.2f}%   {r[5]}")
print("\\nTopper:", ranked[0][1], "-", ranked[0][4], "%")
print("Lowest scorer:", ranked[-1][1], "-", ranked[-1][4], "%")
print("Subject averages:", [round(x / n, 2) for x in subject_totals])
print("Students passing all subjects:", passed_all)
print("Ranked names:", tuple(r[1] for r in ranked))

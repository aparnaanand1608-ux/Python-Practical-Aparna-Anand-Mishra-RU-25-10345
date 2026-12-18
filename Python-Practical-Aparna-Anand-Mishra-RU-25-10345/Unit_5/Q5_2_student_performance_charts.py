# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).parent
subjects = ["Python", "Maths", "Java", "DBMS", "AI"]
students = []
for i in range(1, 26):
    marks = [((i * 7 + j * 13) % 51) + 45 for j in range(5)]
    students.append([f"Student_{i:02d}"] + marks)

df = pd.DataFrame(students, columns=["Name"] + subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
def grade(p):
    return "A" if p >= 85 else "B" if p >= 75 else "C" if p >= 65 else "D" if p >= 50 else "F"
df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(folder / "student_marks.csv", index=False)

averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.title("Average Marks per Subject")
plt.ylabel("Average marks")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.legend()
for bar, value in zip(bars, averages):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height()+1, f"{value:.1f}", ha="center")
plt.tight_layout()
plt.savefig(folder / "subject_averages.png", dpi=300)
plt.close()

grade_counts = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(7, 6))
explode = [0.08 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig(folder / "grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close()

print("Subject averages:")
print(averages.round(2))
print("\\nGrade distribution:")
print(grade_counts)
print("\\nSaved three chart PNG files.")

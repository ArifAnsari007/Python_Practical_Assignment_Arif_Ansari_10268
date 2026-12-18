# Name: __________  Roll No: __________  Unit: 5  Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Python": [78, 85, 92, 66, 74, 88, 59, 81, 95, 70, 62, 77, 84, 90, 55, 68, 73, 86, 72, 80],
}

data.update({
    "Java": [80, 79, 88, 70, 75, 91, 60, 83, 89, 72, 65, 78, 82, 93, 58, 69, 76, 87, 74, 81],
    "Math": [75, 82, 90, 68, 72, 85, 57, 80, 94, 71, 63, 76, 86, 91, 54, 67, 74, 88, 70, 79],
    "DBMS": [82, 86, 91, 72, 77, 89, 61, 84, 96, 73, 66, 79, 87, 92, 56, 70, 75, 90, 76, 83],
    "English": [88, 90, 94, 75, 80, 92, 65, 86, 97, 78, 70, 82, 89, 95, 60, 74, 79, 91, 77, 85]
})
df = pd.DataFrame(data)
subjects = ["Python", "Java", "Math", "DBMS", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nStudent results:\n", df[["Name", "Total", "Percentage", "Grade"]])
grade_counts = df["Grade"].value_counts()

# Chart 1: subject average bar chart
fig, ax = plt.subplots()
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average marks")
ax.grid(axis="y", alpha=0.3)
ax.legend()
for bar, value in zip(bars, averages.values):
    ax.text(bar.get_x() + bar.get_width()/2, value + 0.5, f"{value:.1f}", ha="center")
fig.tight_layout()
fig.savefig("subject_averages.png", dpi=300)
plt.close(fig)

# Chart 2: grade distribution pie chart
fig, ax = plt.subplots()
if len(grade_counts):
    explode = [0.1] + [0] * (len(grade_counts) - 1)
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(grade_counts.index, title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution.png", dpi=300)
plt.close(fig)

# Chart 3: percentage histogram
fig, ax = plt.subplots()
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_results.csv", index=False)
print("\nSaved 3 charts and student_results.csv")

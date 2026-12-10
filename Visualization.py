import csv
import matplotlib.pyplot as plt
import os

# Load dataset
with open("Data/student-mat.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";")
    data = list(reader)

# Create folder for visualizations
os.makedirs("Visualizations", exist_ok=True)


# --------------------------------------------------
# 1. Final Grade Distribution
# --------------------------------------------------

grades = [int(row["G3"]) for row in data]

plt.figure(figsize=(8, 5))
plt.hist(grades, bins=range(0, 22), edgecolor="black")

plt.title("Distribution of Students' Final Grades")
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("Visualizations/01_final_grade_distribution.png")
plt.close()


# --------------------------------------------------
# 2. Study Time vs Average Final Grade
# --------------------------------------------------

study_data = {}

for row in data:
    study_time = int(row["studytime"])
    grade = int(row["G3"])

    if study_time not in study_data:
        study_data[study_time] = []

    study_data[study_time].append(grade)

study_times = sorted(study_data.keys())

average_grades = []

for study_time in study_times:
    average = sum(study_data[study_time]) / len(study_data[study_time])
    average_grades.append(average)

plt.figure(figsize=(8, 5))
plt.bar(study_times, average_grades, edgecolor="black")

plt.title("Study Time vs Average Final Grade")
plt.xlabel("Study Time")
plt.ylabel("Average Final Grade (G3)")

plt.xticks(study_times)

plt.tight_layout()
plt.savefig("Visualizations/02_study_time_vs_grade.png")
plt.close()


# --------------------------------------------------
# 3. Absences vs Final Grade
# --------------------------------------------------

absences = [int(row["absences"]) for row in data]
grades = [int(row["G3"]) for row in data]

plt.figure(figsize=(8, 5))
plt.scatter(absences, grades)

plt.title("Absences vs Final Grade")
plt.xlabel("Number of Absences")
plt.ylabel("Final Grade (G3)")

plt.tight_layout()
plt.savefig("Visualizations/03_absences_vs_grade.png")
plt.close()


# --------------------------------------------------
# 4. Average Final Grade by Gender
# --------------------------------------------------

gender_data = {}

for row in data:
    gender = row["sex"]
    grade = int(row["G3"])

    if gender not in gender_data:
        gender_data[gender] = []

    gender_data[gender].append(grade)

genders = sorted(gender_data.keys())

gender_averages = []

for gender in genders:
    average = sum(gender_data[gender]) / len(gender_data[gender])
    gender_averages.append(average)

plt.figure(figsize=(7, 5))
plt.bar(genders, gender_averages, edgecolor="black")

plt.title("Average Final Grade by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Final Grade (G3)")

plt.tight_layout()
plt.savefig("Visualizations/04_gender_vs_grade.png")
plt.close()


print("Data Visualization completed successfully.")
print("Total visualizations created: 4")
print("Charts saved in the Visualizations folder.")
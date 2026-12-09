import csv
import matplotlib.pyplot as plt


# =========================================================
# 1. LOAD DATASET
# =========================================================

with open("data/student-mat.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter=";")
    rows = list(reader)


# =========================================================
# 2. MEANINGFUL QUESTIONS
# =========================================================

print("Meaningful Questions:")
print("1. Does study time affect students' final grades?")
print("2. Does the number of absences relate to students' final grades?")
print("3. What is the overall pass and fail rate of students?")
print("4. Are there any unusual or extreme values in the dataset?")


# =========================================================
# 3. BASIC DATA INFORMATION
# =========================================================

print("\nNumber of rows:", len(rows))
print("Number of columns:", len(rows[0]))

print("Column names:")
print(list(rows[0].keys()))


print("\nFirst 5 rows:")
for row in rows[:5]:
    print(row)


# =========================================================
# 4. MISSING VALUES
# =========================================================

print("\nMissing Values:")

for column in rows[0].keys():
    missing = sum(1 for row in rows if row[column] == "")
    print(column, ":", missing)


# =========================================================
# 5. BASIC NUMERICAL ANALYSIS
# =========================================================

print("\nBasic Numerical Analysis:")

numeric_columns = [
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2",
    "G3"
]

for column in numeric_columns:

    values = [float(row[column]) for row in rows]

    print("\n", column)
    print("Minimum:", min(values))
    print("Maximum:", max(values))
    print("Average:", round(sum(values) / len(values), 2))


# =========================================================
# 6. PASS / FAIL ANALYSIS
# =========================================================

print("\nPass/Fail Analysis:")

passed = sum(
    1 for row in rows
    if int(row["G3"]) >= 10
)

failed = sum(
    1 for row in rows
    if int(row["G3"]) < 10
)

print("Students Passed:", passed)
print("Students Failed:", failed)

pass_percentage = (passed / len(rows)) * 100
fail_percentage = (failed / len(rows)) * 100

print("Pass Percentage:", round(pass_percentage, 2), "%")
print("Fail Percentage:", round(fail_percentage, 2), "%")


# =========================================================
# 7. STUDY TIME VS AVERAGE FINAL GRADE
# =========================================================

print("\nStudy Time vs Average Final Grade:")

study_times = {}

for row in rows:

    study_time = int(row["studytime"])
    grade = int(row["G3"])

    if study_time not in study_times:
        study_times[study_time] = []

    study_times[study_time].append(grade)


for study_time in sorted(study_times):

    average_grade = (
        sum(study_times[study_time])
        / len(study_times[study_time])
    )

    print(
        "Study Time", study_time,
        "-> Students:", len(study_times[study_time]),
        "| Average G3:", round(average_grade, 2)
    )


# =========================================================
# 8. ABSENCES VS AVERAGE FINAL GRADE
# =========================================================

print("\nAbsences vs Average Final Grade:")

absence_groups = {
    "0-5": [],
    "6-10": [],
    "11-20": [],
    "21+": []
}


for row in rows:

    absences = int(row["absences"])
    grade = int(row["G3"])

    if absences <= 5:
        absence_groups["0-5"].append(grade)

    elif absences <= 10:
        absence_groups["6-10"].append(grade)

    elif absences <= 20:
        absence_groups["11-20"].append(grade)

    else:
        absence_groups["21+"].append(grade)


for group, grades in absence_groups.items():

    average_grade = sum(grades) / len(grades)

    print(
        "Absences", group,
        "-> Students:", len(grades),
        "| Average G3:", round(average_grade, 2)
    )


# =========================================================
# 9. DATA TYPES
# =========================================================

print("\nData Types:")

for column in rows[0].keys():

    value = rows[0][column]

    if value.isdigit():
        data_type = "Numerical"
    else:
        data_type = "Categorical"

    print(column, ":", data_type)


# =========================================================
# 10. TRENDS, PATTERNS AND ANOMALIES
# =========================================================

print("\nTrends, Patterns and Anomalies:")


# Study Time Trend

print("\nStudy Time Trend:")

for study_time in sorted(study_times):

    average_grade = (
        sum(study_times[study_time])
        / len(study_times[study_time])
    )

    print(
        "Study Time", study_time,
        "-> Average G3:", round(average_grade, 2)
    )


# Absence Pattern

print("\nAbsence Pattern:")

for group, grades in absence_groups.items():

    average_grade = sum(grades) / len(grades)

    print(
        "Absences", group,
        "-> Average G3:", round(average_grade, 2)
    )


# Extreme Absence Values

print("\nPotential Extreme Values:")

absence_values = [
    int(row["absences"])
    for row in rows
]

average_absences = (
    sum(absence_values)
    / len(absence_values)
)

print(
    "Average Absences:",
    round(average_absences, 2)
)

print(
    "Maximum Absences:",
    max(absence_values)
)

print("Students with very high absences:")

for row in rows:

    if int(row["absences"]) >= 21:

        print(
            "Absences:", row["absences"],
            "| G3:", row["G3"]
        )


# =========================================================
# 11. STATISTICAL ANALYSIS
# =========================================================

print("\nStatistical Analysis:")


# Study Time and Final Grade

study_time_values = [
    int(row["studytime"])
    for row in rows
]

grade_values = [
    int(row["G3"])
    for row in rows
]


study_time_mean = (
    sum(study_time_values)
    / len(study_time_values)
)

grade_mean = (
    sum(grade_values)
    / len(grade_values)
)


numerator = sum(
    (study_time_values[i] - study_time_mean)
    * (grade_values[i] - grade_mean)
    for i in range(len(rows))
)


study_time_denominator = (
    sum(
        (x - study_time_mean) ** 2
        for x in study_time_values
    ) ** 0.5
)


grade_denominator = (
    sum(
        (y - grade_mean) ** 2
        for y in grade_values
    ) ** 0.5
)


study_grade_correlation = (
    numerator
    / (study_time_denominator * grade_denominator)
)


print(
    "Correlation between Study Time and Final Grade:",
    round(study_grade_correlation, 3)
)


# Absences and Final Grade

absence_mean = (
    sum(absence_values)
    / len(absence_values)
)


numerator = sum(
    (absence_values[i] - absence_mean)
    * (grade_values[i] - grade_mean)
    for i in range(len(rows))
)


absence_denominator = (
    sum(
        (x - absence_mean) ** 2
        for x in absence_values
    ) ** 0.5
)


absence_grade_correlation = (
    numerator
    / (absence_denominator * grade_denominator)
)


print(
    "Correlation between Absences and Final Grade:",
    round(absence_grade_correlation, 3)
)


# =========================================================
# 12. HYPOTHESIS FINDINGS
# =========================================================

print("\nHypothesis Findings:")


if study_grade_correlation > 0:

    print(
        "Study time has a positive relationship "
        "with final grade."
    )

elif study_grade_correlation < 0:

    print(
        "Study time has a negative relationship "
        "with final grade."
    )

else:

    print(
        "Study time has no linear relationship "
        "with final grade."
    )


if absence_grade_correlation > 0:

    print(
        "Absences have a positive relationship "
        "with final grade."
    )

elif absence_grade_correlation < 0:

    print(
        "Absences have a negative relationship "
        "with final grade."
    )

else:

    print(
        "Absences have no linear relationship "
        "with final grade."
    )


# =========================================================
# 13. CHART 1 - STUDY TIME VS FINAL GRADE
# =========================================================

study_time_labels = sorted(
    study_times.keys()
)

study_time_averages = [
    sum(study_times[x]) / len(study_times[x])
    for x in study_time_labels
]


plt.figure()

plt.bar(
    study_time_labels,
    study_time_averages
)

plt.xlabel("Study Time")
plt.ylabel("Average Final Grade (G3)")
plt.title("Study Time vs Average Final Grade")

plt.xticks(study_time_labels)

plt.tight_layout()

plt.savefig(
    "study_time_vs_final_grade.png"
)

plt.show()


# =========================================================
# 14. CHART 2 - ABSENCES VS FINAL GRADE
# =========================================================

absence_labels = list(
    absence_groups.keys()
)

absence_averages = [
    sum(absence_groups[x])
    / len(absence_groups[x])
    for x in absence_labels
]


plt.figure()

plt.bar(
    absence_labels,
    absence_averages
)

plt.xlabel("Absence Group")
plt.ylabel("Average Final Grade (G3)")
plt.title("Absences vs Average Final Grade")

plt.tight_layout()

plt.savefig(
    "absences_vs_final_grade.png"
)

plt.show()


# =========================================================
# 15. CHART 3 - PASS VS FAIL
# =========================================================

plt.figure()

plt.bar(
    ["Passed", "Failed"],
    [passed, failed]
)

plt.xlabel("Result")
plt.ylabel("Number of Students")
plt.title("Pass vs Fail")

plt.tight_layout()

plt.savefig(
    "pass_vs_fail.png"
)

plt.show()


# =========================================================
# 16. CHART 4 - EXTREME ABSENCE VALUES
# =========================================================

plt.figure()

plt.boxplot(
    absence_values
)

plt.ylabel("Number of Absences")
plt.title("Distribution of Student Absences")

plt.tight_layout()

plt.savefig(
    "absence_outliers.png"
)

plt.show()


# =========================================================
# END
# =========================================================

print("\nEDA Analysis Completed Successfully.")
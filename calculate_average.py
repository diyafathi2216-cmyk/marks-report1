import csv
import os
from pathlib import Path


csv_path = Path(__file__).with_name("students_marks.csv")

with csv_path.open(newline="", encoding="utf-8") as csv_file:
    students = list(csv.DictReader(csv_file))

if not students:
    raise SystemExit("No student marks found in students_marks.csv")

try:
    marks = [float(student["Marks"]) for student in students]
except (KeyError, TypeError, ValueError) as error:
    raise SystemExit(f"Invalid or missing Marks value in students_marks.csv: {error}")

average = sum(marks) / len(marks)
result = f"Average mark: {average:.2f}"
print(result)

summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
if summary_path:
    with open(summary_path, "a", encoding="utf-8") as summary_file:
        summary_file.write(f"## Student marks average\n\n{result}\n")

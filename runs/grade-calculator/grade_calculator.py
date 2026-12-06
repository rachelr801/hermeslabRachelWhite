# INF601 - Advanced Programming in Python
# Rachel White
# Hermes Lab

import csv

# Read students.csv
with open('students.csv', mode='r') as file:
    reader = csv.reader(file)
    next(reader)  # Skip header
    students = list(reader)

# Calculate averages and assign letter grades
results = []
for student in students:
    name = student[0]
    grades = list(map(int, student[1:]))
    avg_grade = sum(grades) / len(grades)
    if avg_grade >= 90:
        letter_grade = 'A'
    elif avg_grade >= 80:
        letter_grade = 'B'
    elif avg_grade >= 70:
        letter_grade = 'C'
    elif avg_grade >= 60:
        letter_grade = 'D'
    else:
        letter_grade = 'F'
    results.append((name, avg_grade, letter_grade))

# Calculate highest, lowest, and class average
highest_avg = max([result[1] for result in results])
lowest_avg = min([result[1] for result in results])
class_avg = sum([result[1] for result in results]) / len(results)

# Save individual results to grades_report.csv
with open('grades_report.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Name', 'Average Grade', 'Letter Grade'])
    for name, avg_grade, letter_grade in results:
        writer.writerow([name, avg_grade, letter_grade])

# Create summary.md
with open('summary.md', mode='w') as file:
    file.write('# Summary of Results\n\n')
    file.write(f'Highest Average: {highest_avg}\n')
    file.write(f'Lowest Average: {lowest_avg}\n')
    file.write(f'Class Average: {class_avg:.2f}\n\n')
    file.write('| Name | Average Grade | Letter Grade |\n')
    file.write('| ---- | -------------: | -----------: |\n')
    for name, avg_grade, letter_grade in results:
        file.write(f'| {name} | {avg_grade:.2f} | {letter_grade} |\n')

print('Grade calculation completed.')

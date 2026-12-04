# SPEC: Student marks grader

## Purpose
A command-line script that reads a CSV of student marks and prints each
student's average and letter grade. Synthetic data only.

## Input
`marks.csv` with header `student_id,name,quiz,midterm,assignment,final`.
Each mark is a number from 0 to 100.

## Output and grading
For each valid student record, print the student ID, name, average (rounded to two decimal places), and letter grade. Calculate the average as the arithmetic mean of the four assessment marks. Use these grade bands:
- A: average >= 90
- B: average >= 80 and < 90
- C: average >= 70 and < 80
- D: average >= 60 and < 70
- F: average < 60

## Grade bands (average, not rounded)
| Average | Grade |
|---------|-------|
| 90 and above | A |
| 80 to below 90 | B |
| 70 to below 80 | C |
| 60 to below 70 | D |
| below 60 | F |

## Edge cases
1. **Empty file** (no header or no student rows): print `No student data found.`
   and exit with code 1. No crash.
2. **Missing mark** (blank cell): leave it out of the average, average the
   remaining marks, and add `(1 missing)` to the line. If all marks are
   missing, print `avg  n/a  grade n/a`.
3. **Mark above 100** (also below 0 or not a number): treat it as invalid, leave
   it out of the average and add `(1 invalid)`. Never clamp it to 100.

## Checks (the script works if all five pass)
1. `python grader.py marks.csv` prints 10 lines, one per student.
2. S001 (92, 88, 95, 90) prints average 91.2 and grade A.
3. S006 (midterm blank) prints average 76.0, grade C, and `(1 missing)`.
4. S008 (assignment 105) averages only 95, 97, 98, gives 96.7, grade A, and `(1 invalid)`.
5. An empty file prints `No student data found.` and exits with code 1.

import csv
import math
import sys


COLUMNS = ["student_id", "name", "quiz", "midterm", "assignment", "final"]
MARK_COLUMNS = COLUMNS[2:]


def letter_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def read_students(path):
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        try:
            header = next(reader)
        except StopIteration:
            return None, []
        header = [column.strip() for column in header]
        if not header or not any(header):
            return None, []
        if header != COLUMNS:
            raise ValueError("Invalid CSV columns.")
        rows = [row for row in reader if any(cell.strip() for cell in row)]
    return header, rows


def process_row(row):
    if len(row) != len(COLUMNS):
        raise ValueError("Invalid CSV row.")
    student_id, name = row[0].strip(), row[1].strip()
    valid_marks = []
    missing = invalid = 0
    for text in row[2:]:
        text = text.strip()
        if not text:
            missing += 1
            continue
        try:
            mark = float(text)
        except ValueError:
            invalid += 1
            continue
        if not math.isfinite(mark) or mark < 0 or mark > 100:
            invalid += 1
            continue
        valid_marks.append(mark)
    return student_id, name, valid_marks, missing, invalid


def format_student(row):
    student_id, name, marks, missing, invalid = process_row(row)
    if marks:
        average = sum(marks) / len(marks)
        result = f"{student_id}  {name:<16}avg  {average:.1f}  grade {letter_grade(average)}"
    else:
        result = f"{student_id}  {name:<16}avg  n/a  grade n/a"
    notes = []
    if missing:
        notes.append(f"{missing} missing")
    if invalid:
        notes.append(f"{invalid} invalid")
    if notes:
        result += " (" + ", ".join(notes) + ")"
    return result


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("Usage: python main.py marks.csv")
        return 1
    try:
        header, rows = read_students(args[0])
    except (OSError, csv.Error, ValueError) as error:
        print(error)
        return 1
    if header is None or not rows:
        print("No student data found.")
        return 1
    try:
        for row in rows:
            print(format_student(row))
    except ValueError as error:
        print(error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

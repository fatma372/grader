import csv
import math
import sys

COLUMNS = ["student_id", "name", "quiz", "midterm", "assignment", "final"]


def letter_grade(average):
    """Grade from the exact (unrounded) average."""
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
    """Return the data rows, or [] if the file has no header or no students."""
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        header = next(reader, None)
        if header is None or not any(cell.strip() for cell in header):
            return []
        if [cell.strip() for cell in header] != COLUMNS:
            raise ValueError("Invalid CSV columns.")
        return [row for row in reader if any(cell.strip() for cell in row)]


def process_row(row):
    """Return (student_id, name, valid_marks, missing_count, invalid_count)."""
    if len(row) != len(COLUMNS):
        raise ValueError("Invalid CSV row.")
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
    return row[0].strip(), row[1].strip(), valid_marks, missing, invalid


def format_student(row):
    student_id, name, marks, missing, invalid = process_row(row)
    if marks:
        average = sum(marks) / len(marks)
        result = f"{student_id}  {name:<16} avg {average:6.2f}  grade {letter_grade(average)}"
    else:
        result = f"{student_id}  {name:<16} avg    n/a  grade n/a"
    notes = []
    if missing:
        notes.append(f"{missing} missing")
    if invalid:
        notes.append("invalid grades")
    if notes:
        result += "  (" + ", ".join(notes) + ")"
    return result


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: python grader.py marks.csv")
        return 1
    try:
        rows = read_students(args[0])
        if not rows:
            print("No student data found.")
            return 1
        lines = [format_student(row) for row in rows]  # all rows checked before printing
    except (OSError, csv.Error, ValueError) as error:
        print(error)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
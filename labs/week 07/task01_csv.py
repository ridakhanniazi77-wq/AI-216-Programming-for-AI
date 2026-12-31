"""Task 1: Reading and Writing CSV Files
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "station_counts.csv"
OUTPUT_PATH = BASE_DIR / "outputs" / "csv_preview.csv"


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(CSV_PATH, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames or []
        raw_rows = list(reader)

    print("=" * 60)
    print("TASK 1: CSV READING, TYPE CONVERSION & PREVIEW EXPORT")
    print("=" * 60)
    print("Column names:", fieldnames)
    print("Total raw rows:", len(raw_rows))
    print("First two records:")
    for row in raw_rows[:2]:
        print(" ", row)

    conversion_failures = 0
    range_violations = 0

    for row in raw_rows:
        try:
            bikes = int(row["bikes_available"])
            capacity = int(row["dock_capacity"])
        except (ValueError, TypeError):
            conversion_failures += 1
            continue

        if capacity <= 0 or bikes < 0 or bikes > capacity:
            range_violations += 1

    print(f"\nConversion failures (non-integer numeric text): {conversion_failures}")
    print(f"Converted OK but violated business range rule: {range_violations}")

    with open(OUTPUT_PATH, mode="w", newline="", encoding="utf-8") as out_file:
        writer = csv.DictWriter(out_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(raw_rows[:5])

    print(f"Exported first 5 raw rows to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

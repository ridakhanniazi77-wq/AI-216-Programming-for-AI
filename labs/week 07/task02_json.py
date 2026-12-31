"""Task 2: Reading Nested JSON
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
JSON_PATH = BASE_DIR / "data" / "station_updates.json"
OUTPUT_PATH = BASE_DIR / "outputs" / "json_preview_summary.json"
REQUIRED_FIELDS = ["record_id", "station_id", "observed_at", "bikes_available", "dock_capacity"]


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(JSON_PATH, mode="r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError("Top-level JSON value must be a dictionary.")

    records = data.get("records")
    if not isinstance(records, list):
        raise ValueError("JSON must contain a 'records' list.")

    source_name = data.get("source_name", "unknown_source")
    print("=" * 60)
    print("TASK 2: NESTED JSON PARSING & VALIDATION")
    print("=" * 60)
    print("source_name:", source_name)
    print("generated_at:", data.get("generated_at"))
    print("Number of entries in records:", len(records))

    if records:
        first = records[0]
        print("First record:", first)
        print("Type of bikes_available:", type(first.get("bikes_available")))
        print("Type of dock_capacity:", type(first.get("dock_capacity")))

    invalid_shape_count = 0
    for idx, rec in enumerate(records):
        if not isinstance(rec, dict):
            print(f"  Warning: record at index {idx} is not a dictionary.")
            invalid_shape_count += 1
            continue
        missing = [f for f in REQUIRED_FIELDS if f not in rec]
        if missing:
            print(f"  Warning: record at index {idx} missing fields: {missing}")
            invalid_shape_count += 1

    print(f"Shape/missing-field issues found: {invalid_shape_count}")

    summary = {
        "source_name": source_name,
        "record_count": len(records),
        "field_names_in_first_record": list(records[0].keys()) if records and isinstance(records[0], dict) else [],
    }
    with open(OUTPUT_PATH, mode="w", encoding="utf-8") as out_file:
        json.dump(summary, out_file, indent=2)

    print(f"Saved summary to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

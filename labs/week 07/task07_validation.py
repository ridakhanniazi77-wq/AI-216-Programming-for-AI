"""Task 7: Validation, Duplicates & Rejection Tracking
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import csv
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "station_counts.csv"
JSON_PATH = BASE_DIR / "data" / "station_updates.json"

ALLOWED_STATIONS = {"S01", "S02", "S03"}
REQUIRED_FIELDS = ("record_id", "station_id", "observed_at", "bikes_available", "dock_capacity")


def validate_record(raw_record):
    """Return a normalized typed record dict or raise ValueError(reason_code)."""
    for field in REQUIRED_FIELDS:
        val = raw_record.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            raise ValueError("missing_field")

    record_id = str(raw_record["record_id"]).strip()
    station_id = str(raw_record["station_id"]).strip()
    if station_id not in ALLOWED_STATIONS:
        raise ValueError("unknown_station")

    observed_at_str = str(raw_record["observed_at"]).strip()
    try:
        dt = datetime.fromisoformat(observed_at_str)
    except ValueError:
        raise ValueError("invalid_timestamp")
    if dt.tzinfo is None:
        raise ValueError("invalid_timestamp")

    try:
        bikes_available = int(raw_record["bikes_available"])
        dock_capacity = int(raw_record["dock_capacity"])
    except (ValueError, TypeError):
        raise ValueError("invalid_integer")

    if dock_capacity <= 0:
        raise ValueError("invalid_capacity")
    if bikes_available < 0 or bikes_available > dock_capacity:
        raise ValueError("count_out_of_range")

    return {
        "record_id": record_id,
        "station_id": station_id,
        "observed_at": observed_at_str,
        "bikes_available": bikes_available,
        "dock_capacity": dock_capacity,
    }


def process_batch(source_records, seen_ids=None):
    """Classify valid, invalid, and duplicate records."""
    if seen_ids is None:
        seen_ids = set()

    accepted = []
    rejected = []
    invalid_count = 0
    duplicate_count = 0

    for item in source_records:
        source_name = item["source_name"]
        raw = item["data"]
        rec_id = str(raw.get("record_id", "")).strip() or "UNKNOWN"

        try:
            clean = validate_record(raw)
        except ValueError as exc:
            invalid_count += 1
            rejected.append({
                "source_name": source_name,
                "record_id": rec_id,
                "reason": str(exc),
            })
            continue

        if clean["record_id"] in seen_ids:
            duplicate_count += 1
            rejected.append({
                "source_name": source_name,
                "record_id": clean["record_id"],
                "reason": "duplicate_record_id",
            })
            continue

        seen_ids.add(clean["record_id"])
        clean["source_name"] = source_name
        accepted.append(clean)

    return accepted, rejected, invalid_count, duplicate_count


def main():
    combined = []
    with open(CSV_PATH, mode="r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            combined.append({"source_name": "station_counts.csv", "data": row})

    with open(JSON_PATH, mode="r", encoding="utf-8") as f:
        payload = json.load(f)
        for row in payload["records"]:
            combined.append({"source_name": payload["source_name"], "data": row})

    accepted, rejected, invalid_count, dup_count = process_batch(combined)

    print("=" * 60)
    print("TASK 7: VALIDATION & REJECTION AUDIT")
    print("=" * 60)
    print(f"Total raw records: {len(combined)}")
    print(f"Invalid records:   {invalid_count}")
    print(f"Duplicate IDs:     {dup_count}")
    print(f"Accepted records:  {len(accepted)}")
    print("\nRejected details:")
    for r in rejected:
        print(" ", r)


if __name__ == "__main__":
    main()

"""Task 5: SQLite Tables, Constraints & Parameterized SQL
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import sqlite3

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS station_snapshots (
    record_id TEXT PRIMARY KEY,
    station_id TEXT NOT NULL,
    observed_at TEXT NOT NULL,
    bikes_available INTEGER NOT NULL CHECK (bikes_available >= 0),
    dock_capacity INTEGER NOT NULL CHECK (dock_capacity > 0),
    source_name TEXT NOT NULL,
    CHECK (bikes_available <= dock_capacity)
);
"""


def main():
    conn = sqlite3.connect(":memory:")
    try:
        with conn:
            conn.execute(CREATE_TABLE_SQL)
            sample_rows = [
                ("R001", "S01", "2026-11-01T08:00:00+00:00", 5, 10, "station_counts.csv"),
                ("R003", "S02", "2026-11-01T08:00:00+00:00", 8, 12, "station_counts.csv"),
                ("R005", "S03", "2026-11-01T08:00:00+00:00", 3, 8, "station_counts.csv"),
            ]
            conn.executemany(
                "INSERT INTO station_snapshots VALUES (?, ?, ?, ?, ?, ?)",
                sample_rows,
            )

        print("=" * 60)
        print("TASK 5: SQLITE CONSTRAINTS & PARAMETERIZED SQL")
        print("=" * 60)
        print("All rows:")
        for row in conn.execute("SELECT * FROM station_snapshots").fetchall():
            print(" ", row)

        print("\nParameterized query (WHERE station_id = 'S02'):")
        for row in conn.execute(
            "SELECT * FROM station_snapshots WHERE station_id = ?",
            ("S02",),
        ).fetchall():
            print(" ", row)

        # Test duplicate PRIMARY KEY
        try:
            with conn:
                conn.execute(
                    "INSERT INTO station_snapshots VALUES (?, ?, ?, ?, ?, ?)",
                    ("R001", "S01", "2026-11-01T08:00:00+00:00", 5, 10, "duplicate_test"),
                )
        except sqlite3.IntegrityError as exc:
            print(f"\nDuplicate PRIMARY KEY correctly rejected: {exc}")

        # Test CHECK constraint (bikes_available > dock_capacity)
        try:
            with conn:
                conn.execute(
                    "INSERT INTO station_snapshots VALUES (?, ?, ?, ?, ?, ?)",
                    ("R999", "S01", "2026-11-01T09:00:00+00:00", 15, 10, "range_test"),
                )
        except sqlite3.IntegrityError as exc:
            print(f"CHECK constraint (bikes > capacity) correctly rejected: {exc}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

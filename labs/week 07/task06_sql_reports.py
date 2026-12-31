"""Task 6: SQL Summaries and Pandas Interoperability
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import sqlite3
import pandas as pd


def main():
    conn = sqlite3.connect(":memory:")
    try:
        with conn:
            conn.execute("""
                CREATE TABLE station_snapshots (
                    record_id TEXT PRIMARY KEY,
                    station_id TEXT NOT NULL,
                    observed_at TEXT NOT NULL,
                    bikes_available INTEGER NOT NULL CHECK (bikes_available >= 0),
                    dock_capacity INTEGER NOT NULL CHECK (dock_capacity > 0),
                    source_name TEXT NOT NULL,
                    CHECK (bikes_available <= dock_capacity)
                );
            """)
            rows = [
                ("R001", "S01", "2026-11-01T08:00:00+00:00", 5, 10, "csv"),
                ("R002", "S01", "2026-11-01T09:00:00+00:00", 0, 10, "csv"),
                ("R003", "S02", "2026-11-01T08:00:00+00:00", 8, 12, "csv"),
                ("R004", "S02", "2026-11-01T09:00:00+00:00", 12, 12, "csv"),
                ("R005", "S03", "2026-11-01T08:00:00+00:00", 3, 8, "csv"),
                ("R006", "S03", "2026-11-01T09:00:00+00:00", 6, 8, "csv"),
            ]
            conn.executemany(
                "INSERT INTO station_snapshots VALUES (?, ?, ?, ?, ?, ?)",
                rows,
            )

        print("=" * 60)
        print("TASK 6: SQL SUMMARIES & PANDAS INTEROPERABILITY")
        print("=" * 60)

        print("\n1. S01 sorted by observed_at:")
        for r in conn.execute(
            "SELECT * FROM station_snapshots WHERE station_id = ? ORDER BY observed_at",
            ("S01",),
        ).fetchall():
            print(" ", r)

        print("\n2. Records with bikes_available < 5:")
        for r in conn.execute(
            "SELECT * FROM station_snapshots WHERE bikes_available < ? ORDER BY bikes_available",
            (5,),
        ).fetchall():
            print(" ", r)

        summary_sql = """
            SELECT
                station_id,
                COUNT(*) AS record_count,
                ROUND(AVG(bikes_available), 2) AS average_bikes_available
            FROM station_snapshots
            GROUP BY station_id
            ORDER BY station_id;
        """
        summary_df = pd.read_sql_query(summary_sql, conn)
        print("\n3. Grouped SQL Summary loaded into Pandas DataFrame:")
        print(summary_df.to_string(index=False))
        print("\nColumns:", list(summary_df.columns))
        print("Shape:", summary_df.shape)
        print("Dtypes:\n", summary_df.dtypes)
    finally:
        conn.close()


if __name__ == "__main__":
    main()

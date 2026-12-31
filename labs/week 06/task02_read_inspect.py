"""Task 2: Load and Inspect a Real Dataset
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from io import StringIO
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"


def main():
    print("=" * 60)
    print("PART A: Read and Inspect the Palmer Penguins CSV")
    print("=" * 60)

    penguins = pd.read_csv(DATA_PATH)

    print("\n1. First 5 rows:")
    print(penguins.head(5))

    print("\n2. Last 3 rows:")
    print(penguins.tail(3))

    print(f"\n3. Shape (rows, columns): {penguins.shape}")
    print(f"   Rows: {penguins.shape[0]}, Columns: {penguins.shape[1]}")

    print("\n4. Column names:", list(penguins.columns))

    print("\n5. Data types:")
    print(penguins.dtypes)

    print("\n6. DataFrame .info():")
    penguins.info()

    print("\n7. Basic numerical summary (.describe()):")
    print(penguins.describe())

    print("\n" + "=" * 60)
    print("PART C: Read JSON Records")
    print("=" * 60)

    json_text = """[
      {"event_id": "e01", "category": "question", "duration_ms": 180},
      {"event_id": "e02", "category": "feedback", "duration_ms": 260},
      {"event_id": "e03", "category": "question", "duration_ms": 210}
    ]"""

    events_df = pd.read_json(StringIO(json_text))
    print("\nJSON DataFrame:")
    print(events_df)
    print("Shape:", events_df.shape)
    print("Columns:", list(events_df.columns))


if __name__ == "__main__":
    main()

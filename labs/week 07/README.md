# Lab 07 — Data Ingestion: Files, APIs, Web & Databases

**Student Name:** Rida Khan  
**Roll Number:** 10603  
**Semester:** 3rd Semester (Fall 2026)  
**Course:** AI-216 — Programming for Artificial Intelligence

---

## Environment and Setup
- **Python version:** 3.x
- **Dependencies:** `requests`, `beautifulsoup4`, `pandas` (plus built-in `csv`, `json`, `sqlite3`, `pathlib`, `datetime`).
- **How to run:**
  ```bash
  python labs/week07/task01_csv.py
  python labs/week07/task02_json.py
  python labs/week07/task03_api.py
  python labs/week07/task04_html.py
  python labs/week07/task05_sqlite.py
  python labs/week07/task06_sql_reports.py
  python labs/week07/task07_validation.py
  python labs/week07/task08_pipeline/main.py
  ```

## Data Sources and Provenance
- `data/station_counts.csv` and `data/station_updates.json`: Synthetic classroom bike-station snapshots.
- `data/station_notice.html`: Controlled local HTML fixture for ethical scraping practice.
- `data/api_repository_fixture.json`: Offline fixture for Task 3 API validation (used as `offline_fixture` when the live GitHub API is unreachable).

## Ingestion Contract
- `record_id`: Nonempty string; unique across combined sources (first valid occurrence retained).
- `station_id`: Must be one of `S01`, `S02`, `S03`.
- `observed_at`: Valid ISO 8601 timestamp with timezone offset.
- `bikes_available`: Integer `>= 0` and `<= dock_capacity`.
- `dock_capacity`: Positive integer (`> 0`).

## Validation & Pipeline Verification (Task 8)

| Metric | Run 1 (Fresh DB) | Run 2 (Safe Rerun) |
| --- | --- | --- |
| Raw CSV records | 14 | 14 |
| Raw JSON records | 7 | 7 |
| Total raw records | 21 | 21 |
| Validation rejects | 5 | 5 |
| Within-batch duplicates | 1 | 1 |
| Accepted candidates | 15 | 15 |
| New rows inserted | 15 | 0 |
| Total stored rows | 15 | 15 |
| Stations represented | 3 | 3 |

## Station Summary (from SQLite)
- `S01`: 6 records | avg bikes available: `5.17`
- `S02`: 5 records | avg bikes available: `7.40`
- `S03`: 4 records | avg bikes available: `4.50`

## Testing & Edge Cases
- **Invalid integer (`n/a` in `R011`):** Caught and rejected with reason `invalid_integer`.
- **Range violation (`bikes_available > dock_capacity` in `R012`):** Rejected with reason `count_out_of_range`.
- **Unknown station (`S99` in `R013`):** Rejected with reason `unknown_station`.
- **Invalid timestamp (`R014`):** Rejected with reason `invalid_timestamp`.
- **Zero capacity (`dock_capacity = 0` in `R020`):** Rejected with reason `invalid_capacity`.
- **Duplicate ID (`R001` in JSON):** Rejected with reason `duplicate_record_id`; first valid CSV record preserved.
- **SQLite constraints:** Duplicate primary key and `bikes_available > dock_capacity` both raise `sqlite3.IntegrityError`.
- **Idempotent rerun:** Second run inserts `0` new rows and keeps total stored rows at `15`.

## Key Concepts & Ethics
- **CSV vs JSON types:** `csv.DictReader` returns all fields as strings, while JSON preserves numeric types. Both are normalized to Python `int` before validation and storage.
- **SQL Safety:** Parameterized queries (`?` placeholders) prevent SQL injection compared to string concatenation or f-strings.
- **Ethical Scraping:** Always check Terms of Service, `robots.txt`, rate limits, and privacy rules. Use controlled local fixtures for learning instead of scraping arbitrary live websites.

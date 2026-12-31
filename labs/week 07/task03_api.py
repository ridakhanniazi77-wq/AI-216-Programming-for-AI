"""Task 3: Calling a Public HTTP API with Offline Fallback
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import json
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
FIXTURE_PATH = BASE_DIR / "data" / "api_repository_fixture.json"
OUTPUT_PATH = BASE_DIR / "outputs" / "api_summary.json"
API_URL = "https://api.github.com/repos/python/cpython"


def validate_repo_payload(payload):
    if not isinstance(payload, dict):
        raise ValueError("API payload must be a dictionary.")
    full_name = payload.get("full_name")
    language = payload.get("language")
    stars = payload.get("stargazers_count")
    forks = payload.get("forks_count")

    if not isinstance(full_name, str) or not full_name.strip():
        raise ValueError("Missing or invalid 'full_name'.")
    if not isinstance(stars, int) or isinstance(stars, bool):
        raise ValueError("Missing or invalid integer 'stargazers_count'.")
    if not isinstance(forks, int) or isinstance(forks, bool):
        raise ValueError("Missing or invalid integer 'forks_count'.")
    return {
        "repository_name": full_name,
        "language": language,
        "stars": stars,
        "forks": forks,
    }


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    attempted_at = datetime.now(timezone.utc).isoformat()
    source_mode = "offline_fixture"
    source_reference = str(FIXTURE_PATH.name)
    raw_payload = None
    note = ""

    try:
        import requests
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        raw_payload = response.json()
        source_mode = "live_api"
        source_reference = response.url
    except Exception as exc:
        note = f"Live request unavailable ({type(exc).__name__}); using offline fixture."
        with open(FIXTURE_PATH, mode="r", encoding="utf-8") as f:
            raw_payload = json.load(f)

    validated = validate_repo_payload(raw_payload)
    summary = {
        "source_mode": source_mode,
        "source_reference": source_reference,
        "retrieved_at": attempted_at,
        **validated,
    }
    if note:
        summary["note"] = note

    with open(OUTPUT_PATH, mode="w", encoding="utf-8") as out_file:
        json.dump(summary, out_file, indent=2)

    print("=" * 60)
    print("TASK 3: HTTP API & OFFLINE FIXTURE VALIDATION")
    print("=" * 60)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

"""Task 4: Introductory and Ethical HTML Extraction
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import csv
from pathlib import Path
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parent
HTML_PATH = BASE_DIR / "data" / "station_notice.html"
OUTPUT_PATH = BASE_DIR / "outputs" / "station_notices.csv"


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    html_text = HTML_PATH.read_text(encoding="utf-8")
    soup = BeautifulSoup(html_text, "html.parser")

    heading = soup.select_one("h1")
    print("=" * 60)
    print("TASK 4: CONTROLLED HTML EXTRACTION")
    print("=" * 60)
    print("Page heading:", heading.get_text(strip=True) if heading else "N/A")

    complete_notices = []
    incomplete_cards = []

    for card in soup.select("article.station-card"):
        station_id = card.get("data-station-id", "").strip()
        name_el = card.select_one("h2")
        status_el = card.select_one("p.status")

        name = name_el.get_text(strip=True) if name_el else ""
        status = status_el.get_text(strip=True) if status_el else ""

        if station_id and name and status:
            complete_notices.append({
                "station_id": station_id,
                "station_name": name,
                "status": status,
            })
        else:
            incomplete_cards.append(station_id or "unknown")

    print(f"Complete notices extracted: {len(complete_notices)}")
    print(f"Incomplete cards flagged (missing required fields): {incomplete_cards}")

    with open(OUTPUT_PATH, mode="w", newline="", encoding="utf-8") as out_file:
        writer = csv.DictWriter(out_file, fieldnames=["station_id", "station_name", "status"])
        writer.writeheader()
        writer.writerows(complete_notices)

    print(f"Exported complete notices to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

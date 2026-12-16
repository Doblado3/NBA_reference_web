from datetime import datetime
from pathlib import Path
import time
import json

from src.modules.league_structure.seasons.infrastructure.helper.wiki_season_dates import season_titles, fetch_season_dates

OUTPUT_PATH = Path("data_mappings/nba_seasons_dates.json")

NBA_FIRST_SEASON = 1946
NBA_CURRENT_SEASON = datetime.now().year

def main() -> None:
    records = []
    for title in season_titles(NBA_FIRST_SEASON, NBA_CURRENT_SEASON):
        start_dt, end_dt = fetch_season_dates(title)
        records.append({
            "season": title.replace(" NBA season", ""),
            "page_title": title,
            "start_date": start_dt,
            "end_date": end_dt,
        })
        time.sleep(0.2) 

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)

    print(f"Saved {len(records)} seasons to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
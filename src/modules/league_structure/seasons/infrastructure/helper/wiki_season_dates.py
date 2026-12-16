import re

from bs4 import BeautifulSoup
import pandas as pd
import requests

HEADERS = {"User-Agent": "NBAArenaEnricher/1.0 (pablodoza11@gmail.com)"}
WIKI_API_URL = "https://en.wikipedia.org/w/api.php"

# Month-day-year dates separated by a hyphen or en/em dash
DATE_RANGE_RE = re.compile(
    r"([A-Z][a-z]+\s+\d{1,2},\s+\d{4})\s*[–—-]\s*([A-Z][a-z]+\s+\d{1,2},\s+\d{4})"
)

def season_titles(start_year: int = 1946, end_start_year: int = 2026) -> list[str]:
    """Generates Wikipedia titles like '2024–25 NBA season' using an en-dash."""
    titles = []
    for y in range(start_year, end_start_year + 1):
        next_two = str((y + 1) % 100).zfill(2)
        titles.append(f"{y}\u2013{next_two} NBA season")
    return titles

def parse_iso_date(text: str) -> str | None:
    ts = pd.to_datetime(text, errors="coerce")
    if pd.isna(ts):
        return None
    return ts.date().isoformat()


def fetch_season_dates(page_title: str) -> tuple[str | None, str | None]:
    """Returns (start_date, end_date) as ISO 'YYYY-MM-DD' strings from the infobox."""
    params = {
        "action": "parse",
        "page": page_title,
        "prop": "text",
        "redirects": 1,
        "format": "json",
    }
    response = requests.get(WIKI_API_URL, headers=HEADERS, params=params, timeout=10)
    response.raise_for_status()
    payload = response.json()

    if "error" in payload:
        return None, None

    html = payload.get("parse", {}).get("text", {}).get("*", "")
    if not html:
        return None, None

    soup = BeautifulSoup(html, "html.parser")
    infobox = soup.select_one("table.infobox")
    if not infobox:
        return None, None

    for row in infobox.select("tr"):
        header = row.find("th")
        cell = row.find("td")
        if not header or not cell:
            continue
        if header.get_text(" ", strip=True).lower() == "duration":
            # Take the first line/segment (overall season span before sub-events)
            first_line = cell.get_text("\n", strip=True).splitlines()[0]
            match = DATE_RANGE_RE.search(first_line)
            if match:
                return parse_iso_date(match.group(1)), parse_iso_date(match.group(2))

    return None, None

def _find_null_values(df_path: str) -> pd.DataFrame | None:
    df = pd.read_json(df_path)
    null_colums = df.columns[df.isnull().any()].tolist()
    if len(null_colums) == 0:
        return None
    
    return df[df.isnull().any(axis=1)]


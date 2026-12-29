import re
import requests
import pandas as pd
from io import StringIO
import time

from src.modules.league_structure.arenas.domain.arena import Arena
from data_mappings.data_dictionaries import FORMER_ARENA_NAMES

HEADERS = {"User-Agent": "NBAArenaEnricher/1.0 (pablodoza11@gmail.com)"}
WIKI_LIST_URL = "https://en.wikipedia.org/wiki/List_of_NBA_arenas"
WIKI_API_URL = "https://en.wikipedia.org/w/api.php"

ARENA = "Arena"
CAPACITY = "Capacity"
TEAM = "Team"
YEARS_USED = "Years used"
OPENED = "Opened"

def fetch_arenas_table() -> dict[str, dict]:
    '''Parse wiki NBA arenas table to obtain capacity and opened year date'''

    current_df = _get_current_df(ARENA, CAPACITY)
    if current_df is None:
        raise ValueError("Could not find the NBA arenas table on the page.")
    
    wiki_data = {}
    for _, row in current_df.iterrows():
        name = re.sub(r"\[[^\]]*\]", "", str(row[ARENA])).strip()
        cap_raw = re.sub(r"[^\d]", "", str(row[CAPACITY]).split("[")[0])
        opened_raw = re.sub(r"[^\d]", "", str(row[OPENED]).split("[")[0])
    
        wiki_data[name] = {
            "comercial_name": name,
            "capacity": int(cap_raw) if cap_raw else None,
            "opened_year": int(opened_raw[:4]) if opened_raw else None,
        }

    return wiki_data



def fetch_wiki_coordinates(page_title: str) -> tuple[float | None, float | None]:
    """Latitude and longitude coordinates of arenas from MediaWiki API."""
    params = {
        "action": "query",
        "titles": page_title,
        "prop": "coordinates",
        "format": "json",
        "redirects": 1,
    }

    response = requests.get(WIKI_API_URL, headers=HEADERS, params=params, timeout=10)
    if response.status_code != 200:
        raise RuntimeError(
            f"MediaWiki API status {response.status_code} for '{page_title}': "
            f"{response.text[:300]!r}"
        )

    try:
        payload = response.json()
    except ValueError as exc:
        raise ValueError(
            f"Non-JSON response for '{page_title}' "
            f"(status={response.status_code}, content-type={response.headers.get('Content-Type')}): "
            f"{response.text[:300]!r}"
        ) from exc

    pages = payload.get("query", {}).get("pages", {})
    for page in pages.values():
        coords = page.get("coordinates")
        if coords:
            return coords[0]["lat"], coords[0]["lon"]

    return None, None



def fetch_former_names() -> dict[str, list[str]]:
    """Return configured former arena names keyed by current commercial arena name."""
    return {name: list(aliases) for name, aliases in FORMER_ARENA_NAMES.items()}
                        

def enrich_arena(arena: Arena, wiki_table: dict[str, dict], former_names_by_arena: dict[int, list[str]]) -> Arena:
    """Merge Wikipedia table stats and coordinates into an Arena object."""
    former_names = former_names_by_arena.get(arena.comercial_name)
    if former_names:
        arena.former_names = former_names
        
    entry = wiki_table.get(arena.comercial_name)
    if entry is None:
        return arena
    
    lat, lon = fetch_wiki_coordinates(entry["comercial_name"])
    time.sleep(0.4)

    _assign_if_present(arena, "capacity", entry.get("capacity"))
    _assign_if_present(arena, "opened_year", entry.get("opened_year"))
    _assign_if_present(arena, "latitude", lat)
    _assign_if_present(arena, "longitude", lon)

    return arena


def _assign_if_present(target: object, attr: str, value: object) -> None:
    if value is not None:
        setattr(target, attr, value)


def _has_columns(df: pd.DataFrame, *required_columns: str) -> bool:
    return all(col in df.columns for col in required_columns)


def _get_current_df(*required_columns: str) -> pd.DataFrame | None:
    resp = requests.get(WIKI_LIST_URL, headers=HEADERS, timeout=15)
    resp.raise_for_status()

    tables = pd.read_html(StringIO(resp.text))
    return next(
        (t for t in tables if _has_columns(t, *required_columns)),
        None,
    )
    

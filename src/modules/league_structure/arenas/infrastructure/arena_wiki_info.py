import re
import requests
import pandas as pd
from io import StringIO

from src.modules.league_structure.arenas.domain.arena import Arena
from src.modules.league_structure.teams.application.list_teams import ListTeamsUseCase

HEADERS = {"User-Agent": "NBAArenaEnricher/1.0 (contact@example.com)"}
WIKI_LIST_URL = "https://en.wikipedia.org/wiki/List_of_NBA_arenas"
WIKI_API_URL = "https://en.wikipedia.org/w/api.php"

ARENA = "Arena"
CAPACITY = "Capacity"

def fetch_arenas_table() -> dict[str, dict]:
    '''Parse wiki NBA arenas table to obtain capacity and opened year date'''
    resp = requests.get(WIKI_LIST_URL, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    
    tables = pd.read_html(StringIO(resp.text)) # list of one dataframe per table tag
    current_df = next((t for t in tables if ARENA in t.columns and CAPACITY in t.columns), None)
    if current_df is None:
        raise ValueError("Could not find the NBA arenas table on the page.")
    
    wiki_data = {}
    for _, row in current_df.iterrows():
        name = re.sub(r"\[.*?\]", "", str(row["Arena"])).strip()
        cap_raw = re.sub(r"[^\d]", "", str(row["Capacity"]).split("[")[0])
        opened_raw = re.sub(r"[^\d]", "", str(row["Opened"]).split("[")[0])
        
        wiki_data[name] = {
            "comercial_name": name,
            "capacity": int(cap_raw) if cap_raw else None,
            "opened_year": int(opened_raw[:4]) if opened_raw else None,
        }
        
    return wiki_data

def fetch_wiki_coordinates(page_title: str) -> tuple[float | None, float | None]:
    '''Latitute and longitude coordinates of arenas from WikiMedia API'''
    params = {
        "action": "query",
        "titles": page_title,
        "prop": "coordinates",
        "format": "json",
        "redirects": 1,
    }
    
    resp = requests.get(WIKI_API_URL, headers=HEADERS, params=params, timeout=10).json()
    pages = resp.get("query", {}).get("pages", {})
    for page in pages.values():
        coords = page.get("coordinates")
        if coords:
            return coords[0]["lat"], coords[0]["lon"]
    return None, None


def enrich_arena(arena: Arena, wiki_table: dict[str, dict]) -> Arena:
    """Merge Wikipedia table stats and coordinates into an Arena object."""
    key = arena.comercial_name
    entry = wiki_table.get(key)

    if entry:
        arena.capacity = entry["capacity"]
        arena.opened_year = entry["opened_year"]
        lat, lon = fetch_wiki_coordinates(entry["comercial_name"])
        arena.latitude = lat
        arena.longitude = lon

    return arena

    
    

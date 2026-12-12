import re
import requests
import pandas as pd
from io import StringIO
from bs4 import BeautifulSoup, Tag

from src.modules.league_structure.arenas.domain.arena import Arena
from src.modules.league_structure.teams.application.list_teams import ListTeamsUseCase
from src.modules.league_structure.teams.domain.team_repository import TeamRepository


HEADERS = {"User-Agent": "NBAArenaEnricher/1.0 (contact@example.com)"}
WIKI_LIST_URL = "https://en.wikipedia.org/wiki/List_of_NBA_arenas"
WIKI_API_URL = "https://en.wikipedia.org/w/api.php"

ARENA = "Arena"
CAPACITY = "Capacity"
TEAM = "Team"
YEARS_USED = "Years used"
OPENED = "Opened"
    

def fetch_arenas_table() -> dict[str, dict]:
    '''Parse wiki NBA arenas table to obtain capacity and opened year date'''
    tables = _fetch_wiki_tables()
    current_df = _get_current_arenas_df(tables)
    if current_df is None:
        raise ValueError("Could not find the NBA arenas table on the page.")
    
    wiki_data = {}
    for _, row in current_df.iterrows():
        name = re.sub(r"\[.*?\]", "", str(row[ARENA])).strip()
        cap_raw = re.sub(r"[^\d]", "", str(row[CAPACITY]).split("[")[0])
        opened_raw = re.sub(r"[^\d]", "", str(row[OPENED]).split("[")[0])
        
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

def fetch_former_names(team_repo: TeamRepository) -> dict[int, list[str]]:
    '''Retrieve arena former name's per NBA team'''
    teams = ListTeamsUseCase(team_repo).execute()
    tables = _fetch_wiki_tables()
    print(tables)
    formers_df = _get_former_arenas_dfs(tables)
    if not formers_df:
        raise ValueError("Could not find the NBA arenas table on the page.")
    
    former_names_by_arena: dict[int, list[str]] = {}
    
    for team in teams:
        if team.arena_id is None:
            continue
        
        target_team = _clean_text(team.full_name).lower()
        team_names: list[str] = former_names_by_arena.setdefault(team.arena_id, [])
        
        for df in formers_df:
            for _, row in df.iterrows():
                row_team = _clean_text(str(row[TEAM])).lower()
                if row_team == target_team:
                    for name in _extract_names(str(row[ARENA])):
                        if name not in team_names:
                            team_names.append(name)
    
    return former_names_by_arena
                        

def enrich_arena(arena: Arena, wiki_table: dict[str, dict], former_names_by_arena: dict[int, list[str]]) -> Arena:
    """Merge Wikipedia table stats and coordinates into an Arena object."""
    former_names = former_names_by_arena.get(arena.id)
    if former_names:
        arena.former_names = former_names
        
    entry = wiki_table.get(arena.comercial_name)
    if entry is None:
        return arena
    
    lat, lon = fetch_wiki_coordinates(entry["comercial_name"])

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

def _heading_context(tag: Tag) -> str:
    headings: list[str] = []
    for prev in tag.find_all_previous(["h2", "h3", "h4"]):
        text = prev.get_text(" ", strip=True).replace("[edit]", "").strip()
        if text:
            headings.append(text)
    return " > ".join(reversed(headings))

def _fetch_wiki_tables() -> list[pd.DataFrame]:
    resp = requests.get(WIKI_LIST_URL, headers=HEADERS, timeout=15)
    resp.raise_for_status()  
    
    soup = BeautifulSoup(resp.text, "html.parser")
    results: list[tuple[str, pd.DataFrame]] = []

    for table in soup.find_all("table"):
        section_path = _heading_context(table).lower()
        parsed = pd.read_html(StringIO(str(table)))
        if parsed:
            results.append((section_path, parsed[0]))

    return results

def _get_current_arenas_df(
    tables: list[tuple[str, pd.DataFrame]],
) -> pd.DataFrame | None:
    for section_path, df in tables:
        if "current arenas" in section_path and _has_columns(df, ARENA, CAPACITY, OPENED):
            return df
    return None

def _get_former_arenas_dfs(
    tables: list[tuple[str, pd.DataFrame]],
) -> list[pd.DataFrame]:
    matched: list[pd.DataFrame] = []
    for section_path, df in tables:
        if "former arenas" not in section_path:
            continue
        if "defunct" in section_path or "neutral" in section_path:
            continue
        if _has_columns(df, TEAM, ARENA):
            df = df.copy()
            df[TEAM] = df[TEAM].ffill()
            matched.append(df)
    return matched
    
    
def _clean_text(value: object) -> str:
    if value is None or pd.isna(value):
        return ""
    text = re.sub(r"\[.*?\]", "", str(value))
    return re.sub(r"\s+", " ", text).strip()

def _extract_names(cell_text: str) -> list[str]:
    """Return all arena names from a cell, stripping year ranges in parentheses."""
    cleaned = _clean_text(cell_text)
    if not cleaned:
        return []

    # If the cell has "Name (1998–2003) Other Name (2003–2009)" entries, take the name before each '('
    paren_names = [
        _clean_text(part.split("(")[0])
        for part in re.split(r"\)\s*", cleaned)
        if _clean_text(part.split("(")[0])
    ]
    if paren_names and "(" in cleaned:
        return paren_names

    # Otherwise split on newlines or semicolons if multiple entries appear in one cell
    parts = [
        _clean_text(re.sub(r"\s*\([^)]*\)", "", line))
        for line in re.split(r"[\n;]+", cleaned)
    ]
    return [p for p in parts if p]

    

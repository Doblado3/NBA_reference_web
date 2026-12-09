from itertools import count
import time
from nba_api.stats.endpoints.teaminfocommon import TeamInfoCommon
from src.modules.league_structure.divisions.domain.division import Division
from src.modules.league_structure.divisions.infrastructure.division_trophies_names import resolve_pioneer_figure
from nba_api.stats.static import teams as static_teams

DIVISION_NAME = "TEAM_DIVISION"
CONFERENCE_NAME = "TEAM_CONFERENCE"
NBA_DIVISIONS_NUMBER = 6

_CONFERENCE_MAP: dict[str, str] = {
    "East" : "EAST",
    "West" : "WEST",
    "EAST" : "EAST",
    "WEST" : "WEST"
}

def _normalize_conference(raw_conference: str) -> str:
    key = raw_conference.strip()
    return _CONFERENCE_MAP.get(key) or _CONFERENCE_MAP.get(key.upper())

def fetch_divisions_info(sleep_seconds: float = 0.6) -> list[Division]:
    seen_divisions: dict[str, Division] = {}
    next_id = count(start=1)
    
    for team in static_teams.get_teams():
        endpoint = TeamInfoCommon(team_id=team["id"])
        division_info_df = endpoint.team_info_common.get_data_frame()
        
        if division_info_df.empty:
            continue
        
        row = division_info_df.iloc[0]
        division_name = str(row[DIVISION_NAME]).strip()
        if not division_name or division_name in seen_divisions:
            if sleep_seconds > 0:
                time.sleep(sleep_seconds)
            continue
        
        conference_name = _normalize_conference(str(row[CONFERENCE_NAME]))
        pioneer_figure = resolve_pioneer_figure(division_name)
                
        seen_divisions[division_name] = Division(
            id=next(next_id),
            name=division_name,
            conference=conference_name,
            pioneer_figure=pioneer_figure 
        )
        
        if len(seen_divisions) == NBA_DIVISIONS_NUMBER:
            break
        
        if sleep_seconds > 0:
            time.sleep(sleep_seconds)
            
    return list(seen_divisions.values())
    
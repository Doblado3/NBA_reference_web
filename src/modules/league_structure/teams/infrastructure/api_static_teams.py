from nba_api.stats.static import teams as static_teams_info

from src.modules.league_structure.teams.domain.team import Team
from src.modules.league_structure.teams.utils.data_dictionaries import TEAM_TO_ARENA_ID_MAP
    
def fetch_static_teams() -> list[Team]:
    static_teams = _build_static_teams()
    
    for team in static_teams:
        # Simpler option than Wiki API call, with its trade-offs
        team.arena_id = TEAM_TO_ARENA_ID_MAP.get(team.full_name)
        
    return static_teams
    
    
def _build_static_teams() -> list[Team]:
    return [
        Team(
            id=item["id"],
            full_name=item["full_name"],
            abbreviation=item["abbreviation"],
            nickname=item["nickname"],
            city=item["city"],
            state=item["state"],
            year_founded=item["year_founded"]
        )
        
        for item in static_teams_info.get_teams()
    ]
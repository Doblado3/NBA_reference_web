from nba_api.stats.static import teams as static_teams_info
from nba_api.stats.endpoints.teaminfocommon import TeamInfoCommon

from src.modules.league_structure.teams.domain.team import Team

TEAM_DIVISION = "TEAM_DIVISION"
    
def fetch_static_teams() -> list[Team]:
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

def fetch_division_name(id: int) -> str:
    if not id:
       return ""
     
    team_division_df = TeamInfoCommon(id).team_info_common.get_data_frame()
    return str(team_division_df[TEAM_DIVISION].iloc[0]).strip()
    
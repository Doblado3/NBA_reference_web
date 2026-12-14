from nba_api.stats.static import teams as static_teams_info

from src.modules.league_structure.teams.domain.team import Team
    
    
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
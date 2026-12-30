from src.modules.league_structure.teams.domain.team import Team
from src.modules.league_structure.teams.infrastructure.postgres_team_model import TeamModel


class FakeTeamRepository:
    def __init__(self, teams: list[Team] | None) -> None:
        self.teams: dict[int, Team] = {team.id for team in (teams or [])} 

    def get_by_id(self, team_id: int) -> Team | None:
            if not team_id:
                return None
            return self.teams[team_id] if team_id in self.teams else None
        
    def list_all(self) -> list[Team]:
        return [team for team in self.teams]
    
    
    def save(self, team: Team) -> None:
        if team.id not in self.teams:
            self.teams[team.id] = team
        
    def get_by_ids(self, team_ids: list[int], max_teams: int) -> list[Team]:
        if not team_ids or max_teams <= 0:
            return []
        
        limited_ids = team_ids[:max_teams]
        return [
            self.teams[team_id]
            for team_id in limited_ids
            if team_id in self.teams
        ]
        
    
    def search_by_name(self, user_query: str, limit: int = 10) -> list[Team]:
        cleaned = user_query.strip()
        if not cleaned or limit < 0:
            return []
        
        needle = cleaned.casefold()
        matches = [
            team
            for team in self.teams.values()
            if needle in team.full_name.casefold()
        ]
        matches.sort(key=lambda team: team.full_name.casefold())
        return matches[:limit]
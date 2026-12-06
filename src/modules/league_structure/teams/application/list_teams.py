from dataclasses import dataclass
from src.modules.league_structure.teams.domain.team_repository import TeamRepository

@dataclass(frozen=True)
class TeamSummary:
    id: int
    full_name: str
    abbreviation: str
    nickname: str
    city: str
    state: str
    year_founded: int
    
class ListTeamsUseCase:
    def __init__(self, team_repo: TeamRepository) -> None:
        self.team_repo = team_repo
        
    def execute(self) -> list[TeamSummary]:
        teams = self.team_repo.list_all()
        
        return [
            TeamSummary(
                id=t.id,
                full_name=t.full_name,
                abbreviation=t.abbreviation,
                nickname=t.nickname,
                city=t.city,
                state=t.state,
                year_founded=t.year_founded
                
            )
            for t in teams
        ]
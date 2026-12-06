from collections.abc import Callable
from src.modules.league_structure.teams.domain.team import Team
from src.modules.league_structure.teams.domain.team_repository import TeamRepository

class SyncTeamsUseCase:
    def __init__(self, team_repo: TeamRepository,
                 fetch_teams: Callable[[], list[Team]]) -> None:
        self._team_repo = team_repo
        self._fetch_teams = fetch_teams
        
        
    def execute(self) -> int:
        teams = self._fetch_teams()
        for team in teams:
            self._team_repo.save(team)
        return len(teams)
        
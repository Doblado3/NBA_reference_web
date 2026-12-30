from collections.abc import Callable

from src.modules.league_structure.teams.domain.team import Team
from src.modules.league_structure.teams.domain.team_repository import TeamRepository
from src.modules.league_structure.divisions.domain.division_repository import DivisionRepository

class SyncTeamsUseCase:
    def __init__(self, team_repo: TeamRepository, fetch_teams: Callable[[], list[Team]],
                 division_repo: DivisionRepository,
                 get_division_name: Callable[[int], str],
                 get_arena_id: Callable[[str], int | None]) -> None:
        
        self._team_repo = team_repo
        self._fetch_teams = fetch_teams
        self._division_repo = division_repo
        self._get_division_name = get_division_name
        self._get_arena_id = get_arena_id
        
        
    def execute(self) -> int:
        teams = self._fetch_teams()
        for team in teams:

            division_name = self._get_division_name(team.id)
            division = self._division_repo.get_by_name(division_name=division_name)
            if division is not None:
                team.division_id = division.id
            team.arena_id = self._get_arena_id(team.full_name)
            
            self._team_repo.save(team)
        return len(teams)
        
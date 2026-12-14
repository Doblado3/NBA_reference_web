from collections.abc import Callable

from src.modules.league_structure.teams.domain.team import Team
from src.modules.league_structure.teams.domain.team_repository import TeamRepository
from src.modules.league_structure.divisions.domain.division_repository import DivisionRepository
from src.modules.league_structure.arenas.domain.arena_repository import ArenaRepository

from data_mappings.data_dictionaries import TEAM_TO_ARENA_ID_MAP
from nba_api.stats.endpoints.teaminfocommon import TeamInfoCommon

TEAM_DIVISION = "TEAM_DIVISION"


class SyncTeamsUseCase:
    def __init__(self, team_repo: TeamRepository,
                 fetch_teams: Callable[[], list[Team]],
                 division_repo: DivisionRepository,
                 arena_repo: ArenaRepository) -> None:
        
        self._team_repo = team_repo
        self._fetch_teams = fetch_teams
        self._division_repo = division_repo
        self._arena_repo = arena_repo
        
        
    def execute(self) -> int:
        teams = self._fetch_teams()
        for team in teams:
            
            team_division_df = TeamInfoCommon(team.id).team_info_common.get_data_frame()
            team_division = str(team_division_df[TEAM_DIVISION].iloc[0]).strip()
            team.division_id = self._division_repo.get_by_name(division_name=team_division).id
            
            team.arena_id = TEAM_TO_ARENA_ID_MAP.get(team.full_name)
            
            self._team_repo.save(team)
        return len(teams)
        
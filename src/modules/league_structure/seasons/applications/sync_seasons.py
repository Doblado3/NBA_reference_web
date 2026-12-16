from collections.abc import Callable

from src.modules.league_structure.seasons.domain.season_repository import SeasonRepository
from src.modules.league_structure.seasons.domain.season import Season

class SyncSeasonsUsecase:
    
    def __init__(self, season_repo: SeasonRepository,
                 fetch_seasons: Callable[[], list[Season]]) -> None:
        
        self._season_repo = season_repo
        self._fetch_seasons = fetch_seasons
        
    def execute(self) -> int:
        seasons = self._fetch_seasons()
        for season in seasons:
            self._season_repo.save(season)
        return len(seasons)
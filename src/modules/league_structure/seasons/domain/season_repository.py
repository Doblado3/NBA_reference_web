from typing import Protocol

from src.modules.league_structure.seasons.domain.season import Season

class SeasonRepository(Protocol):
    
    def save(self, season: Season) -> None: ...
    
    def list_all(self) -> list[Season]: ...
    def get_by_code(self, season_code: str) -> Season | None: ...
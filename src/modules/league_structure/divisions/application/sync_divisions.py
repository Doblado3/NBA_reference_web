from collections.abc import Callable
from src.modules.league_structure.divisions.domain.division import Division
from src.modules.league_structure.divisions.domain.division_repository import DivisionRepository


class SyncDivisionsUseCase:
    def __init__(self, division_repo: DivisionRepository,
                 fetch_divisions: Callable[[], list[Division]]) -> None:
        self._division_repo = division_repo
        self._fetch_divisions = fetch_divisions
        
        
    def execute(self) -> int:
        divisions = self._fetch_divisions()
        for division in divisions:
            self._division_repo.save(division)
        return len(divisions)
        
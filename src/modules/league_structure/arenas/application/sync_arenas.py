# Did not found a single sour of complete information, gotta mix multiple
from collections.abc import Callable

from src.modules.league_structure.arenas.domain.arena_repository import ArenaRepository
from src.modules.league_structure.arenas.domain.arena import Arena


class SyncArenasUseCase:
    def __init__(self, arena_repo: ArenaRepository,
                 fetch_arenas: Callable[[], list[Arena]]) -> None:
        self._arena_repo = arena_repo
        self._fetch_arenas = fetch_arenas
        
        
    def execute(self) -> int:
        arenas = self._fetch_arenas()
        for arena in arenas:
            self._arena_repo.save(arena)
        return len(arenas)

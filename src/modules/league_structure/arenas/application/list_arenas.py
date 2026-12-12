from dataclasses import dataclass

from src.modules.league_structure.arenas.domain.arena_repository import ArenaRepository

@dataclass(frozen=True)
class ArenaSummary:
    id: int
    comercial_name: str
    former_names: list[str]
    timezone: str
    latitude: float
    longitude: float
    capacity: int
    opened_year: int
    
    
class ListArenasUseCase:
    def __init__(self, arena_repo: ArenaRepository) -> None:
        self.arena_repo = arena_repo
        
    def execute(self) -> list[ArenaSummary]:
        arenas = self.arena_repo.list_all()
        
        return [
            ArenaSummary(
                id=a.id,
                comercial_name=a.comercial_name,
                former_names=a.former_names,
                timezone=a.timezone,
                latitude=a.latitude,
                longitude=a.longitude,
                capacity=a.capacity,
                opened_year=a.opened_year,
            )
            
            for a in arenas
        ]
        
        
    
from dataclasses import dataclass

from modules.league_structure.arenas.domain.arena import Arena
from src.modules.league_structure.arenas.domain.arena import Arena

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
    
    
    @classmethod
    def from_domain(cls, arena: Arena) -> "ArenaSummary":
        return cls(
            id=arena.id,
            comercial_name=arena.comercial_name,
            former_names=arena.former_names,
            timezone=arena.timezone,
            latitude=arena.latitude,
            longitude=arena.longitude,
            capacity=arena.capacity,
            opened_year=arena.opened_year,
        )
        
    
        
        
        
    
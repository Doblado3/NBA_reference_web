from sqlalchemy.orm import Session

from src.modules.league_structure.arenas.infrastructure.postgres_arena_model import ArenaModel
from src.modules.league_structure.arenas.domain.arena import Arena

def to_domain(row: "ArenaModel") -> Arena:
    return Arena(
        id=row.id,
        comercial_name=row.comercial_name,
        former_names=row.former_names,
        timezone=row.timezone,
        latitude=row.latitude,
        longitude=row.longitude,
        capacity=row.capacity,
        opened_year=row.opened_year
    )

class PostgresArenaRepository:
    
    def __init__(self, session: Session) -> None:
        self._session = session
        
    def get_by_id(self, arena_id: int) -> Arena | None:
        row = self._session.get(ArenaModel, arena_id)
        return to_domain(row) if row else None
    
    def list_all(self) -> list[Arena]:
        rows = self._session.query(ArenaModel).order_by(ArenaModel.opened_year).all()
        return [to_domain(row) for row in rows]
    
    def get_by_ids(self, arenas_ids: list[int]) -> list[Arena]:
        if not arenas_ids:
            return []
        
        rows = (
            self._session.query(ArenaModel)
            .filter(ArenaModel.id.in_(arenas_ids))
            .all()
        )
        
        return [to_domain(row) for row in rows]
    
    def get_by_comercial_name(self, comercial_arena: str) -> Arena | None:
        
        row = (
            self._session.query(ArenaModel)
            .filter(ArenaModel.comercial_name == comercial_arena)
            .one_or_none()
        )
    
        return to_domain(row) if row else None
    
    def save(self, arena: Arena) -> None:
        row = self._session.get(ArenaModel, arena.id)
        if row is None:
            row = ArenaModel(id=arena.id)
            self._session.add(row)
            
        row.comercial_name = arena.comercial_name
        row.former_names = arena.former_names
        row.timezone = arena.timezone
        row.latitude = arena.latitude
        row.longitude = arena.longitude
        row.capacity = arena.capacity
        row.opened_year = arena.opened_year
        self._session.commit()
        
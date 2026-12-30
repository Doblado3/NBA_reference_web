from src.modules.league_structure.divisions.domain.division import Division
from src.modules.league_structure.divisions.infrastructure.postgres_division_model import DivisionModel
from sqlalchemy.orm import Session

def to_domain(row: "DivisionModel") -> Division:
    return Division(
        id=row.id,
        name=row.name,
        conference=row.conference,
        pioneer_figure=row.pioneer_figure
    )
    
class PostgresDivisionRepository:
    def __init__(self, session: Session) -> None:
        self._session = session
        
        
    def get_by_id(self, division_id: int) -> Division | None:
        row = self._session.get(DivisionModel, division_id)
        return to_domain(row) if row else None
    
    def list_all(self) -> list[Division]:
        rows = self._session.query(DivisionModel).order_by(DivisionModel.conference, DivisionModel.name).all()
        return [to_domain(row) for row in rows]
    
    def get_by_name(self, division_name: str) -> Division | None:
        if not division_name:
            return None
        row = (
            self._session.query(DivisionModel)
            .filter(DivisionModel.name == division_name)
            .one_or_none()
        )
    
        return to_domain(row) if row else None
    
    def get_by_ids(self, division_ids: list[int]) -> list[Division]:
        if not division_ids:
            return []
        
        rows = (
            self._session.query(DivisionModel)
            .filter(DivisionModel.id.in_(division_ids))
            .all()
        )
        
        return [to_domain(row) for row in rows]
        
    def save(self, division: Division) -> None:
        row = self._session.get(DivisionModel, division.id)
        if row is None:
            row=DivisionModel(id=division.id)
            self._session.add(row)
            
        row.name=division.name
        row.conference=division.conference
        row.pioneer_figure=division.pioneer_figure
        self._session.commit()
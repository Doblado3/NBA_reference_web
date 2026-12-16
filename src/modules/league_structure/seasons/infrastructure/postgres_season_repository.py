from sqlalchemy.orm import Session

from src.modules.league_structure.seasons.domain.season import Season
from src.modules.league_structure.seasons.infrastructure.postgres_season_model import SeasonModel

def to_domain(row: "SeasonModel") -> Season:
    return Season(
        id=row.id,
        code=row.code,
        nba_season_id=row.nba_season_id,
        season_start_date=row.season_start_date,
        season_end_date=row.season_end_date,
        current=row.current
    )    
    
class PostgresSeasonRepository:
    
    def __init__(self, session: Session) -> None:
        self._session = session
        
    def list_all(self) -> list[Season]:
        rows = self._session.query(SeasonModel).order_by(SeasonModel.id).all()
        return [to_domain(row) for row in rows]
    
    def get_by_code(self, season_code: str) -> Season | None:
        row = (
            self._session.query(SeasonModel)
            .filter(SeasonModel.code == season_code)
            .one_or_none()
        )
        return to_domain(row) if row else None
    
    def save(self, season: Season) -> None:
        row = self._session.get(SeasonModel, season.id)
        if row is None:
            row = SeasonModel(id=season.id)
            self._session.add(row)
            
        row.code = season.code
        row.nba_season_id = season.nba_sesion_id
        row.season_start_date = season.season_start_date
        row.season_end_date = season.season_end_date
        row.current = season.current
        self._session.commit()
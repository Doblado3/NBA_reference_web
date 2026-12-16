from src.app.extensions import Base
from src.app.constants import LEAGUE_STRUCTURE_SCHEMA, SCHEMA

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Date, Boolean
from datetime import date

class SeasonModel(Base):
    __tablename__ = 'seasons'
    __table_args__ = {SCHEMA : LEAGUE_STRUCTURE_SCHEMA}
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    nba_season_id: Mapped[str] = mapped_column(String, unique=True)
    season_start_date: Mapped[date] = mapped_column(Date, nullable=True)
    season_end_date: Mapped[date] = mapped_column(Date, nullable=True)
    current: Mapped[bool] = mapped_column(Boolean)
    
    
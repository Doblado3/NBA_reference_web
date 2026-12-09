from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from src.app.extensions import Base
from src.app.constants import LEAGUE_STRUCTURE_SCHEMA


class TeamModel(Base):
    __tablename__ = "teams"
    __table_args__ = {"schema" : LEAGUE_STRUCTURE_SCHEMA}
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    full_name: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    abbreviation: Mapped[str] = mapped_column(String, unique=True)
    nickname: Mapped[str] = mapped_column(String)
    city: Mapped[str] = mapped_column(String, nullable=False)
    state: Mapped[str] = mapped_column(String, nullable=False)
    year_founded: Mapped[int] = mapped_column(Integer, nullable=False) 
    
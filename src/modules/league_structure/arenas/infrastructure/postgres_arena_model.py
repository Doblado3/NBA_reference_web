from src.app.extensions import Base
from src.app.constants import LEAGUE_STRUCTURE_SCHEMA, SCHEMA

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, ARRAY, Float

class ArenaModel(Base):
    __tablename__ = 'arenas'
    __table_args__ = {SCHEMA : LEAGUE_STRUCTURE_SCHEMA}
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    comercial_name : Mapped[str] = mapped_column(String, nullable=False)
    former_names: Mapped[list[str]] = mapped_column(ARRAY(String), nullable=False, default=list)
    timezone: Mapped[str] = mapped_column(String)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    opened_year: Mapped[int] = mapped_column(Integer, nullable=False, unique=False)
    
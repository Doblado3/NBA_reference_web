from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey

from src.app.extensions import Base
from src.app.constants import LEAGUE_STRUCTURE_SCHEMA
from src.modules.league_structure.arenas.infrastructure.postgres_arena_model import ArenaModel
from src.modules.league_structure.divisions.infrastructure.postgres_division_model import DivisionModel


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
    
    arena_id: Mapped[int | None] = mapped_column(
        ForeignKey("league_structure.arenas.id", ondelete="SET NULL")
    )
    division_id: Mapped[int | None] = mapped_column(
        ForeignKey("league_structure.divisions.id", ondelete="SET NULL")
    )
    
    arena: Mapped["ArenaModel | None"] = relationship("ArenaModel")
    division: Mapped["DivisionModel | None"] = relationship("DivisionModel")
    
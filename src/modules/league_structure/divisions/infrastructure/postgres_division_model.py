from src.app.extensions import Base
from src.app.constants import LEAGUE_STRUCTURE_SCHEMA
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String


class DivisionModel(Base):
    __tablename__ = 'divisions'
    __table_args__ = {"schema" : LEAGUE_STRUCTURE_SCHEMA}
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    conference: Mapped[str] = mapped_column(String)
    pioneer_figure: Mapped[str] = mapped_column(String)
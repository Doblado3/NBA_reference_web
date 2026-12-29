from dataclasses import dataclass

from src.modules.league_structure.divisions.domain.division import Division

@dataclass(frozen=True)
class DivisionSummary:
    id: int
    name: str
    conference: str
    pioneer_figure: str


    @classmethod
    def from_domain(cls, division: Division) -> "DivisionSummary":
        return cls(
            id=division.id,
            name=division.name,
            conference=division.conference,
            pioneer_figure=division.pioneer_figure
        )

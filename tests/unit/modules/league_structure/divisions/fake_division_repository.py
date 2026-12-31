from src.modules.league_structure.divisions.domain.division import Division


class FakeDivisionRepository:
    def __init__(self, divisions: list[Division]) -> None:
        self._divisions: dict[str, Division] = {division.name: 
                                                division for division in (divisions or [])}

    def get_by_name(self, division_name: str) -> Division | None:
        if not division_name:
            return None
        return self._divisions.get(division_name)
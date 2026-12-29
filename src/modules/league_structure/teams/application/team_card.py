from dataclasses import dataclass

from src.modules.league_structure.teams.domain.team import Team

@dataclass(frozen=True)
class DivisionInfo:
    name: str | None = None
    conference: str | None = None

@dataclass(frozen=True)
class TeamCard:
    id: int
    full_name: str
    years_history: int | None
    division_name: str | None
    conference_name: str | None
    arena_name: str | None

    @classmethod
    def from_domain(cls, team: Team, current_year: int,
        division_name: str | None = None,
        conference_name: str | None = None,
        arena_name: str | None = None,
    ) -> "TeamCard":
        return cls(
            id=team.id,
            full_name=team.full_name,
            years_history=team.get_years_history(current_year=current_year),
            division_name=division_name,
            conference_name=conference_name,
            arena_name=arena_name,
        )

    @classmethod
    def from_domain_list(cls, teams: list[Team], current_year: int,
        arena_id_name: dict[int, str] | None = None,
        division_info: dict[int, DivisionInfo] | None = None,
    ) -> list["TeamCard"]:
        """
        Teams with no ID in a mapping get None for those fields.
        """
        arenas = arena_id_name or {}
        divisions = division_info or {}

        cards: list[TeamCard] = []
        for team in teams:
            div_name, conf_name = (
                divisions.get(team.division_id, (None, None))
                if team.division_id is not None
                else (None, None)
            )
            a_name = arenas.get(team.arena_id) if team.arena_id is not None else None
            cards.append(
                cls.from_domain(
                    team,
                    current_year,
                    division_name=div_name,
                    conference_name=conf_name,
                    arena_name=a_name
                )
            )
        return cards

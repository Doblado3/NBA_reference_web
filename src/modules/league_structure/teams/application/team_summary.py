from dataclasses import dataclass

from src.modules.league_structure.teams.domain.team import Team

@dataclass(frozen=True)
class TeamSummary:
    id: int
    full_name: str
    abbreviation: str
    nickname: str
    city: str
    state: str
    year_founded: int
    years_history: int | None = None
    arena_id: int | None = None
    division_id: int | None = None
    
    @classmethod
    def from_domain(cls, team: Team, current_year: int) -> "TeamSummary":
        return cls(
            id=team.id,
            full_name=team.full_name,
            abbreviation=team.abbreviation,
            nickname=team.nickname,
            city=team.city,
            state=team.state,
            year_founded=team.year_founded,
            years_history=team.get_years_history(current_year),
            arena_id=team.arena_id,
            division_id=team.division_id,
        )

    @classmethod
    def from_domain_list(cls, teams: list[Team], current_year: int) -> list["TeamSummary"]:
        return [cls.from_domain(t, current_year) for t in teams]
from src.modules.league_structure.divisions.domain.division import Division
from src.modules.league_structure.teams.domain.team import Team


def make_team(**overrides) -> Team:
    defaults = dict(
        id=1,
        full_name="Boston Celtics",
        abbreviation="BOS",
        nickname="Celtics",
        city="Boston",
        state="Massachusetts",
        year_founded=1946,
        arena_id=17,
        division_id=2,
    )
    defaults.update(overrides)   
    return Team(**defaults)

def make_division(**overrides) -> Division:
    defaults = dict(
        id=1,
        name="Atlantic",
        conference="East",
        pioneer_figure="Cornelius",
    )
    defaults.update(overrides)   
    return Division(**defaults)
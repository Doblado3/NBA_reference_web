import pytest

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

def test_get_years_history_none():
    team_none = make_team(year_founded=None)
    assert team_none.get_years_history(current_year=2026) is None, "Invalid Team foundation year"
    
def test_get_years_history_invalid_value():
    team_none = make_team()
    assert team_none.get_years_history(current_year=1900) is None
    
def test_get_years_history_valid():
    team = make_team(year_founded=1946)
    assert team.get_years_history(current_year=2026) == 80, "In 2025-2026 Boston Celtics celebrated it's 80 anniversary"
    
def test_get_years_history_exception():
    team = make_team()
    with pytest.raises(TypeError):
        team.get_years_history()


def test_equals_valid():
    team_one = make_team()
    team_two = make_team()
    assert team_one == team_two
    
def test_equals_wrong():
    team_one = make_team()
    team_two = make_team(id=2)
    assert team_one != team_two

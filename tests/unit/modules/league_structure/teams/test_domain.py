import pytest

from tests.unit.modules.league_structure.teams.make_team_helper import make_team


def test_get_years_history_none():
    team_none = make_team(year_founded=None)
    assert team_none.get_years_history(current_year=2026) is None
    
def test_get_years_history_invalid_value():
    team_none = make_team()
    assert team_none.get_years_history(current_year=1900) is None
    
def test_get_years_history_valid():
    team = make_team(year_founded=1946)
    assert team.get_years_history(current_year=2026) == 80


def test_equals_valid():
    team_one = make_team()
    team_two = make_team()
    assert team_one == team_two
    
def test_equals_wrong():
    team_one = make_team()
    team_two = make_team(id=2)
    assert team_one != team_two

def test_invalid_id_0_raises_value_error():
    with pytest.raises(ValueError, match="Invalid ID value"):
        make_team(id=0)

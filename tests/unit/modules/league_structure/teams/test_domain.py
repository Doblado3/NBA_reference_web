import pytest

from tests.unit.modules.league_structure.teams.make_team_helper import make_team

@pytest.mark.parametrize(
        ("field", "bad_value", "expected_error_msg"),
        [
            ("id", 0, "Invalid ID value"),
            ("id", -1, "Invalid ID value"),
            ("id", None, "Invalid ID value"),
            ("full_name", "", "Team must have name"),
            ("full_name", None, "Team must have name"),
            ("city", "", "Team must belong to a city"),
            ("city", None, "Team must belong to a city"),
            ("state", "", "Team must belong to a state"),
            ("state", None, "Team must belong to a state"),
            ("year_founded", -10, "Invalid foundation year for Team"),
            ("year_founded", None, "Invalid foundation year for Team")
        ],
)
def test_team_invalid_states(field, bad_value, expected_error_msg):
    with pytest.raises(ValueError, match=expected_error_msg):
        make_team(**{field: bad_value})


def test_get_years_history_invalid_current_year_value():
    team_none = make_team()
    assert team_none.get_years_history(current_year=1900) is None
    
def test_get_years_history_valid():
    team = make_team(year_founded=1946)
    assert team.get_years_history(current_year=2026) == 80

def test_equals_hashes_valid():
    team_one = make_team()
    team_two = make_team()

    set_equals = {team_one, team_two}

    assert team_one.__eq__(team_one) is True
    assert team_one == team_two
    assert hash(team_one) == hash(team_two)
    assert len(set_equals) == 1
    
def test_equals_wrong():
    team_one = make_team()
    team_two = make_team(id=2)
    assert team_one != team_two

def test_eq_not_implemented():
    team = make_team()
    assert team != "Clearly not a team"

def test_id_is_readonly():
    team = make_team()

    with pytest.raises(AttributeError):
        team.id = 5







from tests.unit.modules.league_structure.teams.make_team_helper import make_team
from src.modules.league_structure.teams.application.team_card import TeamCard

import pytest

team1 = make_team(id=2, full_name="Los Angeles Fakers", year_founded=1965)
team2 = make_team(id=3, full_name="Los Sacramento Mockers", year_founded=1982)

def test_from_domain_list():

    team_array = [team1, team2]
    teams = TeamCard.from_domain_list(team_array, 2026)

    assert len(teams) == 2
    assert teams[0].years_history == 61
    assert teams[1].years_history == 44

@pytest.mark.parametrize(
        "team, current_year, expected",
        [
        pytest.param(make_team(), 1946, 0, id="current_same_as_founded"),
        pytest.param(make_team(), 2026, 80, id="correct_history"),
        pytest.param(make_team(), 80, None, id="current_year_before_founded"),
        pytest.param(make_team(year_founded=None), 2026, None, id="invalid_founded_year")
        ],
)
def test_from_domain(team, current_year, expected):
    card = TeamCard.from_domain(
        team,
        current_year,
        division_name="Athlantic",
        conference_name="West",
        arena_name="Intuit Test"
    )
    assert card.years_history == expected

from tests.unit.modules.league_structure.teams.make_team_helper import make_team
from src.modules.league_structure.teams.application.team_summary import TeamSummary

import pytest

@pytest.mark.parametrize("team, current_year, expected",
                         [(make_team(), 1946, 0),
                         (make_team(), 2026, 80),
                         (make_team(), 80, None),
                         (make_team(year_founded=None), 2026, None)
                         ])
def test_from_domain(team, current_year, expected):
    assert TeamSummary.from_domain(team, current_year).years_history == expected
from tests.unit.modules.league_structure.teams.make_team_helper import make_team
from tests.unit.modules.league_structure.teams.fake_team_repository import FakeTeamRepository

def test_get_by_ids_ignore_max_teams():
    team = make_team()
    repo = FakeTeamRepository([team])

    assert repo.get_by_ids([1, 2, 3]) == []
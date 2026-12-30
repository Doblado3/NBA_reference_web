from tests.helpers.make_entities_helpers import make_team
from tests.unit.modules.league_structure.teams.fake_team_repository import FakeTeamRepository

def test_get_by_ids_ignore_max_teams():
    team = make_team()
    repo = FakeTeamRepository([team])

    assert len(repo.get_by_ids([1, 2, 3], max_teams=3)) == 1

def test_save():
    initial_team = make_team()
    repo = FakeTeamRepository([initial_team])

    last_team = make_team(id=2, full_name="New Team")
    repo.save(last_team)

    assert len(repo.list_all()) == 2
    assert repo.get_by_id(2) == last_team
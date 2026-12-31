from tests.helpers.make_entities_helpers import make_team
from tests.unit.modules.league_structure.teams.fake_team_repository import FakeTeamRepository

def test_get_by_ids_max_teams():
    team_1 = make_team()
    team_2 = make_team(id=2, full_name="Atlanta Testers")
    team_3 = make_team(id=3, full_name="Orlando Bloom")
    repo = FakeTeamRepository([team_1, team_2, team_3])

    result = repo.get_by_ids([1, 2, 3], max_teams=2)

    assert len(result) == 2
    assert result == [team_1, team_2]
    assert team_3 not in result

def test_save():
    initial_team = make_team()
    repo = FakeTeamRepository([initial_team])

    last_team = make_team(id=2, full_name="New Team")
    repo.save(last_team)

    assert len(repo.list_all()) == 2
    assert repo.get_by_id(2) == last_team

def test_save_idempotent():
    initial_team = make_team()
    repo = FakeTeamRepository([initial_team])

    updated_team = make_team(full_name="New Name")
    repo.save(updated_team)

    saved_team = repo.get_by_id(1)
    assert len(repo.list_all()) == 1
    assert saved_team.full_name == "New Name"
    assert saved_team == updated_team
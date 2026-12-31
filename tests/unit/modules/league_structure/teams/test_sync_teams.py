from tests.unit.modules.league_structure.divisions.fake_division_repository import FakeDivisionRepository
from tests.unit.modules.league_structure.teams.fake_team_repository import FakeTeamRepository
from tests.helpers.make_entities_helpers import make_team, make_division
from src.modules.league_structure.teams.application.sync_teams import SyncTeamsUseCase

divisions_mapper = {
    1: "Atlantic",
    2: "division_2",
    3: "division_3"
}

arenas_mapper = {
    "Boston Celtics": 1,
    "Test team": 2,
}

def _make_get_division_name(mapping: dict[int, str]):
    def _get_division_name(team_id: int) -> str | None:
        return mapping.get(team_id)

    return _get_division_name


def test_two_teams_correctly_saved():

    team_one = make_team()
    team_two = make_team(id=2, full_name="Test team")

    division_one = make_division()
    division_two = make_division(id=2, name="division_2")

    team_repo = FakeTeamRepository(None)
    division_repo = FakeDivisionRepository([division_one, division_two])
    use_case = SyncTeamsUseCase(team_repo=team_repo,
                                fetch_teams=lambda: [team_one, team_two], 
                                division_repo=division_repo, 
                                get_division_name=_make_get_division_name(divisions_mapper), 
                                get_arena_id=arenas_mapper.get)
    
    saved_count = use_case.execute()

    assert saved_count == 2
    assert team_repo.get_by_id(1).arena_id == 1
    assert team_repo.get_by_id(1).division_id == 1
    assert team_repo.get_by_id(2).division_id == 2
    assert team_repo.get_by_id(2).arena_id == 2

def test_team_no_arena_receives_none():
    division_three = make_division(id=3, name="division_3")
    team_three = make_team(id=3, full_name="San Antonio Testers", division_id=None, arena_id=99)

    team_repo = FakeTeamRepository([])
    division_repo = FakeDivisionRepository([division_three])

    use_case = SyncTeamsUseCase(
        team_repo=team_repo,
        fetch_teams=lambda: [team_three],
        division_repo=division_repo,
        get_division_name=_make_get_division_name(divisions_mapper),
        get_arena_id=arenas_mapper.get,
    )

    saved_count = use_case.execute()

    assert saved_count == 1
    saved_three = team_repo.get_by_id(3)
    assert saved_three is not None
    assert saved_three.division_id == 3
    assert saved_three.arena_id is None


def test_team_no_division_leaves_division_id_unchanged():
    team_three = make_team(id=3, full_name="San Antonio Testers", division_id=5, arena_id=None)

    team_repo = FakeTeamRepository([])
    division_repo = FakeDivisionRepository([])  

    use_case = SyncTeamsUseCase(
        team_repo=team_repo,
        fetch_teams=lambda: [team_three],
        division_repo=division_repo,
        get_division_name=_make_get_division_name(divisions_mapper),
        get_arena_id=arenas_mapper.get,
    )

    saved_count = use_case.execute()

    assert saved_count == 1
    saved_three = team_repo.get_by_id(3)
    assert saved_three is not None
    assert saved_three.division_id == 5



        


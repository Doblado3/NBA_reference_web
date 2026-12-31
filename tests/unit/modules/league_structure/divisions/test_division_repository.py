from tests.unit.modules.league_structure.divisions.fake_division_repository import FakeDivisionRepository
from tests.helpers.make_entities_helpers import make_division

def test_get_by_name():
    division_example = make_division(name="This division")
    repo = FakeDivisionRepository([division_example])

    assert repo.get_by_name("This division") is not None
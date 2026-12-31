import pytest

from src.modules.league_structure.teams.infrastructure.arena_names_lookup import fetch_arena_id

@pytest.mark.parametrize(
    ("full_name", "expected"),
    [
        ("Madison Square Garden", 101),
        ("Unknown Arena", None),
        ("", None)
    ],
)
def test_fetch_arena_id(full_name: str, expected: int | None) -> None:
    mapping = {"Madison Square Garden": 101, "O2 Arena": 202}
    assert fetch_arena_id(mapping, full_name) == expected
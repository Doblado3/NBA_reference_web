from flask import Blueprint, jsonify, request
from src.app.extensions import get_db_session
from src.modules.league_structure.teams.application.list_teams import ListTeamsUseCase
from src.modules.league_structure.teams.infrastructure.postgres_team_repository import PostgresTeamRepository

teams_bp = Blueprint("teams", __name__, url_prefix="/teams")

def _build_list_teams_use_case() -> ListTeamsUseCase:
    session = get_db_session()
    repo = PostgresTeamRepository(session)
    return ListTeamsUseCase(team_repo=repo)

@teams_bp.get("/")
def list_teams():
    use_case = _build_list_teams_use_case()
    summaries = use_case.execute()
    
    return jsonify(
         [
            {
                "id": item.id,
                "full_name": item.full_name,
                "abbreviation": item.abbreviation,
                "nickname": item.nickname,
                "city": item.city,
                "state": item.state,
                "year_founded": item.year_founded,
            }
            for item in summaries
        ]
    )
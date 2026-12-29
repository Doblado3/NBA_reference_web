from flask import Blueprint, jsonify, request
from dataclasses import asdict
from datetime import date

from src.app.extensions import get_db_session
from src.modules.league_structure.teams.application.team_summary import TeamSummary
from src.modules.league_structure.teams.application.team_card import TeamCard
from src.modules.league_structure.teams.infrastructure.postgres_team_repository import PostgresTeamRepository

teams_bp = Blueprint("teams", __name__, url_prefix="/teams")

def _build_team_repo() -> PostgresTeamRepository:
    session = get_db_session()
    return PostgresTeamRepository(session)

def _serialize_team_mappings(items: list[object]) -> list[dict]:
    return [asdict(item) for item in items]

@teams_bp.get("/")
def list_teams():
    team_repo = _build_team_repo()
    teams = team_repo.list_all()
    summaries = TeamSummary.from_domain_list(teams, current_year=date.today().year)
    return jsonify(_serialize_team_mappings(summaries))

@teams_bp.get("/search")
def search_teams():
    query = request.args.get("query", "")
    limit = request.args.get("limit", default=10, type=int)
    
    repo = _build_team_repo()
    teams = repo.search_by_name(query, limit)
    summaries = TeamSummary.from_domain_list(teams, current_year=date.today().year)
    return jsonify(_serialize_team_mappings(summaries))

@teams_bp.get("/selection")
def get_selected_teams():
    """Supports only ?ids=1,2,3"""
    raw_param = request.args.get("ids", "")
    raw_ids = [part.strip() for part in raw_param.split(',') if part]
    
    team_ids: list[int] = []
    for raw_id in raw_ids:
        try:
            team_ids.append(int(raw_id))
        except ValueError:
             return jsonify({"error": f"Invalid team id: '{raw_id}'"}), 400
         
    if len(team_ids) > 3:
        return jsonify({"error": "You can select at most 3 teams."}), 400
    
    repo = _build_team_repo()
    teams = repo.get_by_ids(team_ids, max_teams=3)
    cards = TeamCard.from_domain_list(teams, current_year=date.today().year)
    return jsonify(_serialize_team_mappings(cards))

    
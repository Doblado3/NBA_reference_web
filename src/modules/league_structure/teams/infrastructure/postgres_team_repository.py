from sqlalchemy.orm import Session
from src.modules.league_structure.teams.infrastructure.postgres_team_model import TeamModel
from src.modules.league_structure.teams.domain.team import Team

def to_domain(row: "TeamModel") -> Team:
    return Team(
        id=row.id,
        full_name=row.full_name,
        abbreviation=row.abbreviation,
        nickname=row.nickname,
        city=row.city,
        state=row.state, 
        year_founded=row.year_founded, 
        arena_id=row.arena_id,
        division_id=row.division_id
    )
    
class PostgresTeamRepository:
    def __init__(self, session: Session) -> None:
        self._session = session
        
    def get_by_id(self, team_id: int) -> Team | None:
        if not team_id:
            return None
        row = self._session.get(TeamModel, team_id)
        return  to_domain(row) if row else None
    
    def list_all(self) -> list[Team]:
        rows = self._session.query(TeamModel).order_by(TeamModel.full_name).all()
        return [to_domain(row) for row in rows]
    
    
    def save(self, team: Team) -> None:
        row = self._session.get(TeamModel, team.id)
        if row is None:
            row=TeamModel(id=team.id)
            self._session.add(row)
            
        row.full_name = team.full_name
        row.abbreviation = team.abbreviation
        row.nickname = team.nickname
        row.city = team.city
        row.state = team.state
        row.year_founded = team.year_founded
        row.arena_id = team.arena_id
        row.division_id = team.division_id
        self._session.commit()
        
    def get_by_ids(self, team_ids: list[int], max_teams: int) -> list[Team]:
        if not team_ids or max_teams <= 0:
            return []
        
        limited_ids = team_ids[:max_teams]
        rows = (
            self._session.query(TeamModel)
            .filter(TeamModel.id.in_(limited_ids))
            .all()
        )
        
        return [to_domain(row) for row in rows]
    
    def search_by_name(self, user_query: str, limit: int = 10) -> list[Team]:
        cleaned = user_query.strip()
        if not cleaned or limit < 0:
            return []
        
        rows = (
            self._session.query(TeamModel)
            .filter(TeamModel.full_name.ilike(f"%{cleaned}%"))
            .order_by(TeamModel.full_name)
            .limit(limit)
            .all()
        )
        
        return [to_domain(row) for row in rows]
        
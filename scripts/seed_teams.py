from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
    
import traceback
    
from src.app import extensions, create_app
from src.app.extensions import Base, close_db_session, get_db_session
from src.modules.league_structure.teams.infrastructure.postgres_team_model import TeamModel # Needed even unused
from src.modules.league_structure.teams.application.sync_teams import SyncTeamsUseCase
from src.modules.league_structure.teams.infrastructure.api_static_teams import fetch_static_teams
from src.modules.league_structure.teams.infrastructure.postgres_team_repository import PostgresTeamRepository

from src.modules.league_structure.divisions.infrastructure.postgres_division_repository import PostgresDivisionRepository
from src.modules.league_structure.arenas.infrastructure.postgres_arena_repository import PostgresArenaRepository




def main() -> None:
    app = create_app()
    with app.app_context():
        assert extensions.engine is not None
        
        Base.metadata.create_all(extensions.engine)
        session = get_db_session()
        try:
            team_repo = PostgresTeamRepository(session)
            division_repo = PostgresDivisionRepository(session)
            arena_repo = PostgresArenaRepository(session)
            
            use_case = SyncTeamsUseCase(
                team_repo=team_repo,
                fetch_teams=fetch_static_teams,
                division_repo=division_repo,
                arena_repo=arena_repo
            )
            count = use_case.execute()
            print(f"Synced {count} teams into PostgreSQL.")
            
        except Exception as e:
            print(f'Something when wrong {e}')
            traceback.print_exc()
            
        finally:
            close_db_session()


if __name__ == "__main__":
    main()
# Did not found a single sour of complete information, gotta mix multiple
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

for path in (str(ROOT_DIR), str(SRC_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)
        
from src.app import extensions, create_app
from src.app.extensions import Base, get_db_session, close_db_session
from src.modules.league_structure.arenas.infrastructure.postgres_arena_repository import PostgresArenaRepository
from src.modules.league_structure.teams.infrastructure.postgres_team_repository import PostgresTeamRepository
from src.modules.league_structure.arenas.application.sync_arenas import SyncArenasUseCase
from src.modules.league_structure.arenas.infrastructure.arena_postgres_population import fetch_arenas_info

import traceback


        
        
def main() -> None:
    app = create_app()
    with app.app_context():
        assert extensions.engine is not None
            
        Base.metadata.create_all(extensions.engine)
        session = get_db_session()
        try:
            arena_repo = PostgresArenaRepository(session)            
            use_case = SyncArenasUseCase(
                arena_repo=arena_repo,
                fetch_arenas=fetch_arenas_info
            )
            
            count = use_case.execute()
            print(f"Synced {count} of 30 arenas into PostgreSQL.")
            
                        
        except Exception as e:
            print(f'Something when wrong {str(e)}')
            traceback.print_exc()
                    
        finally:
            close_db_session()
            
if __name__ == "__main__":
    main()
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

for path in (str(ROOT_DIR), str(SRC_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)
        
        
import traceback

from src.app import extensions, create_app
from src.app.extensions import Base, get_db_session, close_db_session
from src.modules.league_structure.seasons.infrastructure.postgres_season_repository import PostgresSeasonRepository
from src.modules.league_structure.seasons.applications.sync_seasons import SyncSeasonsUsecase
from src.modules.league_structure.seasons.infrastructure.seasons_postgres_population import fetch_seasons_info

SEASONS_JSON_PATH = '/Users/doblado/NBA_reference_web/data_mappings/nba_seasons_dates.json'

def main() -> None:
    app = create_app()
    with app.app_context():
        assert extensions.engine is not None
        
        Base.metadata.create_all(extensions.engine)
        session = get_db_session()
        try:
            season_repo = PostgresSeasonRepository(session)
            use_case = SyncSeasonsUsecase(
                season_repo=season_repo,
                fetch_seasons=lambda: fetch_seasons_info(SEASONS_JSON_PATH)
            )
            
            count = use_case.execute()
            print(f"{count} seasons synced into DB")
            
        except Exception as e:
            print(f'Something when wrong {str(e)}')
            traceback.print_exc()
            
        finally:
            close_db_session()
            
if __name__ == "__main__":
    main()
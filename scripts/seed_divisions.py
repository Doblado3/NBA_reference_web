from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

for path in (str(ROOT_DIR), str(SRC_DIR)):
    if path not in sys.path:
        sys.path.insert(0, path)

from src.app import extensions, create_app
from src.app.extensions import Base, get_db_session, close_db_session
from src.modules.league_structure.divisions.infrastructure.postgres_division_model import DivisionModel # Needed even unused
from src.modules.league_structure.divisions.infrastructure.postgres_division_repository import PostgresDivisionRepository
from src.modules.league_structure.divisions.application.sync_divisions import SyncDivisionsUseCase
from src.modules.league_structure.divisions.infrastructure.api_divisions_info import fetch_divisions_info
    
def main() -> None:
    app = create_app()
    with app.app_context():
        assert extensions.engine is not None
        
        
        Base.metadata.create_all(extensions.engine)
        session = get_db_session()
        try:
            repo = PostgresDivisionRepository(session)
            use_case = SyncDivisionsUseCase(
                division_repo=repo,
                fetch_divisions=fetch_divisions_info
            )
            count = use_case.execute()
            print(f"Synced {count} of 6 divisions into PostgreSQL.")
            
        except Exception as e:
                    print(f'Something when wrong {e}')
                    
        finally:
            close_db_session()
        
if __name__ == "__main__":
    main()
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

class Config:
    
    SEND_FILE_MAX_AGE_DEFAULT = 0
    DATABASE_URL: str = os.environ["DATABASE_URL"]
import pandas as pd
import json
from pathlib import Path
from itertools import count
import datetime

from src.modules.league_structure.seasons.domain.season import Season

def fetch_seasons_info(dates_info_path: str) -> list[Season] | None:
     data = _obtain_json_data(dates_info_path)
     if len(data) == 0:
         return None
     
     next_id = count(start=1)
     
     return [
         Season(
             id=next(next_id),
             code=season["season"],
             nba_season_id=_format_nba_id(season["season"]),
             season_start_date=season["start_date"],
             season_end_date=season["end_date"],
             current=_check_if_current(season["start_date"])
         )
         for season in data
     ]
         
    
def _obtain_json_data(dates_info_path: str) -> list:
    path = Path(dates_info_path)
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
        
    return data

def _format_nba_id(season_code: str) -> str:
    first_year = season_code.strip().replace("–", "-").split("-")[0]
    return "2" + first_year

def _check_if_current(season_start: str) -> bool:
    start_year = int(season_start.strip().split('-')[0])
    return start_year == datetime.datetime.now().year
    
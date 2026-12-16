from datetime import date
from typing import Optional

class Season:
    
    def __init__(self, id: int, code: str, nba_season_id: str, 
                 season_start_date: Optional[date] = None,
                 season_end_date: Optional[date] = None,
                 current: bool = False):
        
        self.id = id
        self.code = code
        self.nba_sesion_id = nba_season_id
        self.season_start_date = season_start_date
        self.season_end_date = season_end_date
        self.current = current
        
    def __repr__(self):
        return (
            f'season={self.code},'
            f'start date={self.season_start_date},'
            f'end date={self.season_end_date}'
            
        )
        
    def __eq__(self, season: Season) -> bool:
        if not isinstance(season, Season):
            return NotImplemented
        
        elif not self.id or not season.id:
            return False
        
        return self.id == season.id
        
        
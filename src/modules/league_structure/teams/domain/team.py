import datetime

class Team:
    
    def __init__(self, id, full_name, abbreviation, nickname, city, state, year_founded, arena_id: int = None, division_id: int = None):
        self.id = id
        self.full_name = full_name
        self.abbreviation = abbreviation
        self.nickname = nickname
        self.city = city
        self.state = state
        self.year_founded = year_founded
        self.arena_id = arena_id
        self.division_id = division_id
        
        
        
    def __repr__(self):
        return (
            f'id={self.id},'
            f'full_name={self.full_name},'
            f'abbreviation={self.abbreviation},'
            f'nickname={self.nickname},'
            f'city={self.city},'
            f'state={self.state},'
            f'year_founded={self.year_founded}'
        )
        
    def __eq__(self, other_team) -> bool:
        if not isinstance(other_team, Team):
            return NotImplemented
        elif not self.id or not other_team.id:
            return False
        return self.id == other_team.id
        
    def get_years_history(self, current_year: int) -> int | None:
        if not self.year_founded or current_year < self.year_founded:
            return None
        return current_year - self.year_founded
        
                    
    
class Team:
    
    def __init__(self, 
                 id: int, 
                 full_name: str, 
                 abbreviation: str, 
                 nickname: str, 
                 city: str, 
                 state: str, 
                 year_founded: int, 
                 arena_id: int = None, 
                 division_id: int = None):
        if id is None or id <= 0:
            raise ValueError("Invalid ID value")
        self._id = id
        if not full_name:
            raise ValueError("Team must have name") 
        self.full_name = full_name
        self.abbreviation = abbreviation
        self.nickname = nickname
        if not city:
            raise ValueError("Team must belong to a city")
        self.city = city
        if not state:
            raise ValueError("Team must belong to a state")
        self.state = state
        if not year_founded or year_founded <= 0:
            raise ValueError("Invalid foundation year for Team")
        self.year_founded = year_founded
        self.arena_id = arena_id
        self.division_id = division_id

    @property
    def id(self):
        return self._id
           
    def __repr__(self):
        return (
            f'id={self._id},'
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
        return self._id == other_team._id

    def __hash__(self):
        return hash(self._id)
        
    def get_years_history(self, current_year: int) -> int | None:
        if current_year < self.year_founded:
            return None
        return current_year - self.year_founded
        
                    
    
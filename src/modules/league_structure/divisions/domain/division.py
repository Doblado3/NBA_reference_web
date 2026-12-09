class Division:
    
    def __init__(self, id, name, conference, pioneer_figure):
        self.id = id
        self.name = name
        self.conference = conference
        self.pioneer_figure = pioneer_figure
        
    def __repr__(self):
        return(
            f'id={self.id},'
            f'division={self.name},'
            f'conference={self.conference},'
            f'Pioneer Champ name={self.pioneer_figure}'
        )
        
    def __eq__(self,compare_division):
        if not isinstance(compare_division, Division):
            return NotImplemented
        
        elif self.id is None or compare_division.id is None:
            return False
        
        return self.id == compare_division.id
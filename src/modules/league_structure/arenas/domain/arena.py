from typing import Optional

class Arena:
    
    def __init__(self, id: int, comercial_name: str, 
                 former_names: Optional[list[str]] = None, 
                 timezone: Optional[str] = None, 
                 latitude: Optional[float] = None, 
                 longitude: Optional[float] = None, 
                 capacity: Optional[int] = None, 
                 opened_year: Optional[int] = None):
        self.id = id
        self.comercial_name = comercial_name
        self.former_names = former_names or []
        self.timezone = timezone
        self.latitude = latitude
        self.longitude = longitude
        self.capacity = capacity
        self.opened_year = opened_year
        
    def __repr__(self):
        return (
            f'id={self.id},'
            f'comercial_name={self.comercial_name}'
        )
        
    def __eq__(self, other_arena) -> bool:
        if not isinstance(other_arena, Arena):
            return NotImplemented
        
        elif not self.id or not other_arena.id:
            return False
        
        return self.id == other_arena.id
    
        
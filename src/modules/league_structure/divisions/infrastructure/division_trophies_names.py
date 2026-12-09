DIVISION_TROPHIES: dict[str, str] = {
    "Atlantic" : 'Nat "Sweetwater" Clifton',
    "Central" : "Wayne Embry",
    "Southeast" : "Earl Lloyd",
    "Northwest" : "Sam Jones",
    "Pacific" : "Chuck Cooper",
    "Southwest" : "Willis Reed",
}

def resolve_pioneer_figure(division_name: str) -> str | None:
    
    return DIVISION_TROPHIES.get(division_name)
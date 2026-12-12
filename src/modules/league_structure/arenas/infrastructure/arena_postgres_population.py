from src.modules.league_structure.arenas.domain.arena import Arena
from src.modules.league_structure.arenas.infrastructure.arena_nba_api_info import obtain_games_info, obtain_arena_nba
from src.modules.league_structure.arenas.infrastructure.arena_wiki_info import fetch_arenas_table, enrich_arena, fetch_former_names
from src.modules.league_structure.teams.domain.team_repository import TeamRepository

import time

GAME_ID = "GAME_ID"
CURRENT_TOTAL_NBA_ARENAS = 30
CURRENT_NBA_SEASON = "2026-27"

def fetch_arenas_info(team_repo: TeamRepository, sleep_seconds: float = 0.6) -> list[Arena]:
    seen_arenas: dict[str, Arena] = {}
    games_frames = obtain_games_info(CURRENT_NBA_SEASON)
    
    for df in games_frames:
        if df.empty or GAME_ID not in df.columns:
            continue
        
        for game_id in df[GAME_ID].dropna().unique():
            if len(seen_arenas) >= CURRENT_TOTAL_NBA_ARENAS:
                break
            
            obtain_arena_nba(str(game_id), seen_arenas)
            
            if sleep_seconds > 0.0:
                time.sleep(sleep_seconds)
                
        if len(seen_arenas) >= CURRENT_TOTAL_NBA_ARENAS:
            break
        
    wiki_table = fetch_arenas_table()
    former_names_by_arena = fetch_former_names(team_repo)
    
    return [enrich_arena(arena, wiki_table, former_names_by_arena)
            for arena in seen_arenas.values()]

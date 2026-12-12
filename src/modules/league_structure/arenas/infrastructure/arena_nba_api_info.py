from nba_api.stats.endpoints.leaguegamefinder import PlayerOrTeamAbbreviation, LeagueGameFinder
from nba_api.stats.endpoints import boxscoresummaryv3

from pandas import DataFrame

from src.modules.league_structure.arenas.domain.arena import Arena

ARENA_ID = "arenaId"
ARENA_NAME = "arenaName"
ARENA_TIMEZONE = "arenaTimezone"

def obtain_games_info(season: str) -> list[DataFrame]:
    '''Return info about season games, allowing to do: for game in games...'''
    finder = LeagueGameFinder(PlayerOrTeamAbbreviation.team, season_nullable=season,
                              season_type_nullable="Regular Season")
    return finder.get_data_frames()

def obtain_arena_nba(game_id: str, seen_arena: dict) -> dict[str, Arena] | None:
    '''Obtains the limite arena info that nba_api offers'''
    
    df = boxscoresummaryv3.BoxScoreSummaryV3(game_id=game_id).arena_info.get_data_frame()
    if df.empty:
        return None
    
    row = df.iloc[0]
    arena_name = str(row[ARENA_NAME]).strip()
    if not arena_name or arena_name in seen_arena:
        return None
    
    arena = Arena(
        id=int(row[ARENA_ID]),
        comercial_name=arena_name,
        timezone=str(row[ARENA_TIMEZONE])
    )
    seen_arena[arena_name] = arena
    return seen_arena
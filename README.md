# NBA_reference_web
NBA scores and stats web app built with the main porpuse of learning some python, having fun and simplifying the process of following the NBA league. 

## Modules

### League structure

The current application will have as main business entities Teams, Seasons, Conference, Divisions and Arenas. This bounded context holds the league information, franchises metadata and calendar phases. It is not likely to change much mid-season. 

Teams are structured into 2 conferences of, currently, 15 teams each and three divisions of 5 teams each per conference. This distribution marks against who each team plays the most games, building local rivalries and allowing an efficient distribution of traveling expenses, fatigue, accommodation or arena events. Each team plays four games in a season against its division rivals, an uneven number of matches against the 10 rest conference teams, 4 against 6 and and 3 against 4. Then, they each play the 15 other conference teams twice. All these matches are symmetrically divided into home games versus away games for each matchup.

The season is 82 games in total for every team. 

With the recent building of the Intuit Dome (LA Clippers) the league has a total of 30 arenas. 

### Front Office
Contracts, ContractYears, SalaryCapRules, DraftPicks, Trades

### Roster Management
Players, Coaches, Rosters (Plantillas), Injuries (¿Meter un módulo de análisis de carga física / lesiones?)

### Competition
Games, LineUps, Officials, Standings (season rankings, mark the playoff classification)

### Analytical stats

TeamBoxScores, PlayByPlayEvents, PlayerBoxScores, SeasonAverage, SeasonLeaders


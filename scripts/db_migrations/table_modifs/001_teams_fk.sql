ALTER TABLE league_structure.teams ADD COLUMN IF NOT EXISTS arena_id INTEGER REFERENCES league_structure.arenas(id) ON DELETE SET NULL;

ALTER TABLE league_structure.teams ADD COLUMN IF NOT EXISTS division_id INTEGER REFERENCES league_structure.divisions(id) ON DELETE SET NULL;
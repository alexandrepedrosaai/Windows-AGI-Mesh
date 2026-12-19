-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:windows-x64:matrix-tile:08
-- capability: matrix-tile
-- runtime: sqlite
-- platform: windows-x64
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-08','matrix-tile','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-08';

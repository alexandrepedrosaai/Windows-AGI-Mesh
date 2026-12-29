-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:windows-x64:health-probe:00
-- capability: health-probe
-- runtime: sqlite
-- platform: windows-x64
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-00','health-probe','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-00';

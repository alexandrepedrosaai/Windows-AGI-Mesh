-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:windows-x64:agent-plan:16
-- capability: agent-plan
-- runtime: sqlite
-- platform: windows-x64
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-16','agent-plan','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-16';

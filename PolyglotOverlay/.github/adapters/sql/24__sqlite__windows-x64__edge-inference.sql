-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:windows-x64:edge-inference:24
-- capability: edge-inference
-- runtime: sqlite
-- platform: windows-x64
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-24','edge-inference','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-24';

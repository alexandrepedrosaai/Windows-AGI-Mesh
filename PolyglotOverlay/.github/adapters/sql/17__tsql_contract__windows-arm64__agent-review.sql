-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:tsql-contract:windows-arm64:agent-review:17
-- capability: agent-review
-- runtime: tsql-contract
-- platform: windows-arm64
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-17','agent-review','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-17';

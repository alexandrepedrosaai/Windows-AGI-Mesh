-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:tsql-contract:linux-arm64-wsl:workflow-route:03
-- capability: workflow-route
-- runtime: tsql-contract
-- platform: linux-arm64-wsl
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-03','workflow-route','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-03';

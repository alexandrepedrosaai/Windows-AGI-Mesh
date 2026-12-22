-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:tsql-contract:azure:runtime-stop:13
-- capability: runtime-stop
-- runtime: tsql-contract
-- platform: azure
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-13','runtime-stop','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-13';

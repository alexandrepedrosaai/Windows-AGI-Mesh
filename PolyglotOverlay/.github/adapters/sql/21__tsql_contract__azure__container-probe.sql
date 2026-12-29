-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:tsql-contract:azure:container-probe:21
-- capability: container-probe
-- runtime: tsql-contract
-- platform: azure
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-21','container-probe','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-21';

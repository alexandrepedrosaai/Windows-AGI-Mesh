-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:tsql-contract:azure:deterministic-selftest:29
-- capability: deterministic-selftest
-- runtime: tsql-contract
-- platform: azure
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-29','deterministic-selftest','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-29';

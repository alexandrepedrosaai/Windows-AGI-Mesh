-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:tsql-contract:local-simulator:vector-reduce:07
-- capability: vector-reduce
-- runtime: tsql-contract
-- platform: local-simulator
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-07','vector-reduce','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-07';

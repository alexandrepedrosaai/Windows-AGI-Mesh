-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:container-oci:runtime-start:12
-- capability: runtime-start
-- runtime: sqlite
-- platform: container-oci
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-12','runtime-start','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-12';

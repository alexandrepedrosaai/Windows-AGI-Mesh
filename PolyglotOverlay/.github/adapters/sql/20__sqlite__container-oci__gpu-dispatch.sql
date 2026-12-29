-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:container-oci:gpu-dispatch:20
-- capability: gpu-dispatch
-- runtime: sqlite
-- platform: container-oci
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-20','gpu-dispatch','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-20';

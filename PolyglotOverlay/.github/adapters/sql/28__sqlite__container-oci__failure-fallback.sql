-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:container-oci:failure-fallback:28
-- capability: failure-fallback
-- runtime: sqlite
-- platform: container-oci
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-28','failure-fallback','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-28';

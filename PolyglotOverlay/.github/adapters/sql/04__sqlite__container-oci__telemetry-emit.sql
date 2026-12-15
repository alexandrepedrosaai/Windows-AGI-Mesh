-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:container-oci:telemetry-emit:04
-- capability: telemetry-emit
-- runtime: sqlite
-- platform: container-oci
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-04','telemetry-emit','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-04';

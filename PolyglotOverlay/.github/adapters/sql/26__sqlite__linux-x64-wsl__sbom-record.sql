-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:linux-x64-wsl:sbom-record:26
-- capability: sbom-record
-- runtime: sqlite
-- platform: linux-x64-wsl
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-26','sbom-record','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-26';

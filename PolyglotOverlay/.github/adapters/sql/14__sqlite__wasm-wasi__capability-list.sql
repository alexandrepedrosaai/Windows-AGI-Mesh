-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:wasm-wasi:capability-list:14
-- capability: capability-list
-- runtime: sqlite
-- platform: wasm-wasi
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-14','capability-list','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-14';

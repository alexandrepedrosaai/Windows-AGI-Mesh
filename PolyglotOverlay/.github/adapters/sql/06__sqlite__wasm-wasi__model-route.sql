-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:wasm-wasi:model-route:06
-- capability: model-route
-- runtime: sqlite
-- platform: wasm-wasi
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-06','model-route','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-06';

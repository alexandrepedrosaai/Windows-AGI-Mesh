-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: sql:sqlite:linux-x64-wsl:task-dispatch:02
-- capability: task-dispatch
-- runtime: sqlite
-- platform: linux-x64-wsl
-- status: buildable-reference
CREATE TABLE IF NOT EXISTS agimesh_capability(id TEXT PRIMARY KEY, capability TEXT NOT NULL, status TEXT NOT NULL);
INSERT OR REPLACE INTO agimesh_capability VALUES('sql-02','task-dispatch','buildable-reference');
SELECT id, capability, status FROM agimesh_capability WHERE id='sql-02';

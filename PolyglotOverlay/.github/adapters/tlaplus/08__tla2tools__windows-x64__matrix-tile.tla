---- MODULE 08__tla2tools__windows_x64__matrix_tile ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-x64:matrix-tile:08
\* capability: matrix-tile
\* runtime: tla2tools
\* platform: windows-x64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "matrix-tile"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

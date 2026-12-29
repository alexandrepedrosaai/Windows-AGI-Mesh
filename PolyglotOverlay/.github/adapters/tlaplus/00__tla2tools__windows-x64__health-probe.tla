---- MODULE 00__tla2tools__windows_x64__health_probe ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-x64:health-probe:00
\* capability: health-probe
\* runtime: tla2tools
\* platform: windows-x64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "health-probe"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

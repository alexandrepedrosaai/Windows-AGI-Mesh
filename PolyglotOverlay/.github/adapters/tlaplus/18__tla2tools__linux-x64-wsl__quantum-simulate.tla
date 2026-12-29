---- MODULE 18__tla2tools__linux_x64_wsl__quantum_simulate ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-x64-wsl:quantum-simulate:18
\* capability: quantum-simulate
\* runtime: tla2tools
\* platform: linux-x64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "quantum-simulate"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

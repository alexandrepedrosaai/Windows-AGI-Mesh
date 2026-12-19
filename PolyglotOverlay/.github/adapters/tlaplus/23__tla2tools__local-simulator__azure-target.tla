---- MODULE 23__tla2tools__local_simulator__azure_target ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:local-simulator:azure-target:23
\* capability: azure-target
\* runtime: tla2tools
\* platform: local-simulator
\* status: declarative
EXTENDS Naturals, TLC
Capability == "azure-target"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

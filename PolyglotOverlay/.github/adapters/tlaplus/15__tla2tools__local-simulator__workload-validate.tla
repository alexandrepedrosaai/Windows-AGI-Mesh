---- MODULE 15__tla2tools__local_simulator__workload_validate ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:local-simulator:workload-validate:15
\* capability: workload-validate
\* runtime: tla2tools
\* platform: local-simulator
\* status: declarative
EXTENDS Naturals, TLC
Capability == "workload-validate"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

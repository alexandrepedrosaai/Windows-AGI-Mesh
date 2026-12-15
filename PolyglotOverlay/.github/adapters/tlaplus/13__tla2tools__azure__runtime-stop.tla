---- MODULE 13__tla2tools__azure__runtime_stop ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:azure:runtime-stop:13
\* capability: runtime-stop
\* runtime: tla2tools
\* platform: azure
\* status: declarative
EXTENDS Naturals, TLC
Capability == "runtime-stop"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

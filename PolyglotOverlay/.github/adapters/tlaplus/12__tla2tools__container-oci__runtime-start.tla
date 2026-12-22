---- MODULE 12__tla2tools__container_oci__runtime_start ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:container-oci:runtime-start:12
\* capability: runtime-start
\* runtime: tla2tools
\* platform: container-oci
\* status: declarative
EXTENDS Naturals, TLC
Capability == "runtime-start"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

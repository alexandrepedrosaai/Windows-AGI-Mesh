---- MODULE 21__tla2tools__azure__container_probe ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:azure:container-probe:21
\* capability: container-probe
\* runtime: tla2tools
\* platform: azure
\* status: declarative
EXTENDS Naturals, TLC
Capability == "container-probe"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

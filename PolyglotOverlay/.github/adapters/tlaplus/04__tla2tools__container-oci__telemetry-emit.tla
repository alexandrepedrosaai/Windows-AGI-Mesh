---- MODULE 04__tla2tools__container_oci__telemetry_emit ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:container-oci:telemetry-emit:04
\* capability: telemetry-emit
\* runtime: tla2tools
\* platform: container-oci
\* status: declarative
EXTENDS Naturals, TLC
Capability == "telemetry-emit"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

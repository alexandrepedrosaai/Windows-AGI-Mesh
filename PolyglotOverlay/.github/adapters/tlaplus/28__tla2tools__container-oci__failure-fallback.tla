---- MODULE 28__tla2tools__container_oci__failure_fallback ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:container-oci:failure-fallback:28
\* capability: failure-fallback
\* runtime: tla2tools
\* platform: container-oci
\* status: declarative
EXTENDS Naturals, TLC
Capability == "failure-fallback"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

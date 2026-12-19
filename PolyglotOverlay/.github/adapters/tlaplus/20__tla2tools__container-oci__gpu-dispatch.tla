---- MODULE 20__tla2tools__container_oci__gpu_dispatch ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:container-oci:gpu-dispatch:20
\* capability: gpu-dispatch
\* runtime: tla2tools
\* platform: container-oci
\* status: declarative
EXTENDS Naturals, TLC
Capability == "gpu-dispatch"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

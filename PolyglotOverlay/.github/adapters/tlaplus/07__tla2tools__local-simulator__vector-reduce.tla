---- MODULE 07__tla2tools__local_simulator__vector_reduce ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:local-simulator:vector-reduce:07
\* capability: vector-reduce
\* runtime: tla2tools
\* platform: local-simulator
\* status: declarative
EXTENDS Naturals, TLC
Capability == "vector-reduce"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

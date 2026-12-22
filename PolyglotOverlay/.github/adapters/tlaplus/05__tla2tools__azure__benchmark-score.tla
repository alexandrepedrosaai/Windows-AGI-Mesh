---- MODULE 05__tla2tools__azure__benchmark_score ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:azure:benchmark-score:05
\* capability: benchmark-score
\* runtime: tla2tools
\* platform: azure
\* status: declarative
EXTENDS Naturals, TLC
Capability == "benchmark-score"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

---- MODULE 29__tla2tools__azure__deterministic_selftest ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:azure:deterministic-selftest:29
\* capability: deterministic-selftest
\* runtime: tla2tools
\* platform: azure
\* status: declarative
EXTENDS Naturals, TLC
Capability == "deterministic-selftest"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

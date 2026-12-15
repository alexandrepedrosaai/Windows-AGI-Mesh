---- MODULE 09__tla2tools__windows_arm64__memory_checkpoint ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-arm64:memory-checkpoint:09
\* capability: memory-checkpoint
\* runtime: tla2tools
\* platform: windows-arm64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "memory-checkpoint"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

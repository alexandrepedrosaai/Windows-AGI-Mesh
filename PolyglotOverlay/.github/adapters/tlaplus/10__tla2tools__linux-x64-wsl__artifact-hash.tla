---- MODULE 10__tla2tools__linux_x64_wsl__artifact_hash ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-x64-wsl:artifact-hash:10
\* capability: artifact-hash
\* runtime: tla2tools
\* platform: linux-x64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "artifact-hash"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

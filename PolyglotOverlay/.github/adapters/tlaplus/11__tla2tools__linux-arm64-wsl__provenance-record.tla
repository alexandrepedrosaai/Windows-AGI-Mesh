---- MODULE 11__tla2tools__linux_arm64_wsl__provenance_record ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-arm64-wsl:provenance-record:11
\* capability: provenance-record
\* runtime: tla2tools
\* platform: linux-arm64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "provenance-record"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

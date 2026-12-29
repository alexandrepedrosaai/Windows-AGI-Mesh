---- MODULE 26__tla2tools__linux_x64_wsl__sbom_record ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-x64-wsl:sbom-record:26
\* capability: sbom-record
\* runtime: tla2tools
\* platform: linux-x64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "sbom-record"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

---- MODULE 27__tla2tools__linux_arm64_wsl__conformance_report ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-arm64-wsl:conformance-report:27
\* capability: conformance-report
\* runtime: tla2tools
\* platform: linux-arm64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "conformance-report"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

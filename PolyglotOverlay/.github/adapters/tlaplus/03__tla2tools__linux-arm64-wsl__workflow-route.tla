---- MODULE 03__tla2tools__linux_arm64_wsl__workflow_route ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-arm64-wsl:workflow-route:03
\* capability: workflow-route
\* runtime: tla2tools
\* platform: linux-arm64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "workflow-route"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

---- MODULE 17__tla2tools__windows_arm64__agent_review ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-arm64:agent-review:17
\* capability: agent-review
\* runtime: tla2tools
\* platform: windows-arm64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "agent-review"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

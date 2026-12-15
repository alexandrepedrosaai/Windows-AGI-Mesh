---- MODULE 16__tla2tools__windows_x64__agent_plan ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-x64:agent-plan:16
\* capability: agent-plan
\* runtime: tla2tools
\* platform: windows-x64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "agent-plan"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

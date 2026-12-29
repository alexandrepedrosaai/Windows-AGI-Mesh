---- MODULE 25__tla2tools__windows_arm64__security_policy ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-arm64:security-policy:25
\* capability: security-policy
\* runtime: tla2tools
\* platform: windows-arm64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "security-policy"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

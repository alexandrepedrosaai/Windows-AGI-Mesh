---- MODULE 01__tla2tools__windows_arm64__schema_validate ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-arm64:schema-validate:01
\* capability: schema-validate
\* runtime: tla2tools
\* platform: windows-arm64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "schema-validate"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

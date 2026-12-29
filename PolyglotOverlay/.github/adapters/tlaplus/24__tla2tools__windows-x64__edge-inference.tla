---- MODULE 24__tla2tools__windows_x64__edge_inference ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:windows-x64:edge-inference:24
\* capability: edge-inference
\* runtime: tla2tools
\* platform: windows-x64
\* status: declarative
EXTENDS Naturals, TLC
Capability == "edge-inference"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

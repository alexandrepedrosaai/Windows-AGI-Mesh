---- MODULE 14__tla2tools__wasm_wasi__capability_list ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:wasm-wasi:capability-list:14
\* capability: capability-list
\* runtime: tla2tools
\* platform: wasm-wasi
\* status: declarative
EXTENDS Naturals, TLC
Capability == "capability-list"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

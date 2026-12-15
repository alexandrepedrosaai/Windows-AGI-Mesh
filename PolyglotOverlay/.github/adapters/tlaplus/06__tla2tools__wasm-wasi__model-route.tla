---- MODULE 06__tla2tools__wasm_wasi__model_route ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:wasm-wasi:model-route:06
\* capability: model-route
\* runtime: tla2tools
\* platform: wasm-wasi
\* status: declarative
EXTENDS Naturals, TLC
Capability == "model-route"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

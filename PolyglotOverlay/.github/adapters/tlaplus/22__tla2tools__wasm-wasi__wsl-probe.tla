---- MODULE 22__tla2tools__wasm_wasi__wsl_probe ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:wasm-wasi:wsl-probe:22
\* capability: wsl-probe
\* runtime: tla2tools
\* platform: wasm-wasi
\* status: declarative
EXTENDS Naturals, TLC
Capability == "wsl-probe"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

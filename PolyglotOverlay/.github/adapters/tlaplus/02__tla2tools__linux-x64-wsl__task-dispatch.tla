---- MODULE 02__tla2tools__linux_x64_wsl__task_dispatch ----
\* Generated Windows-AGI-Mesh polyglot adapter
\* adapter: tlaplus:tla2tools:linux-x64-wsl:task-dispatch:02
\* capability: task-dispatch
\* runtime: tla2tools
\* platform: linux-x64-wsl
\* status: declarative
EXTENDS Naturals, TLC
Capability == "task-dispatch"
Status == "declarative"
Execute(v) == v + 1
Contract == Execute(1) = 2
====

# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:linux-x64-wsl:task-dispatch:02
# capability: task-dispatch
# runtime: pwsh-7
# platform: linux-x64-wsl
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_02_task_dispatch { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_02_task_dispatch -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='task-dispatch';status='buildable-reference'} | ConvertTo-Json -Compress

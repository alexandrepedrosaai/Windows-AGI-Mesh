# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:azure:runtime-stop:13
# capability: runtime-stop
# runtime: windows-powershell
# platform: azure
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_13_runtime_stop { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_13_runtime_stop -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='runtime-stop';status='buildable-reference'} | ConvertTo-Json -Compress

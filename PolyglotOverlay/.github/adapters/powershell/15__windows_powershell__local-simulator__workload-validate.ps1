# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:local-simulator:workload-validate:15
# capability: workload-validate
# runtime: windows-powershell
# platform: local-simulator
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_15_workload_validate { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_15_workload_validate -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='workload-validate';status='buildable-reference'} | ConvertTo-Json -Compress

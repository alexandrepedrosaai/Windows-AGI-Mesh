# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:local-simulator:azure-target:23
# capability: azure-target
# runtime: windows-powershell
# platform: local-simulator
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_23_azure_target { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_23_azure_target -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='azure-target';status='buildable-reference'} | ConvertTo-Json -Compress

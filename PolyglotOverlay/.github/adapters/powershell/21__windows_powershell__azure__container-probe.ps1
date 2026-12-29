# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:azure:container-probe:21
# capability: container-probe
# runtime: windows-powershell
# platform: azure
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_21_container_probe { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_21_container_probe -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='container-probe';status='buildable-reference'} | ConvertTo-Json -Compress

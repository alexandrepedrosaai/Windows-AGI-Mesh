# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:windows-x64:health-probe:00
# capability: health-probe
# runtime: pwsh-7
# platform: windows-x64
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_00_health_probe { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_00_health_probe -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='health-probe';status='buildable-reference'} | ConvertTo-Json -Compress

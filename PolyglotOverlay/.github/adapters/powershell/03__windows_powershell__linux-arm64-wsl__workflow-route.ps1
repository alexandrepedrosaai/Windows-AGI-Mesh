# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:linux-arm64-wsl:workflow-route:03
# capability: workflow-route
# runtime: windows-powershell
# platform: linux-arm64-wsl
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_03_workflow_route { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_03_workflow_route -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='workflow-route';status='buildable-reference'} | ConvertTo-Json -Compress

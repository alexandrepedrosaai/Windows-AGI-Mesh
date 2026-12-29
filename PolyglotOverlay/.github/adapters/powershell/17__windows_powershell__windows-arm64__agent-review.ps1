# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:windows-arm64:agent-review:17
# capability: agent-review
# runtime: windows-powershell
# platform: windows-arm64
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_17_agent_review { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_17_agent_review -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='agent-review';status='buildable-reference'} | ConvertTo-Json -Compress

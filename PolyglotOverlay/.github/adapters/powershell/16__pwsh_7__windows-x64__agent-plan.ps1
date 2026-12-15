# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:windows-x64:agent-plan:16
# capability: agent-plan
# runtime: pwsh-7
# platform: windows-x64
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_16_agent_plan { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_16_agent_plan -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='agent-plan';status='buildable-reference'} | ConvertTo-Json -Compress

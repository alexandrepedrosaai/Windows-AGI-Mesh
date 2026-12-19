# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:windows-arm64:security-policy:25
# capability: security-policy
# runtime: windows-powershell
# platform: windows-arm64
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_25_security_policy { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_25_security_policy -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='security-policy';status='buildable-reference'} | ConvertTo-Json -Compress

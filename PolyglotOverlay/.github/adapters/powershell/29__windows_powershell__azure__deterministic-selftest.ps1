# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:azure:deterministic-selftest:29
# capability: deterministic-selftest
# runtime: windows-powershell
# platform: azure
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_29_deterministic_selftest { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_29_deterministic_selftest -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='deterministic-selftest';status='buildable-reference'} | ConvertTo-Json -Compress

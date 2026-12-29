# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:linux-arm64-wsl:provenance-record:11
# capability: provenance-record
# runtime: windows-powershell
# platform: linux-arm64-wsl
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_11_provenance_record { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_11_provenance_record -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='provenance-record';status='buildable-reference'} | ConvertTo-Json -Compress

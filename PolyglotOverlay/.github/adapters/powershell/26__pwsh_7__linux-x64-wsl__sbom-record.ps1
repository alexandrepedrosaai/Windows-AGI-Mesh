# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:linux-x64-wsl:sbom-record:26
# capability: sbom-record
# runtime: pwsh-7
# platform: linux-x64-wsl
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_26_sbom_record { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_26_sbom_record -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='sbom-record';status='buildable-reference'} | ConvertTo-Json -Compress

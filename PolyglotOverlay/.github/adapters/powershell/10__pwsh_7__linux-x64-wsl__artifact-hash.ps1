# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:linux-x64-wsl:artifact-hash:10
# capability: artifact-hash
# runtime: pwsh-7
# platform: linux-x64-wsl
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_10_artifact_hash { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_10_artifact_hash -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='artifact-hash';status='buildable-reference'} | ConvertTo-Json -Compress

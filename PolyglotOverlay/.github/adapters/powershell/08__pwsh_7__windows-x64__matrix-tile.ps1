# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:windows-x64:matrix-tile:08
# capability: matrix-tile
# runtime: pwsh-7
# platform: windows-x64
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_08_matrix_tile { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_08_matrix_tile -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='matrix-tile';status='buildable-reference'} | ConvertTo-Json -Compress

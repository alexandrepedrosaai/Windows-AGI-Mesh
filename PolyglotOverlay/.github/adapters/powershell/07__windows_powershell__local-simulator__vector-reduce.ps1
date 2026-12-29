# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:local-simulator:vector-reduce:07
# capability: vector-reduce
# runtime: windows-powershell
# platform: local-simulator
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_07_vector_reduce { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_07_vector_reduce -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='vector-reduce';status='buildable-reference'} | ConvertTo-Json -Compress

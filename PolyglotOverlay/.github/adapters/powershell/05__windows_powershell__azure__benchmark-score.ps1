# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:azure:benchmark-score:05
# capability: benchmark-score
# runtime: windows-powershell
# platform: azure
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_05_benchmark_score { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_05_benchmark_score -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='benchmark-score';status='buildable-reference'} | ConvertTo-Json -Compress

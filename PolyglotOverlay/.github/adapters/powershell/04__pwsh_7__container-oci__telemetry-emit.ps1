# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:container-oci:telemetry-emit:04
# capability: telemetry-emit
# runtime: pwsh-7
# platform: container-oci
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_04_telemetry_emit { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_04_telemetry_emit -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='telemetry-emit';status='buildable-reference'} | ConvertTo-Json -Compress

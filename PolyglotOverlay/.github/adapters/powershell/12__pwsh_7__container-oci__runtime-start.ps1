# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:container-oci:runtime-start:12
# capability: runtime-start
# runtime: pwsh-7
# platform: container-oci
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_12_runtime_start { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_12_runtime_start -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='runtime-start';status='buildable-reference'} | ConvertTo-Json -Compress

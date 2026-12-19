# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:container-oci:gpu-dispatch:20
# capability: gpu-dispatch
# runtime: pwsh-7
# platform: container-oci
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_20_gpu_dispatch { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_20_gpu_dispatch -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='gpu-dispatch';status='buildable-reference'} | ConvertTo-Json -Compress

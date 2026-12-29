# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:container-oci:failure-fallback:28
# capability: failure-fallback
# runtime: pwsh-7
# platform: container-oci
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_28_failure_fallback { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_28_failure_fallback -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='failure-fallback';status='buildable-reference'} | ConvertTo-Json -Compress

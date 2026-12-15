# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:wasm-wasi:capability-list:14
# capability: capability-list
# runtime: pwsh-7
# platform: wasm-wasi
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_14_capability_list { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_14_capability_list -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='capability-list';status='buildable-reference'} | ConvertTo-Json -Compress

# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:wasm-wasi:model-route:06
# capability: model-route
# runtime: pwsh-7
# platform: wasm-wasi
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_06_model_route { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_06_model_route -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='model-route';status='buildable-reference'} | ConvertTo-Json -Compress

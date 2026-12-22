# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:pwsh-7:wasm-wasi:wsl-probe:22
# capability: wsl-probe
# runtime: pwsh-7
# platform: wasm-wasi
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_22_wsl_probe { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_22_wsl_probe -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='wsl-probe';status='buildable-reference'} | ConvertTo-Json -Compress

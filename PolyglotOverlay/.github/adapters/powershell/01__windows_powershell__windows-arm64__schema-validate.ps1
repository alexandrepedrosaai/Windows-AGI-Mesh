# Generated Windows-AGI-Mesh polyglot adapter
# adapter: powershell:windows-powershell:windows-arm64:schema-validate:01
# capability: schema-validate
# runtime: windows-powershell
# platform: windows-arm64
# status: buildable-reference
Set-StrictMode -Version Latest
function Invoke-Adapter_01_schema_validate { param([int]$Value) $Value + 1 }
if ((Invoke-Adapter_01_schema_validate -Value 1) -ne 2) { throw 'contract' }
@{family='powershell';capability='schema-validate';status='buildable-reference'} | ConvertTo-Json -Compress

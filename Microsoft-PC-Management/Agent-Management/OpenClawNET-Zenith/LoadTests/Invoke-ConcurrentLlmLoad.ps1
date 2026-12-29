[CmdletBinding()]
param(
  [ValidateRange(1,1024)][int]$Concurrency = [Environment]::ProcessorCount,
  [ValidateRange(1,1000000)][int]$Requests = 256,
  [ValidateRange(1024,16777216)][int]$Width = 262144,
  [string]$Output = "artifacts/metrics/load.jsonl",
  [ValidateSet("Debug","Release")][string]$Configuration = "Release"
)
$ErrorActionPreference = "Stop"
$root = Resolve-Path (Join-Path $PSScriptRoot "../..")
Push-Location $root
try {
  New-Item -ItemType Directory -Force -Path (Split-Path $Output) | Out-Null
  dotnet run --project benchmarks/OpenClaw.Llm.LoadBenchmarks -c $Configuration -- `
    --concurrency $Concurrency --requests $Requests --width $Width --output $Output
  if ($LASTEXITCODE -ne 0) { throw "Teste de carga falhou: $LASTEXITCODE" }
} finally { Pop-Location }

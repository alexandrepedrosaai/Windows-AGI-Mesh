[CmdletBinding()]
param([string]$Configuration = 'Release')
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
dotnet run --project (Join-Path $root 'benchmarks/OpenClaw.RyzenHalo.Benchmarks/OpenClaw.RyzenHalo.Benchmarks.csproj') -c $Configuration -- --exporters json markdown
if ($LASTEXITCODE -ne 0) { throw "Benchmark falhou: $LASTEXITCODE" }

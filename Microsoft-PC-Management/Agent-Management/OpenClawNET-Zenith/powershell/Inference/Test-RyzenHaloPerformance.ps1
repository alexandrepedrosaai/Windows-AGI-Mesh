[CmdletBinding()]
param(
    [switch]$Strict,
    [double]$MinimumSamplerOps = 1,
    [string]$Configuration = 'Release'
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$env:OPENCLAW_MIN_SAMPLER_OPS = [string]$MinimumSamplerOps
$env:OPENCLAW_RYZEN_HALO_STRICT = if ($Strict) { '1' } else { '0' }
dotnet test (Join-Path $root 'tests/OpenClaw.RyzenHalo.PerformanceTests/OpenClaw.RyzenHalo.PerformanceTests.csproj') -c $Configuration --logger 'console;verbosity=normal'
if ($LASTEXITCODE -ne 0) { throw "Testes de desempenho falharam: $LASTEXITCODE" }

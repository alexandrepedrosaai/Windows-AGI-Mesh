[CmdletBinding()] param([ValidateSet('Release','Debug')][string]$Configuration='Release')
$ErrorActionPreference='Stop'; $root=(Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
Push-Location $root
try { dotnet run --project benchmarks/OpenClaw.TokenGeneration.Benchmarks/OpenClaw.TokenGeneration.Benchmarks.csproj -c $Configuration -- --exporters json markdown }
finally { Pop-Location }

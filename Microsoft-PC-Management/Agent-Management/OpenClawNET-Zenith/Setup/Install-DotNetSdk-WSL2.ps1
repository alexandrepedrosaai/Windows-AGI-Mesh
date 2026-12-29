[CmdletBinding(SupportsShouldProcess)]
param([string]$Distribution = 'Ubuntu', [ValidateSet('8.0','9.0','10.0')][string]$Channel = '10.0')
$ErrorActionPreference = 'Stop'
if (-not (Get-Command wsl.exe -ErrorAction SilentlyContinue)) { throw 'wsl.exe nao encontrado.' }
$script = @'
set -euo pipefail
. /etc/os-release
sudo apt-get update
sudo apt-get install -y ca-certificates curl
sudo apt-get install -y dotnet-sdk-__CHANNEL__
dotnet --info
dotnet --list-sdks
'@.Replace('__CHANNEL__', $Channel)
if ($PSCmdlet.ShouldProcess("WSL $Distribution", "Instalar .NET SDK $Channel")) { $script | wsl.exe -d $Distribution -- bash -s -- }

[CmdletBinding(SupportsShouldProcess)]
param(
  [string]$InstallRoot = "$HOME/openclaw-zenith",
  [string]$ModelRoot = "$HOME/openclaw-models",
  [ValidateSet("cpu","onnx-cpu")][string]$Backend = "onnx-cpu",
  [ValidateRange(1,128)][int]$WorkerCount = [Math]::Max(1,[Environment]::ProcessorCount/2),
  [switch]$EnableSystemd
)
$ErrorActionPreference = "Stop"
if (-not $IsLinux) { throw "Execute dentro do WSL2/Linux do Zenith." }
$root = Resolve-Path (Join-Path $PSScriptRoot "../..")
if ($PSCmdlet.ShouldProcess($InstallRoot,"Publicar OpenClaw Zenith")) {
  New-Item -ItemType Directory -Force -Path $InstallRoot,$ModelRoot,"$InstallRoot/logs","$InstallRoot/metrics" | Out-Null
  dotnet publish "$root/src/OpenClaw.Llm.Onnx/OpenClaw.Llm.Onnx.csproj" -c Release -r linux-x64 --self-contained false -o "$InstallRoot/app"
  if ($LASTEXITCODE -ne 0) { throw "Falha no publish." }
  $config = @{ backend=$Backend; workers=$WorkerCount; modelRoot=$ModelRoot; metrics="$InstallRoot/metrics/inference.jsonl" } | ConvertTo-Json
  [IO.File]::WriteAllText("$InstallRoot/zenith.json",$config,[Text.UTF8Encoding]::new($false))
  if ($EnableSystemd) {
    $unit = "[Unit]`nDescription=OpenClaw Zenith LLM`nAfter=network-online.target`n[Service]`nWorkingDirectory=$InstallRoot`nExecStart=/usr/bin/dotnet $InstallRoot/app/OpenClaw.Llm.Onnx.dll`nRestart=on-failure`nEnvironment=OPENCLAW_CONFIG=$InstallRoot/zenith.json`n[Install]`nWantedBy=multi-user.target`n"
    $temp = Join-Path ([IO.Path]::GetTempPath()) "openclaw-zenith.service"
    [IO.File]::WriteAllText($temp,$unit)
    sudo install -m 0644 $temp /etc/systemd/system/openclaw-zenith.service
    sudo systemctl daemon-reload
    sudo systemctl enable openclaw-zenith.service
  }
}

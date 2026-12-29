[CmdletBinding()]
param(
  [Parameter(Mandatory)][string[]]$InputPath,
  [string]$OutputPath = "artifacts/reports/metrics.html",
  [string]$Title = "OpenClaw LLM - Relatório de métricas"
)
$ErrorActionPreference = "Stop"
$rows = foreach ($path in $InputPath) {
  Get-Content -LiteralPath $path | Where-Object { $_.Trim() } | ForEach-Object {
    try { $_ | ConvertFrom-Json -Depth 20 } catch { Write-Warning "Linha JSONL inválida em $path" }
  }
}
$values = @($rows | Where-Object { $null -ne $_.Value })
$groups = $values | Group-Object Name | Sort-Object Name
$cards = foreach ($group in $groups) {
  $numbers = @($group.Group | ForEach-Object { [double]$_.Value } | Sort-Object)
  if ($numbers.Count -eq 0) { continue }
  $avg = ($numbers | Measure-Object -Average).Average
  $min = $numbers[0]; $max = $numbers[-1]
  $p95 = $numbers[[Math]::Min($numbers.Count-1,[Math]::Max(0,[Math]::Ceiling($numbers.Count*.95)-1))]
  [pscustomobject]@{ Name=$group.Name; Count=$numbers.Count; Average=$avg; Min=$min; Max=$max; P95=$p95; Unit=$group.Group[0].Unit }
}
$encoded = [System.Text.Json.JsonSerializer]::Serialize($cards)
$generated = [DateTimeOffset]::Now.ToString("u")
$html = @"
<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>$Title</title><style>
:root{color-scheme:light dark;--bg:#0b1020;--panel:#151d33;--text:#eef3ff;--muted:#9eb0d0;--accent:#62d0ff;--good:#55e6a5}
*{box-sizing:border-box}body{margin:0;font:15px system-ui;background:var(--bg);color:var(--text)}main{max-width:1200px;margin:auto;padding:28px}
h1{margin:0 0 6px}.meta{color:var(--muted);margin-bottom:24px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.card{background:var(--panel);padding:18px;border:1px solid #263454;border-radius:14px}.name{color:var(--accent);font-weight:700;overflow-wrap:anywhere}
.big{font-size:28px;font-weight:800;margin:10px 0}.bar{height:8px;background:#24304c;border-radius:9px;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--accent),var(--good))}
dl{display:grid;grid-template-columns:1fr 1fr;gap:6px}dt{color:var(--muted)}dd{text-align:right;margin:0}table{width:100%;border-collapse:collapse;margin-top:24px}th,td{padding:10px;border-bottom:1px solid #273554;text-align:right}th:first-child,td:first-child{text-align:left}
</style></head><body><main><h1>$Title</h1><div class="meta">Gerado em $generated • $($values.Count) amostras</div><section id="cards" class="grid"></section><table><thead><tr><th>Métrica</th><th>Amostras</th><th>Média</th><th>P95</th><th>Mín.</th><th>Máx.</th></tr></thead><tbody id="rows"></tbody></table></main>
<script>const data=$encoded;const fmt=n=>Number(n).toLocaleString('pt-BR',{maximumFractionDigits:3});const top=Math.max(1,...data.map(x=>x.P95));document.querySelector('#cards').innerHTML=data.map(x=>`<article class="card"><div class="name">${x.Name}</div><div class="big">${fmt(x.Average)} ${x.Unit||''}</div><div class="bar"><i style="width:${Math.min(100,x.P95/top*100)}%"></i></div><dl><dt>P95</dt><dd>${fmt(x.P95)}</dd><dt>Amostras</dt><dd>${x.Count}</dd></dl></article>`).join('');document.querySelector('#rows').innerHTML=data.map(x=>`<tr><td>${x.Name}</td><td>${x.Count}</td><td>${fmt(x.Average)} ${x.Unit||''}</td><td>${fmt(x.P95)}</td><td>${fmt(x.Min)}</td><td>${fmt(x.Max)}</td></tr>`).join('');</script></body></html>
"@
$directory = Split-Path -Parent $OutputPath
if ($directory) { New-Item -ItemType Directory -Force -Path $directory | Out-Null }
[IO.File]::WriteAllText((Join-Path (Get-Location) $OutputPath), $html, [Text.UTF8Encoding]::new($false))
Write-Host "Relatório criado: $OutputPath"

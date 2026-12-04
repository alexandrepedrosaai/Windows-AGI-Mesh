# Implantação do OpenClaw LLM no Zenith

## Escopo

Este guia trata o **Zenith** como a estação local do projeto executando WSL2/Ubuntu em hardware AMD Ryzen AI Max+ 395. A implantação padrão usa CPU/ONNX CPU; outros execution providers devem ser ativados somente quando instalados e testados no host.

## Topologia

```text
Windows 11
└── WSL2 / Ubuntu x86-64
    ├── .NET SDK 10
    ├── OpenClaw.Llm.Onnx
    ├── OpenClaw.Llm.Extended
    ├── /home/<user>/openclaw-models
    ├── /home/<user>/openclaw-zenith/metrics
    └── systemd (opcional)
```

## 1. Preparar o WSL2

No PowerShell do Windows:

```powershell
wsl --update
wsl --install -d Ubuntu
wsl --shutdown
```

Entre no Ubuntu e confirme recursos:

```bash
lscpu
free -h
cat /proc/cpuinfo | grep -m1 -E 'avx2|avx512'
```

## 2. Instalar o SDK

No PowerShell 7, a partir da raiz do repositório:

```powershell
./powershell/Setup/Install-DotNetSdk-WSL2.ps1 -Distribution Ubuntu -Channel 10.0
```

Confirme no WSL:

```bash
dotnet --info
dotnet restore
dotnet build -c Release
dotnet test -c Release
```

## 3. Posicionar o modelo

Copie o diretório ONNX/GenAI para um caminho Linux, não para `/mnt/c`, para evitar latência adicional do sistema de arquivos montado:

```bash
mkdir -p ~/openclaw-models/meu-modelo
cp -a /origem/do/modelo/. ~/openclaw-models/meu-modelo/
```

Nunca inclua tokens, chaves ou segredos no diretório do modelo.

## 4. Publicar

```powershell
./powershell/Deployment/Deploy-Zenith.ps1 `
  -InstallRoot "$HOME/openclaw-zenith" `
  -ModelRoot "$HOME/openclaw-models" `
  -Backend onnx-cpu `
  -WorkerCount 16
```

Use `-EnableSystemd` apenas depois de validar a execução manual.

## 5. Afinidade e paralelismo

Comece com um worker por núcleo físico e ajuste com medições. Para evitar oversubscription, não combine simultaneamente uma contagem alta de workers com `IntraOpNumThreads` alto. Registre, para cada teste, número de workers, threads intra/inter-op, tamanho do prompt, contexto e quantização.

## 6. Teste de carga

```powershell
./powershell/LoadTests/Invoke-ConcurrentLlmLoad.ps1 `
  -Concurrency 16 `
  -Requests 256 `
  -Width 262144 `
  -Output artifacts/metrics/zenith-load.jsonl
```

O teste faz refatoração de pesos, quantização pós-refatoração, dequantização e escrita concorrente de métricas. Ele não substitui um teste com um modelo real.

## 7. Relatório HTML

```powershell
./powershell/Metrics/New-MetricsHtmlReport.ps1 `
  -InputPath artifacts/metrics/zenith-load.jsonl `
  -OutputPath artifacts/reports/zenith.html
```

Abra `artifacts/reports/zenith.html` no Edge.

## 8. Operação

```bash
systemctl status openclaw-zenith
journalctl -u openclaw-zenith -f
systemctl restart openclaw-zenith
```

Para execução sem systemd, use os exemplos e scripts de inferência existentes no repositório.

## 9. Validação antes de produção

- checksum dos pesos registrado pelo `WeightRegistry`;
- ausência de `NaN`/`Infinity` nos pesos;
- teste de round trip da quantização;
- P50, P95, P99 e throughput do teste concorrente;
- limite de memória residente sob carga;
- cancelamento e encerramento limpo;
- diretórios do modelo somente leitura para o processo;
- métricas JSONL rotacionadas fora do diretório de pesos.

## 10. Rollback

Publique cada versão em diretório versionado e troque um link simbólico `current` somente após o health check. Para voltar, aponte `current` para a versão anterior e reinicie o serviço. Os pesos permanecem fora do diretório da aplicação.

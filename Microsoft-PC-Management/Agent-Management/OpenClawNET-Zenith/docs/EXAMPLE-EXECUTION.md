# Guia de execução do exemplo OpenClaw LLM

## 1. Pré-requisitos

- WSL2/Linux x64 para o runtime principal.
- .NET SDK compatível com o `TargetFramework` da solução.
- Um diretório de modelo compatível com ONNX Runtime GenAI. O exemplo não baixa nem fabrica pesos.

## 2. Instalar o SDK no WSL2

No PowerShell do Windows:

```powershell
./powershell/Setup/Install-DotNetSdk-WSL2.ps1 -Distribution Ubuntu -Channel 10.0
```

Depois, dentro do WSL:

```bash
dotnet --info
dotnet restore
dotnet build -c Release
```

## 3. Testes

Testes sem modelo externo:

```bash
dotnet test tests/OpenClaw.Llm.Tests/OpenClaw.Llm.Tests.csproj -c Release
```

Para habilitar os testes de integração de KV-cache com pesos reais:

```bash
export OPENCLAW_ONNX_GENAI_MODEL=/models/meu-modelo
dotnet test tests/OpenClaw.Llm.Tests/OpenClaw.Llm.Tests.csproj -c Release
```

Sem a variável, os testes que exigem pesos externos retornam sem tentar inventar um modelo.

## 4. Executar geração token a token

```bash
dotnet run --project samples/OpenClaw.Llm.CompleteExample/OpenClaw.Llm.CompleteExample.csproj -c Release -- \
  /models/meu-modelo \
  "Explique KV-cache em uma frase."
```

A saída textual aparece conforme os tokens são decodificados. Ao término, o exemplo registra métricas em `artifacts/metrics/inference.jsonl`.

## 5. Métricas JSONL

Cada linha é um objeto JSON independente com `timestamp`, `name`, `value` e `tags`:

```json
{"timestamp":"2026-11-14T08:00:00+00:00","name":"llm.decode.tokens_per_second","value":42.75,"tags":{"backend":"onnx-genai"}}
{"timestamp":"2026-11-14T08:00:00+00:00","name":"llm.time_to_first_token_ms","value":113.4,"tags":{"backend":"onnx-genai"}}
{"timestamp":"2026-11-14T08:00:00+00:00","name":"llm.generated_tokens","value":128,"tags":{"backend":"onnx-genai"}}
```

Os valores acima servem apenas para mostrar o esquema. Eles não são resultados de benchmark.

## 6. Benchmark token a token

```powershell
./powershell/Inference/Invoke-TokenGenerationBenchmarks.ps1
```

Guarde resultados medidos do hardware em `artifacts/benchmarks/`; não confunda exemplos de JSON com medições reais.

## 7. Cancelamento

Durante a execução interativa, `Ctrl+C` aciona o `CancellationToken` usado pelo pipeline de geração.

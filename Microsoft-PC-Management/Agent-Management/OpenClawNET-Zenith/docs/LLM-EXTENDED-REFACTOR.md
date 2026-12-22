# LLM Extended refactor

## Componentes

- `OpenClaw.Llm.Extended`: configuracao Transformer, metricas, estatisticas de pesos e quantizacao dupla INT4.
- `OpenClaw.Llm.Onnx`: backend tradicional e backend GenAI com KV-cache mantido pelo `Generator` durante o decode.
- `OpenClaw.TokenGeneration.Benchmarks`: custo do sampler e de 128 passos de decode.
- `OpenClaw.Llm.CompleteExample`: streaming completo e registro JSONL.

## Modelo ONNX

O diretorio deve ser compativel com ONNX Runtime GenAI e conter sua configuracao e artefatos do modelo. O exemplo nao baixa nem fabrica pesos.

## Executar

```bash
dotnet restore
dotnet test -c Release
dotnet run --project samples/OpenClaw.Llm.CompleteExample -c Release -- /models/modelo "Ola"
```

## Benchmark

```powershell
./powershell/Inference/Invoke-TokenGenerationBenchmarks.ps1
```

## Metricas

O exemplo grava `artifacts/metrics/inference.jsonl` com throughput de decode, latencia ate o primeiro token e numero de tokens gerados.

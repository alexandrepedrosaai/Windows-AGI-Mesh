# Inferencia token a token, ONNX e Ryzen Halo

## Contrato do modelo ONNX

O backend espera as entradas `input_ids` e `attention_mask`, ambas `int64` com forma `[1, sequence]`, e a saida `logits` em FP32 com forma `[1, sequence, vocabulary]`. Os nomes podem ser alterados em `ZenithOnnxOptions`.

A implementacao de referencia recalcula o contexto completo a cada token. Isso funciona com modelos decoder-only exportados sem cache, mas nao substitui um contrato KV-cache. Um modelo com `past_key_values` exige um adaptador especifico para seus nomes e formas.

## Testes

```powershell
./powershell/Inference/Test-RyzenHaloPerformance.ps1 -Strict
./powershell/Inference/Invoke-RyzenHaloBenchmarks.ps1
```

`OPENCLAW_RYZEN_HALO_STRICT=1` ativa verificacoes de AVX2, AVX-512F e processadores logicos. O piso de throughput e configuravel por `OPENCLAW_MIN_SAMPLER_OPS`; o repositorio nao fixa um numero universal porque energia, refrigeracao, WSL e modelo alteram o resultado.

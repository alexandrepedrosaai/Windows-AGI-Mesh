# Relatório de benchmarks de quantização paralela

## Status
O projeto de benchmark foi integrado, mas este pacote não contém medições fabricadas. Execute `powershell/Run-QuantizationBenchmarks.ps1` no hardware-alvo.

## Matriz
- tamanhos: 65.536, 1.048.576 e 16.777.216 valores FP32;
- paralelismo: 1, 2, 4 e 8;
- operações: quantização INT8 e round trip INT8/FP32;
- diagnóstico: tempo, throughput derivado e alocações pelo BenchmarkDotNet.

## Registro do ambiente
Anote CPU, RAM, SO, versão do .NET, governor/plano de energia e temperatura. Compare mediana, desvio e alocação, não apenas a menor amostra.

## Resultado
Os arquivos produzidos ficam em `artifacts/benchmarks`. Não há números nesta versão porque o benchmark deve ser executado no Ryzen Halo/Zenith real.

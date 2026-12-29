# Semântica metamórfica

## 1. Modelo

Um workload é uma tupla:

```text
W = <I, V, G, P, C, E, F>
```

- `I`: invariantes semânticos e operacionais;
- `V`: conjunto de variantes executáveis;
- `G`: guards sobre capabilities e estado;
- `P`: obrigações de prova;
- `C`: modelo de custo vetorial;
- `E`: efeitos permitidos;
- `F`: fallback e rollback.

Uma transformação metamórfica é:

```text
T : (HIR, Snapshot) -> Candidate<MIR>
```

Ela é aplicável somente se:

```text
wellTyped(HIR)
∧ valid(snapshot)
∧ guard(T, snapshot)
∧ effects(T) ⊆ allowedEffects(W)
∧ discharge(proofs(T), policy)
∧ preserves(T, invariants(W))
```

O resultado não é apenas um grafo: é um candidato acompanhado por evidência, custo, riscos e origem.

## 2. Preservação

Há diferentes noções de equivalência; tratá-las como uma única igualdade seria incorreto.

- **Equivalência exata**: mesmos outputs bit a bit para inputs e estado equivalentes.
- **Equivalência observacional**: mesmas observações públicas, admitindo diferenças internas.
- **Equivalência limitada por tolerância**: erro numérico dentro de `ε`.
- **Refinamento probabilístico**: distribuição dentro de uma distância declarada.
- **Preservação de contrato**: qualidade, schema, privacidade e limites continuam válidos.

Quantização, divisão de modelo e uso de QPU raramente preservam equivalência exata. A DSL deve exigir a classe de equivalência:

```text
preserves output within cosine_distance <= 0.02
preserves privacy exactly
preserves schema exactly
```

## 3. Guards e tempo

Capabilities são fatos temporais. Um guard avaliado em `t0` pode deixar de valer em `t1`. Cada decisão usa um `CapabilitySnapshot` com:

- digest;
- timestamp monotônico;
- TTL;
- fontes e confiança;
- versão do driver/runtime;
- recursos reservados, não apenas livres.

A execução deve revalidar guards críticos antes do commit. Isso evita o erro TOCTOU entre planejamento e alocação.

## 4. Custos

O custo é vetorial, não um escalar universal:

```text
C = <latency_p50, latency_p95, memory_peak, energy,
     boundary_crossings, startup, monetary, privacy_risk,
     thermal_headroom, accuracy_loss>
```

A política seleciona por restrições duras e ordenação parcial. Pesos lineares somente são válidos quando declarados pelo operador. O scheduler não deve inventar uma única pontuação opaca.

## 5. Efeitos

Exemplo de efeito inferido:

```text
{ read:model, read:user_input, device:gpu, ipc:wsl, telemetry:local }
```

`privacy = local_only` não significa “sem IPC”; significa que nenhum efeito cruza a fronteira física/política definida como local. WSL pode ser local, mas ainda cria uma fronteira de processo e confiança que precisa constar no contrato.

## 6. Obrigações de prova

Classes sugeridas:

- `Static`: resolvida por tipos, unidades ou SMT;
- `Artifact`: exige digest, assinatura ou schema;
- `Differential`: compara variantes em corpus de conformidade;
- `RuntimeMonitor`: observada durante execução;
- `HumanApproval`: mudança de risco ou política;
- `Unsupported`: transformação rejeitada.

Uma obrigação não resolvida não vira automaticamente “warning”. A política determina se bloqueia, exige aprovação ou permite monitoramento.

## 7. Transações metamórficas

Transformações com efeitos externos seguem:

```text
Prepare -> Reserve -> Revalidate -> Commit -> Monitor
                         |             |
                         +-> Abort     +-> Compensate/Rollback
```

Migração de embeddings, mudança de worker e transferência de memória devem ser idempotentes ou possuir compensação explícita.

## 8. Determinismo e reprodução

A decisão é reproduzível quando são fixados:

- HIR digest;
- catálogo de variantes;
- snapshot de capabilities;
- versões do custo e das políticas;
- seed para componentes probabilísticos;
- ordenação total de desempate.

Telemetria posterior pode recalibrar modelos futuros, mas não reescreve a justificativa histórica.

## 9. Exemplo de regra

```mzm
metamorph LocalToWsl
from LocalGraph
into WslGraph
when windows.gpu.backend == unavailable
preserves {
  privacy exactly local_only;
  artifact model.digest exactly;
  output.schema exactly;
}
requires {
  proof worker.digest signed;
  proof ipc.schema compatible;
  monitor latency_p95 <= 1800ms;
}
cost {
  boundary_crossings += 2;
  startup_latency += estimate("wsl.start");
}
rollback {
  stop worker;
  restore LocalGraph;
}
```

## 10. Propriedades mínimas

- **Safety**: nenhuma transformação viola invariantes declarados.
- **Progress**: se uma variante válida existe e recursos podem ser reservados, o planner produz plano ou diagnóstico.
- **No silent weakening**: reduzir qualidade, privacidade ou integridade exige regra explícita.
- **Bounded adaptation**: hysteresis e cooldown impedem thrashing térmico ou de placement.
- **Auditability**: cada seleção carrega fatos, regras, custos e provas usados.

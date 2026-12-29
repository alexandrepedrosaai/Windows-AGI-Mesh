# Comparação dos desenhos de IR

## Objetivo de cada representação

| Representação | Preserva | Elimina/decide | Consumidor principal |
|---|---|---|---|
| CST | tokens, trivia, comentários, erros | nada | formatter/LSP |
| AST por linguagem | construções da linguagem | detalhes lexicais | binder e diagnósticos |
| Canonical HIR | intenção, contratos, topologia, efeitos | açúcar sintático e origem específica | análise global |
| Metamorphic MIR | variantes, guards, custos, provas, regiões | alternativas sintáticas | planner/scheduler |
| Execution LIR | operações, buffers, transfers, ABI, targets | placement e seleção | backend/runtime |
| QIR | programa quântico em LLVM IR e perfil | modelo de origem | toolchain quântico |
| OpenQASM 3 | circuito, clássico, timing e calibração | orquestração de workload | dispositivo/toolchain quântico |
| Q# | abstrações e operações quânticas de alto nível | integração geral do Mesh | compilador Q# |

## HIR recomendada

A HIR deve ser declarativa e estável:

```text
Module
 ├─ Workload
 │   ├─ Intent
 │   ├─ Contract
 │   ├─ Models
 │   ├─ DataFlows
 │   ├─ Agents
 │   ├─ QuantumRegions
 │   └─ VariantSets
 └─ Type/Effect/Resource tables
```

Evitar na HIR: PID, DLL, URI transitória de provider, caminho absoluto, comando shell e métrica instantânea.

## MIR recomendada

A MIR modela espaço de escolhas, não apenas um grafo escolhido:

```text
VariantSet
 ├─ Variant CPU
 ├─ Variant RDNA
 ├─ Variant XDNA
 ├─ Variant WSL/ROCm
 └─ Variant QuantumProvider

Variant
 ├─ Guard expression
 ├─ Region graph
 ├─ Cost expression
 ├─ Proof obligations
 ├─ Effect summary
 ├─ Fallback edges
 └─ Hysteresis policy
```

Duas formas podem coexistir:

1. **MIR de exploração**: mantém alternativas para planejamento.
2. **MIR selecionada**: fixa uma variante e reserva recursos.

Sem essa distinção, otimização e execução ficam misturadas.

## LIR recomendada

A LIR deve ser SSA-like para valores e explícita para efeitos:

```text
%model = artifact.open digest(...) : artifact<gguf>
%buf = memory.reserve shared 64GiB align 64
%g0 = rocm.load %model
%g1 = rocm.execute %g0, %tokens
%r  = transfer.from_wsl %g1 schema<TokenBatch>
telemetry.emit "latency" %r
```

Cada operação declara:

- tipos de entrada/saída;
- effects;
- target profile;
- precondições;
- cancelamento/idempotência;
- proveniência.

## Por que não usar uma única IR

Uma IR única torna-se simultaneamente abstrata demais para execução e concreta demais para transformação. Problemas típicos:

- paths e comandos contaminam análise semântica;
- políticas desaparecem cedo demais;
- alternativas são destruídas antes de descobrir capabilities;
- detalhes quânticos invadem o scheduler geral;
- serialização da AST é chamada de IR sem canonicalização.

## Relação com MLIR

Antes de construir uma infraestrutura própria de 500 mil linhas, deve-se avaliar MLIR como substrato para dialetos Zenith, Mesh, Metamorphic e Quantum. Benefícios: SSA, regions, dialect conversion, pattern rewriting e verificadores. Custos: dependência LLVM/C++, curva de aprendizado e interoperabilidade .NET. Uma decisão formal deve comparar:

- IR própria em C#;
- MLIR nativa com bindings;
- modelo híbrido: HIR C# + MIR/LIR MLIR.

## Limites entre QMesh, Q# e OpenQASM

- QMesh descreve região híbrida e contrato de integração.
- Q# expressa algoritmos quânticos e abstrações reutilizáveis.
- OpenQASM descreve circuitos, controle clássico, timing e calibração.
- QIR não é texto “parecido com LLVM”; é LLVM IR válido conforme um perfil QIR.

A tradução não é necessariamente bidirecional. OpenQASM com `defcal` ou OpenPulse pode não elevar semanticamente para Q# sem perda. Essa perda deve ser registrada como capability/diagnóstico, não ocultada.

## Versionamento

Cada IR serializada contém:

```json
{
  "schema": "https://.../zenith/hir/0.1/schema.json",
  "irVersion": "0.1",
  "producer": { "name": "zenithc", "version": "0.1.0" },
  "sourceDigest": "sha256:...",
  "features": ["effects.v1", "resources.v1"]
}
```

Mudanças incompatíveis exigem nova versão maior; passes de upgrade e downgrade devem explicitar perdas.

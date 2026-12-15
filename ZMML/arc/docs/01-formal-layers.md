# Camadas formais do Mesh

O Mesh deve ser descrito como uma pilha de contratos, e não como um diretório único. Cada limite abaixo precisa de versão, invariantes e testes de compatibilidade.

| Camada | Responsabilidade formal | Artefatos | Condição de maturidade |
|---|---|---|---|
| L0 Identidade e vocabulário | IDs, nomes, versões, digests, tipos de artefato | JSON Schema, manifests | nomes canônicos e evolução versionada |
| L1 Sintaxe de origem | `.zen`, `.qmesh`, `.mzm`, `.qasm`, `.qs` | gramáticas, CST, AST | parser com diagnóstico e recuperação |
| L2 Símbolos e módulos | imports, namespaces, visibilidade, resolução | symbol graph | resolução determinística e ciclos diagnosticados |
| L3 Tipos e unidades | tipos clássicos/quânticos, capacidades, grandezas | type/effect system | unidades e subtipagem especificados |
| L4 Efeitos e políticas | IO, rede, dispositivo, privacidade, segredo | effect rows, policy lattice | efeito inferido não excede contrato |
| L5 Recursos | memória, tempo, energia, qubits, bandwidth | resource expressions | limites verificáveis ou explicitamente dinâmicos |
| L6 HIR canônica | intenção, agentes, dados, topologia, contratos | HIR versionada | sem detalhes prematuros de backend |
| L7 MIR metamórfica | variantes, guards, custos, provas, rollback | MIR versionada | seleção reproduzível sob snapshot |
| L8 LIR executável | comandos concretos e transferências | LIR versionada | operações tipadas por target e ABI |
| L9 IRs de domínio | QIR, OpenQASM, ONNX, HLSL, PowerShell | módulos externos | validadores oficiais ou compatíveis |
| L10 Descoberta de capabilities | CPU/GPU/NPU/QPU/WSL/OS | capability snapshot | origem, validade e timestamp registrados |
| L11 Planejamento | placement, particionamento e memória | execution plan | decisão explicável e orçamento respeitado |
| L12 Runtime e isolamento | processos, filas, workers e segredos | host/worker protocol | cancelamento, idempotência e recovery |
| L13 Observabilidade e proveniência | traces, métricas, decisão e digest | OTEL/ETW/manifest | correlação ponta a ponta |
| L14 Interface e operação | WinUI 3, CLI, PowerShell | views/cmdlets | UI não altera semântica silenciosamente |
| L15 Supply chain | build, assinatura, SBOM, attestations | CI/release | build reproduzível e origem verificável |
| L16 Conformidade | testes positivos, negativos e diferenciais | suites e vectors | perfil de conformidade declarado |

## Dependências permitidas

- L0–L5 não dependem do runtime.
- HIR não contém handles de processo, nomes de DLL ou comandos shell.
- MIR pode referenciar classes de target, mas não deve incorporar detalhes de ABI.
- LIR pode incorporar ABI e comando, porém não redefine intenção ou política.
- Backends não podem enfraquecer invariantes; devem emitir diagnóstico quando incapazes.
- UI e automação consomem contratos públicos; não acessam estruturas internas do compilador.

## Perfis de conformidade

1. **Core**: sintaxe, módulos, tipos, HIR e serialização.
2. **Metamorphic**: MIR, guards, provas, custos e seleção determinística.
3. **Local-Halo**: CPU/RDNA/XDNA, memória compartilhada, térmica e Windows 11.
4. **WSL-Hybrid**: IPC, processo Linux, digest, cancelamento e privacidade local.
5. **Quantum-Circuit**: QMesh, Q#, OpenQASM e simulator.
6. **QIR**: módulo LLVM válido e perfil QIR declarado.
7. **Operational**: WinUI, PowerShell, telemetria, pacote e attestation.

Nenhum artefato deve alegar conformidade global apenas por existir na árvore. A conformidade é por perfil e versão.

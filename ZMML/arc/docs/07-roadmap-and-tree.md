# Roadmap, árvore e meta de 500 mil linhas

## Estratégia de integração

Criar inicialmente um diretório de incubação `Zenith-Metamorphic-Workloads/` no monorepo. Não mover projetos existentes até que contratos e testes golden estejam estáveis.

## Árvore-alvo resumida

```text
Zenith-Metamorphic-Workloads/
├── specifications/
│   ├── language/{zenith,qmesh,mzm,formal-semantics}/
│   ├── schemas/{hir,mir,lir,capabilities,manifests}/
│   └── conformance/{profiles,vectors,diagnostics}/
├── compiler/
│   ├── Zenith.{Syntax,Parser,Ast,Symbols,Types,Effects,Semantics,Diagnostics}/
│   ├── Zenith.{Hir,Mir,Lir}/
│   ├── Zenith.Passes/{Canonicalization,Placement,Fusion,Quantization,MemoryPlanning,QuantumExtraction,MetamorphicSelection}/
│   └── Zenith.Compiler.Cli/
├── languages/
│   ├── qmesh/{grammar,stdlib,compiler,lsp,formatter}/
│   ├── mzm/{grammar,rules,verifier,optimizer}/
│   ├── qsharp/{runtime,libraries,resource-estimation,interop}/
│   └── openqasm/{parser,ast,importer,exporter,qmesh-lowering,conformance}/
├── runtime/
│   ├── Zenith.Runtime.{Abstractions,Host,Scheduler,Memory,Fabric,Security,Diagnostics,Checkpointing,Provenance,Agent}/
│   └── protocols/{windows-wsl,device,quantum}/
├── accelerators/
│   ├── amd-halo/{capabilities,cpu,rdna,xdna,rocm,memory,thermal,benchmarks}/
│   ├── {directml,onnxruntime,cpu,quantum}/
│   └── profiles/
├── native/{zenith-core,memory-planner,tensor-kernels,graph-executor,device-discovery,ipc,hlsl,asm}/
├── windows/{services,powershell,winui3,packaging,app-services}/
├── wsl/{bootstrap,workers,rocm,inference,containers,ipc,systemd}/
├── workloads/{local-reasoning,coding-agent,multimodal,rag,image-generation,transfer-learning,quantum-assisted,autonomous-agents,benchmarks}/
├── sdk/{dotnet,native,powershell,qsharp,openqasm,workload-authoring}/
├── tests/{unit,parser,semantics,metamorphic,differential,conformance,integration,hardware,quantum,windows,wsl}/
├── tools/{zenithc,qmeshc,mzmc,zenith-lsp,visualizer,package-manager,benchmark-runner}/
└── .github/{actions,workflows}/
```

A árvore completa, em formato processável, está em `manifests/target-tree.txt`.

## Fases e gates

### F0 — inventário

- classificar arquivos atuais;
- detectar extensão/conteúdo incompatíveis;
- golden tests do qmeshc atual.

**Gate:** inventário reproduzível e nenhum arquivo de scaffold alegado como implementação.

### F1 — linguagem e HIR

- gramáticas v0.1;
- lexer/CST/AST;
- módulos, spans e diagnostics;
- HIR + schemas.

**Gate:** corpus positivo/negativo e round-trip formatter.

### F2 — tipos, efeitos e recursos

- tipos/unidades;
- efeitos e política;
- memória e linearidade quântica;
- capability expressions.

**Gate:** soundness documentada para o core e property tests.

### F3 — MIR metamórfica

- variants/guards/proofs/cost;
- seleção determinística;
- hysteresis, fallback e rollback.

**Gate:** differential tests e decision trace reproduzível.

### F4 — Local Halo

- discovery por SKU/driver;
- CPU, DirectML/ONNX EP, RDNA/ROCm quando suportado, XDNA quando suportado;
- planner de memória e térmica.

**Gate:** hardware-in-the-loop por perfil; claims vinculados à máquina testada.

### F5 — WSL

- protocolo autenticado;
- worker lifecycle;
- cancellation, digest e attestation;
- containers opcionais.

**Gate:** testes de falha, recuperação e privacidade.

### F6 — quantum

- QMesh vNext;
- OpenQASM import/export por feature matrix;
- Q# adapter;
- QIR válido e perfil declarado.

**Gate:** validação por tooling, simulador e resource estimation.

### F7 — operação

- PowerShell, WinUI 3, ETW/OpenTelemetry;
- packaging, SBOM e attestations.

**Gate:** instalação limpa, upgrade/rollback e controle auditável.

## Regra para 500 mil linhas

A meta só avança quando cada incremento possui owner, issue/RFC, teste, documentação, telemetria quando aplicável e ausência de duplicação mecânica. Código gerado, vendorizado, dados, outputs, lockfiles e scaffolds repetitivos não contam.

A distribuição está em `manifests/loc-budget.csv`. O total planejado é exatamente 500.000 linhas autorais, mas não é um requisito de release.

# Análise aprofundada de QMesh/MZM

## O núcleo implementado

No commit analisado, `tools/MZM.Hilbert.DSL` oferece um protótipo executável e inteligível:

- AST explícita com quatro records;
- parser regex para `import`, `mesh`, `quantum`, `qubit` e gates;
- validação de gates H/X/Y/Z/T/S/CNOT;
- backends Q#, texto QIR-like, JSON, YAML e DOT;
- CLI .NET global tool.

Isso é uma base melhor que documentação isolada, mas ainda é um compilador de circuitos mínimo.

## Problemas formais

### Parser

A regex `quantum ... { body }` usa correspondência não gulosa e não representa chaves aninhadas. Não há tokens com spans, CST, comentários preservados, recuperação, precedência, módulos ou diagnósticos múltiplos.

### AST

Não há nodes para agentes, flows, memories, links, políticas, medição, clássico, funções, parâmetros, expressões, tipos ou source locations. O escopo documentado excede o modelo implementado.

### Semântica

A validação é local ao bloco. Faltam:

- escopos e imports resolvidos;
- linearidade/no-cloning e lifecycle de qubits;
- medição e tipos clássicos;
- efeitos e regiões;
- capabilities e recursos;
- equivalência/validação de lowering;
- diagnósticos estruturados.

### Otimização

`Optimize(program) => program` confirma ausência de passes. Portanto, “metamórfico” ainda não está materializado nesse núcleo.

### Mesh IR

A emissão JSON da AST não basta como IR canônica. Não há IDs estáveis, schema/version, tabelas de tipos, CFG/dataflow, source map, effects ou contrato de canonicalização.

### QIR

Emitir chamadas `__quantum__qis__...` em texto não estabelece um módulo LLVM/QIR validado. Um backend QIR precisa produzir LLVM IR/bitcode válido, declarar perfis e ser validado por tooling compatível.

### Exemplos

Os arquivos chamados Grover e teleportation amostrados são circuitos mínimos equivalentes. Isso reduz o valor da suíte como evidência funcional.

## O `mzm-windows-sdk`

A árvore cobre compiler, runtime, scheduler, memory, fabric, security, diagnostics, cloud, specs, templates e tests, mas a amostra evidencia scaffold em massa:

- muitos `.cs` de dez linhas com constantes de seção;
- alguns `.cs` contendo Markdown;
- `.ebnf` contendo exemplo QMesh;
- arquivos de backend sem implementação correspondente ao nome.

A estrutura comunica intenção arquitetural, mas não deve ser usada como prova de capacidade. É importante criar um inventário automatizado:

```text
Implemented | Prototype | Scaffold | Documentation | Generated | Invalid-extension
```

## Evolução recomendada

1. Congelar QMesh v0.2 como perfil `quantum-minimal`.
2. Criar testes golden para o comportamento atual.
3. Implementar lexer/CST/parser real em namespace vNext.
4. Adicionar spans e diagnósticos sem quebrar CLI.
5. Separar AST por linguagem de HIR canônica.
6. Importar OpenQASM 3 por feature profiles.
7. Implementar MIR metamórfica somente após types/effects/resources.
8. Produzir QIR através de LLVM/MLIR ou biblioteca capaz de validar módulos.
9. Reclassificar scaffolds e impedir extensão incompatível no CI.
10. Substituir exemplos nominais por algoritmos reais e testes de resultado.

## Compatibilidade

O comando atual pode continuar:

```text
qmeshc build input.qmesh --profile quantum-minimal
```

O novo frontend deve exigir versão explícita para recursos vNext:

```qmesh
qmesh 0.3;
mesh AGIQuantum { ... }
```

A migração gera diagnósticos e source maps, em vez de reinterpretar silenciosamente programas antigos.

# Formal Scope Index (FSI)

## Fórmula

```text
FSI = 0.16S + 0.14T + 0.14I + 0.12B + 0.12R
    + 0.10V + 0.08P + 0.08O + 0.06E
```

Eixos de 0 a 100:

- `S`: semântica especificada;
- `T`: tipos, efeitos, ownership e recursos;
- `I`: IRs, canonicalização e lowering;
- `B`: backends independentes e validados;
- `R`: runtime, isolamento, recovery e scheduling;
- `V`: conformidade, propriedades e testes diferenciais;
- `P`: portabilidade real testada;
- `O`: empacotamento, implantação, observabilidade e supply chain;
- `E`: tooling, documentação, extensão e adoção.

## Rubrica reproduzível

Cada eixo é composto por cinco critérios de 0–4. A nota do eixo é `25 × média dos critérios`.

| Eixo | Cinco critérios |
|---|---|
| S | gramática normativa; semântica dinâmica; erros; concorrência/tempo; versionamento |
| T | tipos; efeitos; recursos/unidades; ownership/linearidade; capabilities |
| I | AST≠IR; HIR; MIR; LIR; passes/verificadores |
| B | número útil; validação; equivalência; feature matrix; falha explícita |
| R | scheduler; memória; isolamento; cancellation/recovery; provenance |
| V | parser vectors; semantics; differential; properties; HIL |
| P | OS; arquitetura; vendors; formatos; matriz CI |
| O | pacote; deployment; telemetry; SBOM/attestation; reproducibilidade |
| E | LSP; formatter; docs; SDK; governance/extensão |

Níveis por critério:

- 0 inexistente;
- 1 intenção/scaffold;
- 2 protótipo demonstrável;
- 3 implementado e testado;
- 4 normativo, interoperável e coberto por conformidade externa ou independente.

## Uso correto

O FSI não compara “qual projeto é melhor”. Compara cobertura formal em um escopo declarado. Deve sempre publicar:

- versão/commit;
- perfil avaliado;
- evidências por critério;
- avaliadores;
- incerteza;
- eixos não aplicáveis.

## Normalização por escopo

Publicar duas medidas:

1. `FSI-Coverage`: maturidade dentro do escopo pretendido.
2. `Scope Breadth`: quantidade ponderada de domínios pretendidos.

Uma linguagem de circuito pode ter FSI-Coverage alto e breadth menor. Uma plataforma ampla pode ter breadth alto e coverage baixo. Somar os dois ocultaria esse fato.

## Por que não há notas numéricas neste pacote

A inspeção do repositório foi amostral e não executou uma suíte de conformidade completa. Atribuir notas finais ao OpenQASM, ao QMesh/MZM ou à plataforma inteira seria falsa precisão. O arquivo `tests/conformance/fsi-assessment.template.json` permite uma avaliação rastreável futura.

# Premissas arquiteturais desafiadas

## 1. “Uma linguagem unifica tudo”

Misturar sintaxe não unifica semântica. Q#, OpenQASM, PowerShell, C#, C++, XAML e shell têm modelos incompatíveis de tipos, efeitos e execução. A integração deve ocorrer por contratos e IRs, com blocos incorporados somente quando houver lexer, parser e mapa de origem próprios.

**Decisão recomendada:** `.zen` compõe referências a artefatos; conteúdo inline é restrito e delimitado. Código geral C#/C++/PowerShell não deve ser embutido por padrão.

## 2. “Metamorfose é otimização”

Metamorfose altera placement, formato, precisão, fronteiras e efeitos. Isso é mais próximo de refinamento sob contrato do que de peephole optimization.

**Risco:** uma quantização que reduz qualidade ou uma migração WSL que amplia a superfície de confiança ser tratada como transparente.

## 3. “Memória unificada elimina transferências”

Um pool físico compartilhado não implica coerência gratuita, formato comum, ausência de cópia, page pinning ilimitado ou mesmos allocators entre CPU, GPU e NPU.

**Decisão:** modelar residências, ownership, sincronização, layout, bandwidth e custo de boundary.

## 4. “Ryzen Halo é uma capability fixa”

Há variantes de produto e sistema. A página oficial do developer platform consultada informa Ryzen AI Max+ 395, 16C/32T, Radeon 8060S 40 CUs, XDNA 2, 128 GB LPDDR5x, 256 GB/s e até 60 TFLOPS FP16. Números como 192 GB, 273 GB/s, 61 TFLOPS ou “8065S” não devem ser codificados como universais sem fonte e SKU específicos.

**Decisão:** descoberta dinâmica e perfis por SKU/driver/OS; ausência de capability gera fallback.

## 5. “NPU executa qualquer subgrafo”

Suporte depende de operadores, shapes, precisão, compilador, EP e versão. Um guard booleano `npu.supports(model.prefill_subgraph)` esconde a explicação.

**Decisão:** capability retorna relatório de compatibilidade por operador, custo de particionamento e razão de rejeição.

## 6. “ROCm no Windows e no WSL é equivalente”

Disponibilidade e suporte variam por hardware, driver, runtime e sistema. O plano não pode assumir paridade.

**Decisão:** backends distintos (`windows.rocm`, `wsl.rocm`, `directml`, `onnx.ep`) com testes HIL.

## 7. “QPU melhora inferência local”

Não há benefício genérico demonstrado para roteamento ou inferência LLM local. Latência de fila/rede e custo de codificação podem dominar.

**Decisão:** QPU é opcional, experimental e isolada atrás de benchmarks e baseline clássico. Nunca entra no caminho crítico sem evidência reproduzível.

## 8. “QIR e OpenQASM são backends intercambiáveis”

QIR é uma IR baseada em LLVM com perfis; OpenQASM 3 inclui circuito, controle clássico, timing e calibração. Conversão pode perder informação.

**Decisão:** declarar matriz de features e round-trip; rejeitar lowering que viole o perfil.

## 9. “Windows host + WSL worker é local_only”

Fisicamente local não equivale a mesma trust boundary. WSL possui distro, filesystem, pacotes e serviços próprios.

**Decisão:** attestation do worker, canal autenticado, allowlist, minimização de dados e política de logs.

## 10. “WinUI é observador passivo”

Uma UI que permite mudar placement, política ou workload é plano de controle.

**Decisão:** comandos autenticados, RBAC local, confirmação, event sourcing e separação read/control.

## 11. “500 mil linhas indicam completude”

O snapshot já mostra muitos scaffolds uniformes e extensões divergentes do conteúdo. Volume pode mascarar ausência de implementação.

**Decisão:** medir LOC autorais junto com cobertura, duplicação, diagnósticos, conformidade, densidade de API e maturidade de perfil.

## 12. “Uma árvore imensa deve entrar de uma vez”

Uma megaestrutura cria caminhos vazios, ownership difuso e CI caro.

**Decisão:** monorepo modular com vertical slices: Core → Halo local → WSL → Quantum → UI. Diretórios só entram quando possuem owner, contrato e teste.

## 13. “Scheduler central conhece tudo”

Um scheduler monolítico se torna acoplado a cada runtime.

**Decisão:** planner central opera capabilities normalizadas; adapters de backend traduzem e validam detalhes locais.

## 14. “Prova formal cobre qualidade de modelo”

Tipos e SMT podem provar unidades e políticas, mas não garantem qualidade sem dados e avaliação.

**Decisão:** combinar prova estática, testes diferenciais, monitoramento e aprovação. Não chamar benchmark empírico de prova matemática.

## 15. “Auto-adaptação sempre melhora”

Mudanças frequentes podem causar thrashing, cold start e regressão.

**Decisão:** hysteresis, cooldown, orçamento de migração, shadow evaluation e rollback.

# Fontes e confiança

## Repositório

- https://github.com/alexandrepedrosaai/Windows-AGI-Mesh
- Snapshot analisado: `bf6a90e9260694011122613963263ce74bddef25`

Claims sobre o estado do QMesh/MZM são baseados na inspeção direta dos arquivos citados em `00-audit-basis.md`. Confiança: alta para esses arquivos; média para inferências sobre o repositório completo, pois a análise não foi linha a linha.

## AMD Ryzen AI Halo

- https://www.amd.com/en/products/processors/desktops/ryzen/ryzen-ai-halo/ryzen-ai-max-plus-395.html

A página oficial consultada informa, para o developer platform específico: Ryzen AI Max+ 395, CPU 16C/32T Zen 5, Radeon 8060S 40 CUs RDNA 3.5, XDNA 2, 128 GB LPDDR5x, 256 GB/s, Windows 11 ou Linux e até 60 TFLOPS FP16. Essas características não devem ser generalizadas para toda máquina chamada “Ryzen Halo”. Confiança: alta para o produto/página citados.

## OpenQASM

- http://openqasm.com/versions/3.0/

A especificação cobre tipos quânticos e clássicos, gates, medição, subrotinas, controle, timing, calibração e OpenPulse. Confiança: alta.

## QIR

- https://github.com/qir-alliance/qir-spec
- https://github.com/qir-alliance/qir-spec/blob/main/specification/README.md

QIR é uma representação intermediária baseada em LLVM para programas quânticos e define perfis de capacidades. Confiança: alta.

## Observação

Capacidades de ROCm, XDNA, DirectML, ONNX Runtime e drivers devem ser validadas contra versões e matrizes de suporte vigentes na data de implementação. Este pacote não congela claims de compatibilidade de runtime.

# Inferência LLM .NET

A implementação inclui backend CPU .NET determinístico, perfil local Zenith configurável, seleção Ryzen Halo por capacidade AVX2 e adaptador HTTP remoto para um endpoint autorizado do Maia. O núcleo entregue executa projeção embedding/LM-head e amostragem; ele não afirma equivalência a um Transformer completo nem inclui pesos treinados.

## Pesos mínimos
O modelo espera `token_embedding` e `lm_head`, ambos FP32 com `VocabularySize * HiddenSize` elementos. Para um modelo real, carregue pesos persistidos e acrescente os blocos Transformer ao contrato do backend.

## Segurança
O adaptador Maia exige HTTPS. Endpoint, autenticação e disponibilidade devem ser fornecidos pelo ambiente de implantação.

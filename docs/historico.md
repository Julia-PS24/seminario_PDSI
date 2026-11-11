# Histórico do tema

Este arquivo explica como o grupo chegou ao tema atual, para que qualquer pessoa (ou o Claude Code) entenda o porquê das escolhas.

| Data | Etapa | O que aconteceu |
| --- | --- | --- |
| 30/10/2026 | Primeira proposta | Remoção do zumbido de 60 Hz de gravações de voz com a DFT (zerar raias e DFT inversa). |
| 05/11/2026 | Retorno do professor | "Muito simples para 5 semanas." Pediu técnicas clássicas e modernas (redes neurais), com dados reais de datasets existentes (exemplo citado: sinais biológicos), cronograma semana a semana e foco em "como será feito". |
| 05/11/2026 | Plano B | Remoção de ruído em imagens: clássicos vs. redes, em 3 cenários (gaussiano e periódico sintéticos no BSD68, ruído real no SIDD). |
| 05/11/2026 | Versão enxuta | O grupo achou os métodos complexos. Ficaram 4 filtros (média, mediana, passa-baixa e notch na DFT 2D) + DnCNN pré-treinada. Código testado em BSD68/Set12. |
| 06/11/2026 | Prévia apresentada | Professor satisfeito com a proposta, mas pediu para **convergir para um tema mais específico, com um dataset específico e exemplos reais**. |
| 10/11/2026 | Tema atual | Grupo quis algo ligado a filmes ou novelas. Escolhido: **remoção de granulação de filme**, com quadros reais de filmes em domínio público. |
| 10/11/2026 | Troca de dataset | O FilmGrain (InterDigital) exige pedido por e-mail. Adotado o Neural Film Grain Rendering Dataset (Kaggle, acesso livre), gerado com o mesmo modelo físico de grão. |

## Lições que continuam valendo

- **Vazamento espectral** (lição do 60 Hz): quando uma componente não cai exatamente numa raia da DFT, a energia se espalha. Volta aqui na estimativa da PSD (por isso a janela de Hann e o método de Welch).
- **Ajuste justo:** parâmetros escolhidos fora do teste (antes no Set12, agora no conjunto de ajuste).
- **Hipótese refutada é resultado:** no teste da versão anterior, a vantagem da DnCNN sobre o melhor clássico *caiu* com o nível de ruído (3,2 → 2,5 dB), contra a hipótese inicial.
- **Descompasso de ruído:** a DnCNN treinada em ruído gaussiano praticamente não removeu ruído periódico (ganho ≈ 0,1 dB). A H2 atual generaliza essa observação para o grão.

## Por que não novelas/VHS

O dataset disponível para fitas analógicas (TAPE, Agnolucci et al., WACV 2024) tem defeitos sintéticos como perda de sincronismo (mistracking) e ondulação de borda, que não são ruído e não se tratam com filtros da disciplina. Além disso, novelas têm direitos autorais, o que impede usá-las como exemplos reais. Filmes em domínio público resolvem esse problema.

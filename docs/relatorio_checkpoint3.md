# Do checkpoint 2 ao checkpoint 3: validação real (H3), benchmark justo e roteiro de slides

Documento de apoio para revisão da equipe e montagem dos slides do **Checkpoint 3** (entrega: 04/12/2026), preparado em 02/12/2026. O relatório oficial da disciplina é o [readme da raiz](../readme.md). Todos os números abaixo foram conferidos diretamente em `resultados/`.

## 1. Resumo executivo dos vereditos (H1–H3)

| Hipótese | Critério pré-fixado | Resultado verificado | Veredito |
| --- | --- | --- | --- |
| **H1** | Planura do grão < controle branco nas 5 faixas e queda ≥ 10% na meia potência (faixa 0 → 4) | Planura 0,7190 → 0,1743 vs. ~0,9999; queda de **56,52%** (0,3594 → 0,1563 ciclos/pixel) em 300 pares de ajuste | **Confirmada** |
| **H2** | DnCNN pré abaixo do melhor clássico em ≥ 3/5 faixas; DnCNN ajustada acima de todos nas 5 faixas (diferença < 0,5 dB exige Wilcoxon p < 0,05) | Wiener venceu os clássicos nas 5 faixas (23,434 dB); DnCNN pré perdeu em 4/5 (20,537 dB); DnCNN ajustada venceu nas 5 faixas (+1,501 a +2,012 dB; **25,200 dB**, SSIM **0,6662**) em 2.000 pares de teste | **Confirmada** |
| **H3** | Correlação de Spearman $\rho \ge 0{,}8$ entre ranking sem referência nos filmes reais e ranking por PSNR no teste | Principal (Parseval): **$\rho = -0{,}4058$** ($p = 0{,}4247$); sensibilidade faixa 2 fixa: **$\rho = 0{,}0000$** ($p = 1{,}0000$); refutada nos 3 filmes em 24 quadros reais | **Refutada** |

> [!NOTE]
> Conforme o contrato metodológico (`docs/decisoes.md`), uma hipótese refutada é um resultado científico válido e informativo: nenhuma métrica, divisão, parâmetro ou peso foi alterado após o teste.

## 2. O que avançou desde o checkpoint 2

Foram acrescentadas duas etapas finais, executadas de cima para baixo e auditadas com hashes SHA-256:

| Etapa | Notebook | Escopo | Artefatos em `resultados/` |
| --- | --- | --- | --- |
| **06 — Reais e H3** | `notebooks/06_reais/06_reais.ipynb` | 24 quadros reais (8 por filme, `256×256`, `dados/reais/fontes.csv`), seleção objetiva de faixa via Parseval + sensibilidade faixa 2, métricas sem referência e Spearman | `h3_reais.csv`, `h3_resumo.csv`, `06_execucao.json`, `figuras/h3_ranking.png`, `figuras/qualitativo_reais.png` |
| **07 — Benchmark justo** | `notebooks/07_benchmark/07_benchmark.ipynb` | 25 imagens estratificadas do teste (`481×321`), 6 métodos na mesma CPU + DnCNN em GPU DirectML (`b=1` e `b=8`), FLOPs/parâmetros, escalabilidade e amortização | `benchmark_tempo.csv`, `benchmark_custo.json`, `07_execucao.json`, `figuras/benchmark_pareto.png`, `figuras/benchmark_tradeoff.png` |

## 3. Quadros reais e refutação de H3 (`06_reais`)

### Protocolo objetivo sem recalibração

- **Dados:** 24 quadros em tons de cinza (`256×256`), 8 de cada filme em domínio público: *Bronenosets Potyomkin* (1925), *The Phantom of the Opera* (1925) e *Trader Thorne* (ca. 1956).
- **Regra de seleção de faixa:** pelo Teorema de Parseval sobre a PSD congelada $S_n^{(f)}$ (`bloco=64`) de `resultados/espectros.json`, $\sigma_{\text{ref}}(f) = \sqrt{\overline{S_n^{(f)}}}$ vale `13,09`, `19,01`, `27,25`, `34,58` e `41,72` nas faixas 0 a 4. Cada quadro escolhe $f^* = \arg\min_f |\hat{\sigma}_{\text{real}} - \sigma_{\text{ref}}(f)|$. Como o ruído estimado nas entradas reais foi muito baixo (`0,719 ± 0,537`), todos os 24 quadros selecionaram a faixa 0.
- **Sensibilidade:** repetição com faixa mediana `2` fixa para todos os quadros.

### Tabela consolidada (`resultados/h3_resumo.csv`, n = 24 quadros)

| Caso | Ruído residual (↓) | Nitidez / Laplaciano (↑) | Pos. ruído | Pos. nitidez | Pos. média | Rank real | Rank sintético |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Granulada (ref.) | 0,719 ± 0,537 | 560,4 ± 660,9 | — | — | — | — | — |
| DnCNN pré-treinada | 0,234 ± 0,168 | 514,6 ± 642,4 | 2 | 2 | 2,0 | 1,0 | 6,0 |
| DnCNN ajustada | 0,351 ± 0,287 | 2.573,4 ± 3.722,0 | 4 | 1 | 2,5 | 2,0 | 1,0 |
| Média | 0,096 ± 0,062 | 114,0 ± 105,3 | 1 | 6 | 3,5 | 3,0 | 5,0 |
| Mediana | 0,331 ± 0,212 | 403,0 ± 405,5 | 3 | 5 | 4,0 | 4,0 | 4,0 |
| Wiener | 0,638 ± 0,478 | 489,0 ± 560,6 | 6 | 3 | 4,5 | 5,5 | 2,0 |
| Passa-baixa | 0,581 ± 0,429 | 468,9 ± 521,6 | 5 | 4 | 4,5 | 5,5 | 3,0 |

- **Spearman principal:** $\rho = -0{,}4058$ ($p = 0{,}4247$) → **H3 refutada**.
- **Sensibilidade (faixa 2 fixa):** $\rho = 0{,}0000$ ($p = 1{,}0000$) → também refutada.
- **Por filme:** *Potemkin* $\rho = -0{,}1765$ ($p = 0{,}7379$), *Phantom* $\rho = -0{,}3479$ ($p = 0{,}4993$), *Trader Thorne* $\rho = -0{,}0304$ ($p = 0{,}9545$).

### Explicação do *domain shift*

Nos transfers públicos digitalizados (MPEG2, VHS em *Phantom*, entrelaçamento em *Trader Thorne*), a compressão já removeu a maior parte do ruído de alta frequência (`0,72` vs. `13,09`–`41,72` no dataset sintético). Na faixa 0, `wiener` (`escala=0,125`) e `passa_baixa` (`d0=0,80`) quase não filtram; a `dncnn_ajustada` amplifica bordas e linhas de entrelaçamento (nitidez 4,6× a entrada); e a `dncnn_pre` (cega em ruído branco $\sigma \in [0, 55]$) remove o ruído residual mantendo nitidez próxima à entrada, assumindo o 1º lugar no índice sem referência.

![Trade-off e rankings H3](../resultados/figuras/h3_ranking.png)

![Painel qualitativo nos 3 filmes reais](../resultados/figuras/qualitativo_reais.png)

## 4. Benchmark justo e custo computacional (`07_benchmark`)

Medido em 25 imagens estratificadas do teste (`481×321`, 5 por faixa, semente 42, warmup 3) na mesma CPU (`AMD Ryzen 5 4600G`) e na GPU `AMD Radeon RX 7600` (DirectML, com sincronização real `.cpu().numpy()`):

| Método (dispositivo) | Média (ms) | Mediana (ms) | p95 (ms) | Vazão (img/s) | Speedup vs. CPU | Complexidade / imagem |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Média (CPU) | 1,29 | 1,23 | 1,73 | 775,5 | 1,0× | 0,93 MFLOPs |
| Passa-baixa (CPU) | 21,73 | 21,71 | 22,11 | 46,0 | 1,0× | 27,23 MFLOPs |
| Wiener (CPU) | 53,82 | 48,58 | 75,12 | 18,6 | 1,0× | 126,66 MFLOPs (média) |
| Mediana (CPU) | 116,15 | 84,85 | 255,26 | 8,6 | 1,0× | 28,80 Mops (média) |
| DnCNN pré (CPU) | 733,13 | 721,16 | 819,96 | 1,4 | 1,0× | 205,64 GFLOPs |
| DnCNN ajustada (CPU) | 724,47 | 724,55 | 750,42 | 1,4 | 1,0× | 205,64 GFLOPs |
| DnCNN pré (GPU, b=1) | 19,29 | 18,93 | 20,67 | 51,8 | 38,0× | 205,64 GFLOPs |
| DnCNN ajustada (GPU, b=1) | 19,36 | 18,78 | 22,65 | 51,7 | 37,4× | 205,64 GFLOPs |
| DnCNN ajustada (GPU, b=8) | 18,49 | 18,47 | 18,60 | 54,1 | 39,2× | 205,64 GFLOPs |

- **Tamanho e custo da rede:** 665.921 parâmetros (20 camadas `Conv2d`, 2,55 MiB em disco), **102,63 GMACs / 205,64 GFLOPs** por imagem `481×321` (1.624× os FLOPs médios do Wiener).
- **Escalabilidade (`1024×1024`):** `media` 21,45 ms | `passa_baixa` 112,64 ms | `wiener` 219,50 ms | `mediana` 549,15 ms | `dncnn_ajustada` **5.110,69 ms (CPU)** vs. **131,75 ms (GPU, speedup 38,8×)**.
- **Amortização do treino (1.581,12 s = 26,35 min):** frente ao Wiener em CPU, a `dncnn_ajustada` na RX 7600 economiza 34,46 ms/img (`b=1`) ou 35,33 ms/img (`b=8`), pagando o tempo de treino após **45.881 imagens (~31,86 min de vídeo a 24 fps)** em lote 1 ou **44.756 imagens (~31,08 min)** em lote 8 — além de entregar **+1,766 dB** globais (+1,501 a +2,012 dB por faixa).

![Fronteira de Pareto PSNR vs tempo](../resultados/figuras/benchmark_pareto.png)

![Trade-off por faixa e escalabilidade por resolução](../resultados/figuras/benchmark_tradeoff.png)

## 5. Resposta à pergunta científica

> **Quando um filtro clássico desenhado pelo espectro basta, e quando uma rede neural compensa?**

- **Compensa rede neural ajustada:** quando há **GPU**, volume suficiente (~31–32 min de filme 24 fps já amortizam o treino frente ao Wiener em CPU), exigência de máxima fidelidade (+1,50 a +2,01 dB sobre Wiener nas 5 faixas) e **compatibilidade de domínio** entre treino e aplicação (ex.: pré-processamento AV1 sobre digitalizações limpas sem compressão destrutiva prévia).
- **Bastam filtros clássicos (ou não filtrar):** em **CPU-only / embarcado** (DnCNN é 13,5× mais lenta que Wiener e >5 s em `1024×1024`), quando **não há pares representativos para treinar** (risco de *domain shift* visto em H3) ou em **grão muito fino (faixa 0) sem rede ajustada**, onde não filtrar (26,948 dB) supera todos os clássicos testados.

## 6. Roteiro sugerido de slides (Checkpoint 3)

| Slide | Título sugerido | Pontos-chave | Figura / tabela recomendada |
| --- | --- | --- | --- |
| 1 | Capa e pergunta científica | Remoção de granulação de filme: filtros clássicos vs. redes neurais | — |
| 2 | Pipeline completo (01–07) | 7 notebooks reproduzíveis, 2.000 pares sintéticos + 24 quadros reais + benchmark justo | `resultados/figuras/fluxograma.png` |
| 3 | H1 confirmada: o grão é colorido | Planura < controle branco nas 5 faixas; queda de 56,52% na meia potência | `resultados/figuras/h1_perfis.png` |
| 4 | H2 confirmada: clássico vs. DnCNN | Wiener lidera clássicos (23,43 dB); DnCNN pré falha (20,54 dB); ajustada lidera nas 5 faixas (25,20 dB) | `resultados/figuras/h2_psnr.png` |
| 5 | Inspeção qualitativa no sintético | Comparação visual e mapas de erro nas faixas extremas (0 e 4) | `qualitativo_0.png` / `qualitativo_4.png` |
| 6 | Protocolo em filmes reais (H3) | 3 filmes públicos (24 quadros `256×256`), regra Parseval congelada + sensibilidade faixa 2 | Tabela resumida do protocolo |
| 7 | H3 refutada: rankings e *domain shift* | $\rho = -0{,}4058$ ($p = 0{,}4247$); sensibilidade faixa 2 $\rho = 0{,}0$; por que transfers MPEG2/VHS invertem o ranking | `resultados/figuras/h3_ranking.png` |
| 8 | Evidência visual do *domain shift* | Grão fraco nos transfers e realce de entrelaçamento pela `dncnn_ajustada` em *Trader Thorne* | `resultados/figuras/qualitativo_reais.png` |
| 9 | Benchmark justo: CPU vs. GPU | Mesma CPU: DnCNN 724 ms vs. Wiener 53,8 ms (13,5×); GPU RX 7600: 18,5–19,4 ms (speedup 37–39×) | `resultados/figuras/benchmark_pareto.png` |
| 10 | Custo computacional e amortização | 665.921 params, 205,64 GFLOPs (1.624× Wiener); treino de 26,35 min amortiza em ~45–46 mil quadros (~31–32 min 24 fps) | `resultados/figuras/benchmark_tradeoff.png` |
| 11 | Síntese e resposta à pergunta | Matriz de decisão prática: quando usar clássico, quando usar rede ajustada e quando não filtrar | Tabela de cenários (seção 5) |
| 12 | Conclusões e trabalhos futuros | Veredito final H1/H2/H3; próximos passos: degradações compostas (grão + compressão) e digitalizações sem perda | — |

### Cuidados na apresentação

- Apresentar a refutação de **H3** como **achado científico relevante** (*domain shift* real em acervos comprimidos), não como erro de execução.
- Sempre especificar o hardware ao citar tempos: em **CPU**, clássicos são muito mais rápidos; em **GPU**, a DnCNN ajustada supera o Wiener em CPU tanto em qualidade quanto em latência.
- Inserir o link final dos slides do Checkpoint 3 em [`../readme.md`](../readme.md) (seção `Apresentações`) antes da entrega de 04/12/2026.

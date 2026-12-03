# 06 — Quadros reais e validação da Hipótese H3

Este notebook executa a validação em quadros reais de filmes antigos em domínio público (sem gabarito limpo) e testa a **Hipótese H3** do projeto, utilizando exclusivamente os parâmetros clássicos, espectros de potência e pesos de rede congelados nas etapas 02–04.

## Entradas

- `dados/reais/candidatos.csv` — catálogo dos filmes em domínio público no Internet Archive (3 filmes marcados como `escolhido`: *Bronenosets Potyomkin* 1925, *The Phantom of the Opera* 1925 e *Trader Thorne* ca. 1956).
- `resultados/parametros.json` — parâmetros ótimos congelados dos filtros clássicos por faixa (etapa 03).
- `resultados/espectros.json` — PSDs congeladas $S_x$ e $S_n$ por faixa (etapa 02).
- `resultados/resumo.csv` — métricas agregadas do teste sintético (etapa 05), usadas para o ranking de referência por PSNR médio.
- `pesos/dncnn_gray_blind.pth` e `pesos/dncnn_grao.pth` — pesos da DnCNN pré-treinada e ajustada (etapa 04).

## Saídas

- `dados/reais/frames/*.png` — quadros recortados (`256×256`, tons de cinza) extraídos localmente (fora do Git via `.gitignore`).
- `dados/reais/fontes.csv` — manifesto versionado dos quadros reais selecionados (filme, URL, trecho, timestamp, resoluções, SHA-256 e observações).
- `resultados/h3_reais.csv` — métricas por quadro real e método (7 casos: `granulada`, `media`, `mediana`, `passa_baixa`, `wiener`, `dncnn_pre`, `dncnn_ajustada`).
- `resultados/h3_resumo.csv` — resumo agregado por método, posições em ruído residual e nitidez, ranking real e ranking sintético.
- `resultados/06_execucao.json` — registro completo de reprodutibilidade, hashes SHA-256, resultados H3 (principal, por filme e sensibilidade com faixa fixa 2).
- `resultados/figuras/h3_ranking.png` — gráfico trade-off Ruído Residual × Nitidez e comparação de rankings (Spearman).
- `resultados/figuras/qualitativo_reais.png` — painel qualitativo com recortes 128×128 dos 3 filmes nos 7 casos.

## Regra de seleção de faixa nos quadros reais (raio desconhecido)

Como filmes reais não possuem raio de grão conhecido nem imagem limpa de referência:

1. **Protocolo principal (objetivo, sem recalibração):** calculamos o desvio-padrão de ruído de referência de cada faixa $f \in \{0,\dots,4\}$ pelo Teorema de Parseval sobre a PSD congelada $S_n^{(f)}$ (`bloco=64`) em `resultados/espectros.json`: $\sigma_{\text{ref}}(f) = \sqrt{\overline{S_n^{(f)}}}$. Para cada quadro real, estimamos $\hat{\sigma}_{\text{real}}$ via `skimage.restoration.estimate_sigma` nas regiões planas da imagem original e selecionamos a faixa $f^* = \arg\min_f |\hat{\sigma}_{\text{real}} - \sigma_{\text{ref}}(f)|$.
2. **Análise de sensibilidade:** repetimos toda a avaliação fixando a faixa mediana `2` para todos os quadros, registrando a correlação de Spearman correspondente em `resultados/06_execucao.json`.

## Métricas sem referência e critério H3

As máscaras são definidas de forma determinística na imagem original (suavizada com Gaussiana $\sigma=1{,}5$ para separar estrutura do grão) e aplicadas igualmente a todos os 7 casos após `np.clip(y, 0, 255)`:

- **Ruído residual (menor é melhor):** média de `skimage.restoration.estimate_sigma` sobre os 25% blocos `32×32` mais planos (menor gradiente médio de Sobel).
- **Nitidez (maior é melhor):** variância do Laplaciano sobre os 25% pixels de maior gradiente de Sobel (excluindo margem de 4 px).
- **Ranking H3:** média das posições (1 a 6) dos seis métodos (excluindo `granulada`, mantida como referência) em ruído residual e nitidez.
- **Critério H3:** correlação de Spearman $\rho \ge 0{,}8$ entre o ranking nos quadros reais e o ranking por PSNR médio ponderado no teste sintético (`resultados/resumo.csv`).

## Como executar

Execute `06_reais.ipynb` de cima para baixo no Jupyter local (`.venv-directml`) ou no Google Colab. Se `dados/reais/fontes.csv` e os PNGs em `dados/reais/frames/` já estiverem presentes com SHA-256 válido, o notebook reutiliza os arquivos locais; caso contrário, extrai automaticamente os quadros via `imageio-ffmpeg` a partir das URLs em `dados/reais/candidatos.csv`.

## Análise complementar: `06b_sensibilidade.ipynb`

Feita em 03/12/2026, após os resultados. Não altera o critério de H3, o protocolo principal nem as saídas de `06_reais.ipynb`.

- **O que faz:** repete o ranking de H3 com cada faixa fixa (0 a 4) nos clássicos. Também mede, nos 300 pares do conjunto de ajuste, o desvio verdadeiro do grão, o $\sigma_{\text{ref}}$ de Parseval e o `estimate_sigma` usado nos quadros reais.
- **Por que não precisa dos pesos:** as redes são cegas e não recebem a faixa, então suas métricas por quadro são lidas de `resultados/h3_reais.csv`.
- **Quadros:** reutiliza `dados/reais/frames/` se o SHA-256 bater com `fontes.csv`; senão, reextrai só os 24 quadros listados, com o mesmo comando ffmpeg, e para se o hash divergir.
- **Validação interna:** reproduz `h3_reais.csv` na faixa 0 com diferença zero e o $\rho$ da faixa 2 de `06_execucao.json`.
- **Entradas extras:** `dados/divisao.csv` e o dataset (só o conjunto de ajuste), localizado em `dados/NeuralFilmGrainRendering/` ou baixado via KaggleHub.
- **Saídas:** `resultados/h3_sensibilidade.csv` (ranking e Spearman por faixa fixa), `resultados/h3_regua.csv` (desvio verdadeiro, $\sigma_{\text{ref}}$ e $\hat{\sigma}$ por faixa no ajuste), `resultados/06b_execucao.json` e `resultados/figuras/h3_regua_sensibilidade.png`.
- **Execução:** CPU, Jupyter local ou Colab, de cima para baixo.

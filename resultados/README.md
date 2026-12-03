# Resultados e intercâmbio entre notebooks

## Estado atual — checkpoint 3 (completo)

Todas as sete etapas (`01_dados` a `07_benchmark`) foram executadas e auditadas, sustentando o relatório final ([`../readme.md`](../readme.md)) e o guia de slides ([`../docs/relatorio_checkpoint3.md`](../docs/relatorio_checkpoint3.md)):

- **Etapas 01–05 (sintético, H1 e H2):** `manifesto_pares.csv`, `h1_planura.csv`, `espectros.json`, `ajuste_classicos.csv`, `ajuste_comparacao_entrada.csv`, `parametros.json`, `dncnn_curva.csv`, `resultados.csv` (14.000 registros, 7 casos nos 2.000 pares de teste), `resumo.csv`, `h2_comparacoes.csv` e `01_execucao.json` a `05_execucao.json`. Figuras: `fluxograma.png`, `h1_perfis.png`, `h1_psd_0.png`–`h1_psd_4.png`, `h2_psnr.png`, `dncnn_curva.png`, `qualitativo_0.png`, `qualitativo_4.png`.
- **Etapa 06 (quadros reais e H3):**
  - `h3_reais.csv`: 168 linhas (24 quadros reais × 7 casos) com ruído residual (`estimate_sigma`), nitidez (variância do laplaciano), faixa selecionada e tempo.
  - `h3_resumo.csv`: resumo agregado por método, posições em ruído residual e nitidez, ranking real e ranking sintético (Spearman $\rho = -0{,}4058$, $p = 0{,}4247$; H3 refutada).
  - `06_execucao.json`: proveniência, hashes SHA-256 de todas as entradas, regra via Parseval, resultados principais, por filme e análise de sensibilidade na faixa 2 fixa ($\rho = 0{,}0$, $p = 1{,}0$).
  - Figuras: `figuras/h3_ranking.png` (trade-off ruído × nitidez e comparação de rankings) e `figuras/qualitativo_reais.png` (painel qualitativo com recortes 128×128 dos 3 filmes nos 7 casos).
- **Etapa 06b (análise complementar de H3, `notebooks/06_reais/06b_sensibilidade.ipynb`, feita após os resultados):**
  - `h3_sensibilidade.csv`: 30 linhas (5 faixas fixas × 6 métodos) com médias de ruído residual e nitidez, posições, ranking real, ranking sintético e Spearman por faixa ($\rho$ de $-0{,}41$ a $0{,}00$; H3 refutada em todas).
  - `h3_regua.csv`: por faixa, nos 300 pares de ajuste (recorte 256×256), desvio verdadeiro do grão, $\sigma_{\text{ref}}$ de Parseval, $\hat{\sigma}$ de `estimate_sigma` e escolhas da regra do notebook 06.
  - `06b_execucao.json`: proveniência, hashes de entradas e saídas, validação contra o notebook 06 e resultados.
  - Figura: `figuras/h3_regua_sensibilidade.png` (régua de seleção de faixa e Spearman por faixa fixa).
- **Etapa 07 (benchmark justo e custo computacional):**
  - `benchmark_tempo.csv`: 50 linhas com média, mediana, desvio-padrão, p95, vazão, speedup GPU vs. CPU e pico de RAM por método, dispositivo (`cpu` e `gpu_directml`), lote (`1` e `8`) e faixa (25 imagens estratificadas do teste, `481×321`).
  - `benchmark_custo.json`: metadados de hardware (`Ryzen 5 4600G` + `Radeon RX 7600`), parâmetros (665.921), MACs/FLOPs (205,64 GFLOPs/img na DnCNN), memória, escalabilidade (`256×256` a `1024×1024`), trade-off por faixa e amortização do treino (~45–46 mil quadros / ~31–32 min de vídeo 24 fps).
  - `07_execucao.json`: proveniência e hashes SHA-256 de entradas e saídas.
  - Figuras: `figuras/benchmark_pareto.png` (fronteira de Pareto PSNR × tempo em CPU e GPU) e `figuras/benchmark_tradeoff.png` (ganho por faixa e escalabilidade por resolução).

Esta pasta é o contrato de dados entre etapas e a fonte dos números do relatório. Versione CSVs, JSONs e figuras finais leves, acompanhados de indicação do notebook, dataset, semente, parâmetros, contagem de amostras e data de execução. Não versione imagens do dataset, vídeos, pesos `.pth` ou arquivos temporários.

Nomes previstos: manifesto de pares, `h1_planura.csv`, `parametros.json`, `resultados.csv`, `resumo.csv` e `figuras/`. A divisão fica em `../dados/divisao.csv`. As colunas e a proveniência devem ser descritas pelo notebook produtor. Consumidores devem verificar esquema e contagens antes de usar os arquivos. Se um artefato ainda não foi produzido, deixe a etapa dependente pendente; não crie um CSV fictício.

No Colab, a sessão não preserva `/content`. Um notebook pode baixar os artefatos leves versionados do repositório ou receber upload deles; grave a saída em Drive ou baixe-a ao fim. No Jupyter local, use caminhos relativos à raiz do repositório.

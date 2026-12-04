# 07 — Benchmark de Tempo, Custo Computacional e Trade-off

Este notebook executa um benchmark controlado e justo dos seis métodos avaliados na etapa 05 (`media`, `mediana`, `passa_baixa`, `wiener`, `dncnn_pre` e `dncnn_ajustada`), comparando:

1. **Inferência na mesma CPU** para todos os seis métodos (com warmup explícito, múltiplas repetições e amostra estratificada de 25 imagens do conjunto `teste`, 5 por faixa, semente 42).
2. **Inferência em GPU** (DirectML / CUDA quando disponível) para `dncnn_pre` e `dncnn_ajustada` em `batch=1` e `batch=8`, com sincronização real GPU→CPU antes de encerrar o cronômetro.
3. **Custo computacional**: número exato de parâmetros, tamanho em disco/memória, MACs/FLOPs por imagem na resolução nativa (`481×321`), pico de memória RAM aproximado e escalabilidade por resolução (`256×256`, `321×481`, `512×512`, `1024×1024`).
4. **Análise de trade-off e amortização**: cruzamento das métricas de qualidade do teste (`resultados/resumo.csv`) com os tempos medidos e o custo real de treinamento (`resultados/04_execucao.json`) para responder objetivamente quando compensa usar rede neural versus filtros clássicos.

## Entradas

- `dados/divisao.csv` (divisão oficial, conjunto `teste`, semente 42)
- Dataset KaggleHub `gwilhermlsn/neuralfilmgrainrendering/versions/2`
- `resultados/parametros.json` (parâmetros congelados dos filtros clássicos por faixa)
- `resultados/espectros.json` (espectros $S_x$ e $S_n$ do filtro de Wiener)
- `resultados/resumo.csv` (PSNR e SSIM médios no teste por faixa e método)
- `resultados/04_execucao.json` (custo real de treinamento da DnCNN)
- `pesos/dncnn_gray_blind.pth` e `pesos/dncnn_grao.pth`

## Saídas

- `resultados/benchmark_tempo.csv`: estatísticas de latência (média, mediana, desvio-padrão, p95 em ms/imagem), vazão (img/s), speedup GPU vs CPU e pico de RAM por método, dispositivo, lote e faixa.
- `resultados/benchmark_custo.json`: metadados de hardware, parâmetros, MACs/FLOPs, memória, escalabilidade por resolução, custo de treinamento, tabela de trade-off por faixa e ponto de equilíbrio de amortização.
- `resultados/07_execucao.json`: registro de proveniência da execução com hashes SHA-256.
- `resultados/figuras/benchmark_pareto.png`: fronteira de Pareto Qualidade (PSNR médio no teste) × Tempo de inferência (ms/imagem, escala log) em CPU e GPU.
- `resultados/figuras/benchmark_tradeoff.png`: ganho de PSNR por faixa de grão vs tempo relativo e escalabilidade por resolução.

## Execução

- **Local (Windows + Radeon RX 7600):** selecione o kernel `.venv-directml\Scripts\python.exe` e execute todas as células de cima para baixo com a máquina ociosa (evitando concorrência pesada de CPU/GPU durante a cronometragem).
- **Google Colab:** abra `07_benchmark.ipynb`, garanta que os artefatos de `resultados/` e os pesos em `pesos/` estejam acessíveis (ou monte o Google Drive em `RAIZ_MANUAL`) e execute de cima para baixo.

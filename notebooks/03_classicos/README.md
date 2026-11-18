# 03 — Filtros clássicos e Wiener

Entrada: divisão de `01_dados`, dataset via KaggleHub e PSD estimada somente no ajuste em `02_espectro`. Implementar média, mediana, passa-baixa gaussiano na DFT 2D e Wiener por blocos. Escolher parâmetros pelo PSNR no ajuste, sem consultar o teste.

Saídas previstas: parâmetros por método e faixa, métricas de ajuste e verificações de sanidade. O notebook deve explicitar a grade testada e avisar quando o ótimo cair na borda. O checkpoint 1 em `../../checkpoints/` é histórico exploratório e não substitui este protocolo.

Notebook implementado: `03_filtros_e_wiener.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução experimental completa será feita pelo grupo; a presença do código não marca o critério de aceite como cumprido.

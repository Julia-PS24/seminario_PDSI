# 04 — DnCNN

Entrada: divisão de `01_dados`, dataset via KaggleHub e pesos KAIR obtidos na sessão ou em armazenamento persistente. Avaliar a rede pré-treinada e ajustar a mesma arquitetura no conjunto de treino, escolhendo o ponto pelo conjunto de ajuste.

Saídas previstas: curva de treino e métricas leves em `resultados/`; pesos `.pth` permanecem fora do Git. Registrar CPU/GPU, tempo, semente, número de iterações e local dos pesos. No Colab, salvar pesos em Drive ou baixá-los antes de encerrar a sessão.

Notebook implementado: `04_dncnn.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução experimental completa será feita pelo grupo; a presença do código não marca o critério de aceite como cumprido.

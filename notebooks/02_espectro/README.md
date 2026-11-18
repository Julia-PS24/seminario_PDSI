# 02 — Análise espectral (H1)

Entrada: divisão de `01_dados`, imagens do KaggleHub e apenas conjuntos permitidos para análise/ajuste. Medir PSD de Welch do resíduo por faixa, perfil radial, planura e frequência de meia potência; comparar com ruído branco de mesmo desvio processado da mesma forma.

Saídas previstas: `resultados/h1_planura.csv`, figuras de PSD e perfis em `resultados/figuras/`, e PSDs usadas pelo Wiener. O notebook deve registrar amostras por faixa e manter o teste reservado para a avaliação final.

Notebook implementado: `02_analise_espectral.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução experimental completa será feita pelo grupo; a presença do código não marca o critério de aceite como cumprido.

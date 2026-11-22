# 02 — Análise espectral (H1)

## Estado atual — checkpoint 2

Os 300 pares de ajuste produziram planura menor que o controle nas cinco faixas e queda de 56,52% na meia potência entre as extremas, satisfazendo H1 nesse protocolo.

Veja também o [relatório descritivo para a equipe](../../docs/relatorio_checkpoint2.md).


Entrada: divisão de `01_dados`, imagens do KaggleHub e apenas conjuntos permitidos para análise/ajuste. Medir PSD de Welch do resíduo por faixa, perfil radial, planura e frequência de meia potência; comparar com ruído branco de mesmo desvio processado da mesma forma.

Saídas produzidas: `resultados/h1_planura.csv`, figuras de PSD e perfis em `resultados/figuras/`, e PSDs usadas pelo Wiener. O notebook deve registrar amostras por faixa e manter o teste reservado para a avaliação final.

Notebook implementado: `02_analise_espectral.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução desta etapa foi concluída e as saídas verificadas; a interpretação final continua sujeita à revisão humana da equipe.

# 01 — Dados e divisão

## Estado atual — checkpoint 2

Divisão verificada: 85 imagens limpas/1.700 pares no treino, 15/300 no ajuste e 100/2.000 no teste, sem cruzamento de imagens limpas entre conjuntos.

Veja também o [relatório descritivo para a equipe](../../docs/relatorio_checkpoint2.md).


O notebook obtém o dataset com KaggleHub, encontra `Mixed/{train,test}` e `Mixed_grain/{train,test}`, lê os `hyperparameters.json`, seleciona fotografias e gera identificadores de imagem limpa que incluem a partição original.

Saídas produzidas: manifesto leve de pares em `resultados/` e `dados/divisao.csv`, com colunas documentadas no próprio notebook. Persistir identificadores e caminhos relativos à raiz do dataset, nunca caminhos absolutos de `/content` ou do computador de uma pessoa. Validar arquivos existentes, contagens por conjunto e faixa e ausência de vazamento por imagem limpa. A versão do dataset, semente 42 e critério de seleção devem acompanhar a saída.

Notebook implementado: `01_dados_e_divisao.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução desta etapa foi concluída e as saídas verificadas; a interpretação final continua sujeita à revisão humana da equipe.

# 01 — Dados e divisão

Implementar aqui o notebook que obtém o dataset com KaggleHub, encontra `Mixed/{train,test}` e `Mixed_grain/{train,test}`, lê os `hyperparameters.json`, seleciona fotografias e gera identificadores de imagem limpa que incluem a partição original.

Saídas previstas: manifesto leve de pares em `resultados/` e `dados/divisao.csv`, com colunas documentadas no próprio notebook. Persistir identificadores e caminhos relativos à raiz do dataset, nunca caminhos absolutos de `/content` ou do computador de uma pessoa. Validar arquivos existentes, contagens por conjunto e faixa e ausência de vazamento por imagem limpa. A versão do dataset, semente 42 e critério de seleção devem acompanhar a saída.

Notebook implementado: `01_dados_e_divisao.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução experimental completa será feita pelo grupo; a presença do código não marca o critério de aceite como cumprido.

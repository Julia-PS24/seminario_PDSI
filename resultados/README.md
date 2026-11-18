# Resultados e intercâmbio entre notebooks

Esta pasta é o contrato de dados entre etapas e a fonte dos números do relatório. Versione CSVs, JSONs e figuras finais leves, acompanhados de indicação do notebook, dataset, semente, parâmetros, contagem de amostras e data de execução. Não versione imagens do dataset, vídeos, pesos `.pth` ou arquivos temporários.

Nomes previstos: manifesto de pares, `h1_planura.csv`, `parametros.json`, `resultados.csv`, `resumo.csv` e `figuras/`. A divisão fica em `../dados/divisao.csv`. As colunas e a proveniência devem ser descritas pelo notebook produtor. Consumidores devem verificar esquema e contagens antes de usar os arquivos. Se um artefato ainda não foi produzido, deixe a etapa dependente pendente; não crie um CSV fictício.

No Colab, a sessão não preserva `/content`. Um notebook pode baixar os artefatos leves versionados do repositório ou receber upload deles; grave a saída em Drive ou baixe-a ao fim. No Jupyter local, use caminhos relativos à raiz do repositório.

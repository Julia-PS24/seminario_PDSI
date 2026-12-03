# Notebooks experimentais

Cada etapa é um notebook executável de cima para baixo no Colab ou Jupyter. **Não é necessário consolidar o código em um notebook único.** O intercâmbio ocorre por arquivos em `../resultados/`; `05_avaliacao` lê os artefatos anteriores e gera tabelas e figuras para o relatório e os slides.

| Ordem | Pasta | Entrada | Saída esperada |
| --- | --- | --- | --- |
| 1 | `01_dados/` | KaggleHub | `dados/divisao.csv` e manifesto de pares |
| 2 | `02_espectro/` | divisão e dataset | `resultados/h1_planura.csv` e figuras de PSD |
| 3 | `03_classicos/` | divisão, dataset e PSD de ajuste | parâmetros e métricas dos clássicos |
| 4 | `04_dncnn/` | divisão, dataset e pesos de origem | curva, pesos locais e métricas da rede |
| 5 | `05_avaliacao/` | métricas das etapas anteriores | tabelas, comparações e figuras sintéticas (H2) |
| 6 | `06_reais/` | `candidatos.csv`, `parametros.json`, `espectros.json`, `resumo.csv` e pesos | `dados/reais/fontes.csv`, `resultados/h3_reais.csv`, `h3_resumo.csv`, `06_execucao.json`, `h3_ranking.png` e `qualitativo_reais.png` |
| 6b | `06_reais/06b_sensibilidade.ipynb` | `fontes.csv`, `candidatos.csv`, `divisao.csv`, dataset (ajuste), `h3_reais.csv`, `parametros.json`, `espectros.json`, `resumo.csv` e `06_execucao.json`; não usa pesos | `resultados/h3_sensibilidade.csv`, `h3_regua.csv`, `06b_execucao.json` e `h3_regua_sensibilidade.png` |
| 7 | `07_benchmark/` | `divisao.csv`, dataset, `parametros.json`, `espectros.json`, `resumo.csv`, `04_execucao.json` e pesos | `resultados/benchmark_tempo.csv`, `benchmark_custo.json`, `07_execucao.json`, `benchmark_pareto.png` e `benchmark_tradeoff.png` |

As pastas numeradas contêm os sete notebooks completos do projeto (etapas 01–05 do checkpoint 2 e etapas 06–07 do checkpoint 3). Execute-os na ordem. Todas as sete etapas foram executadas de cima para baixo e suas saídas foram auditadas com hashes SHA-256. O `06b_sensibilidade.ipynb` é uma análise complementar da etapa 06, feita após os resultados; roda em CPU, sem os pesos da DnCNN. `exploracao/` guarda trabalho anterior e `../checkpoints/` guarda o que foi apresentado.

## Uso no Colab sem montar um projeto inteiro

Abra o `.ipynb` diretamente pelo GitHub no Colab, como já faz. Execute a célula inicial de configuração. O dataset é baixado ou reutilizado pelo KaggleHub na sessão. Para uma etapa que lê um CSV pequeno da anterior, use a cópia versionada em `resultados/` ou faça upload desse arquivo à sessão. Para pesos grandes, use o Google Drive ou outro armazenamento persistente e informe o caminho na célula inicial. Saídas em `/content` desaparecem quando a sessão termina: baixe os arquivos relevantes ou salve em Drive. O notebook deve mostrar claramente o destino usado.

No Jupyter local, abra o mesmo arquivo, selecione o ambiente Python com as dependências e execute de cima para baixo. Use caminhos relativos ao repositório para os artefatos pequenos. Em ambos os ambientes, notebooks não dividem variáveis ou estado de kernel; os contratos são arquivos e colunas documentados nos READMEs das etapas.

Antes de chamar um resultado de final, rode a etapa no protocolo completo, registre amostras, semente, versão do dataset e parâmetros, e confira os CSVs exportados. Resultados de `exploracao/` e `checkpoints/` são históricos.

## Primeiro uso

Publique a estrutura nova no fork antes de abrir os notebooks no Colab: a célula inicial clona `gus-drt/seminario_PDSI` quando não encontra o projeto. Em repositório privado, use um clone autenticado e informe `RAIZ_MANUAL`; não coloque token em célula versionada. No Jupyter, abra o notebook dentro do clone.

Execute 01, salve `dados/divisao.csv` e `resultados/manifesto_pares.csv`. Execute 02 e salve `espectros.json`, `h1_planura.csv`, as figuras e `02_execucao.json`. Execute 03 e salve `parametros.json`, `ajuste_classicos.csv` e `03_execucao.json`. Esses arquivos devem estar presentes no clone usado pela etapa seguinte. Execute 04 em GPU, preserve os pesos fora do Git e publique a curva e `04_execucao.json`. Por fim execute 05. Publique sempre os arquivos de uma execução juntos; não misture CSVs de divisões diferentes.

`LIMITE_POR_FAIXA=None` executa o conjunto completo. Um inteiro faz piloto estratificado; o manifesto registra essa escolha. O teste completo exige etapas de ajuste completas. Em 03, se houver ótimo na borda, amplie a grade e execute novamente ou justifique a escolha na configuração de 05. Em 05, `INCLUIR_AJUSTADA=False` permite comparação parcial explícita enquanto o treino não está pronto.

Na criação, os notebooks foram entregues sem outputs. Desde então, o grupo executou todas as sete etapas (`01_dados` a `07_benchmark`); os registros JSON (`01_execucao.json`–`07_execucao.json`) e CSVs em `resultados/` documentam as execuções com hashes SHA-256.

# 03 — Filtros clássicos e Wiener

## Estado atual — checkpoint 2

Calibração encerrada após três rodadas e justificativa das quatro bordas da faixa 0. A avaliação no teste foi concluída em 05; os registros das rodadas abaixo são históricos.

Veja também o [relatório descritivo para a equipe](../../docs/relatorio_checkpoint2.md).


## Encerramento da calibração para o checkpoint 2

A terceira rodada foi executada e inspecionada. Mediana 11 foi o melhor valor na faixa 3 (13/15 pioraram); mediana 13 foi o melhor na faixa 4 (15 piorou). Os quatro limites restantes estão na faixa 0. A entrada atingiu 26,545 dB, contra 25,509 da média, 25,951 da mediana, 26,492 do passa-baixa e 26,501 do Wiener, nos mesmos 65 pares de ajuste.

Em 22/11/2026, o grupo autorizou encerrar a busca para o checkpoint 2 com uma justificativa específica desses limites. A referência sem filtragem permanece separada; não se substituem automaticamente as saídas dos filtros pela entrada. Os parâmetros são os melhores nas grades investigadas, sem alegação de ótimo global. O registro abaixo das rodadas anteriores é histórico. O notebook 05 foi posteriormente concluído com esses parâmetros congelados; não é necessário repetir 03.

## Histórico — preparação da terceira rodada

O código atual acrescenta kernels 13 e 15 à mediana, nas cinco faixas, mantendo os mesmos 300 pares de ajuste, semente e divisão. As grades dos demais métodos permanecem iguais às da segunda rodada. São agora 42 configurações por faixa, totalizando 210 combinações de faixa/método/parâmetro. A execução desta rodada ainda precisa ser feita e inspecionada; os números da seção seguinte pertencem à segunda rodada.

O notebook também calcula o PSNR médio da entrada granulada em cada faixa e exporta `resultados/ajuste_comparacao_entrada.csv`. Cada linha corresponde ao melhor parâmetro de um método em uma faixa, com colunas `faixa`, `metodo`, `parametro`, `psnr`, `n`, `psnr_granulada` e `ganho_psnr_db`. O ganho é a diferença entre o PSNR médio filtrado e o PSNR médio sem filtragem nos mesmos pares; valores negativos indicam piora. Essa saída permite examinar especialmente a faixa 0 sem consultar o teste.

Execute somente o notebook 03 desde o início, com `LIMITE_POR_FAIXA = None`. Não é necessário repetir 01, 02 ou o treinamento em 04. Preserve as saídas anteriores no histórico do Git: os arquivos de calibração serão sobrescritos e o novo CSV de comparação será criado ou atualizado. Após a execução, inspecione mediana 13/15 e os ganhos da faixa 0 antes de decidir uma justificativa específica para as bordas. Execute 05 somente depois dessa decisão; o bloqueio permanece ativo.

## Histórico — estado após a segunda rodada

A segunda rodada foi executada nos 300 pares de ajuste. O maior PSNR entre os clássicos foi do Wiener nas cinco faixas: 26,50; 24,56; 23,03; 22,33; 21,85 dB. Esses valores são de calibração, não de teste. Na faixa 0, sua vantagem sobre o passa-baixa é apenas 0,009 dB, insuficiente por si só para alegar relevância prática.

Restam seis escolhas na borda: média/mediana com kernel 3, passa-baixa 0,80 e Wiener escala 0,125 na faixa 0; mediana kernel 11 nas faixas 3 e 4. Mediana 9 → 11 melhora 0,032 dB na faixa 3 e 0,223 dB na faixa 4. Recomenda-se testar 13/15 nessas faixas e comparar os filtros da faixa 0 com a entrada sem filtragem antes de encerrar a calibração. Essa checagem ainda não foi executada; o bloqueio do notebook 05 permanece.

Entrada: divisão de `01_dados`, dataset via KaggleHub e PSD estimada somente no ajuste em `02_espectro`. Implementar média, mediana, passa-baixa gaussiano na DFT 2D e Wiener por blocos. Escolher parâmetros pelo PSNR no ajuste, sem consultar o teste.

Saídas previstas: parâmetros por método e faixa, métricas de ajuste e verificações de sanidade. O notebook deve explicitar a grade testada e avisar quando o ótimo cair na borda. O checkpoint 1 em `../../checkpoints/` é histórico exploratório e não substitui este protocolo.

Notebook implementado: `03_filtros_e_wiener.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução desta etapa foi concluída e as saídas verificadas; a interpretação final continua sujeita à revisão humana da equipe.

## Rodadas de calibração

A primeira execução usou 300 pares de ajuste e encontrou vários melhores parâmetros nos limites da grade. São resultados preliminares válidos dentro das configurações testadas; não demonstram que a busca já encontrou os melhores parâmetros possíveis. A decisão de ampliar a busca está registrada em `../../docs/decisoes.md`.

A segunda rodada mantém as mesmas imagens e testa a grade ampliada:

| Método | Configurações |
| --- | --- |
| Média | kernels 3, 5, 7, 9, 11, 13, 15 |
| Mediana | kernels 3, 5, 7, 9, 11 |
| Passa-baixa | 0,02; 0,03; 0,04; 0,05; 0,08; 0,12; 0,16; 0,22; 0,30; 0,45; 0,60; 0,80 ciclos/pixel |
| Wiener | blocos 32/64; escalas 0,125; 0,25; 0,5; 1; 1,5; 2; 3; 4 |

São 40 configurações por faixa. O aumento é da busca de parâmetros, não do número de imagens. Execute novamente o notebook 03 e inspecione os novos ótimos antes de executar 05. Não é necessário repetir 01, 02 ou treinar novamente a DnCNN apenas por essa ampliação.

Uma nova execução sobrescreve `resultados/ajuste_classicos.csv`, `resultados/parametros.json` e `resultados/03_execucao.json`. Preserve a primeira rodada no histórico do Git antes de executar novamente. O JSON registra a grade, a divisão e os ótimos na borda; o CSV registra o PSNR de cada configuração. Até a nova execução, outputs salvos no notebook e artefatos existentes podem corresponder à grade anterior.

Se ainda houver ótimos nos extremos, inspecione a curva e amplie novamente ou registre uma justificativa específica antes do teste. Para média e mediana, kernel 3 no limite inferior merece análise própria: kernel 1 equivale à entrada sem filtragem, já incluída como referência. Não preencha uma justificativa genérica apenas para liberar o notebook 05. Na apresentação parcial, informe a rodada, o tamanho da amostra, a grade e as limitações; conclusões finais dependem da avaliação com parâmetros congelados.

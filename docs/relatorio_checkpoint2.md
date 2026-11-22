# Do checkpoint 1 ao checkpoint 2: execução, resultados e revisão da equipe

Documento de trabalho para leitura e validação pela equipe, preparado em 22/11/2026. Serve de base para os slides; o relatório da disciplina continua sendo o [readme da raiz](../readme.md). A parte experimental sintética foi concluída, mas a aprovação do texto, das figuras e da interpretação cabe à equipe. Os filmes reais ainda não foram avaliados.

## 1. O que tínhamos no checkpoint 1

O grupo havia definido a pergunta de pesquisa, o dataset, os métodos, as métricas e os critérios de H1–H3. A questão central era verificar se a medição do espectro do grão permite construir um filtro clássico competitivo e quanto uma rede treinada em ruído branco melhora depois de ajustada ao grão.

O trabalho executável estava concentrado em notebooks exploratórios, com obtenção do dataset pelo KaggleHub, baselines de filtragem e investigações de espectro/Wiener. As comparações usavam amostras de `train`. Elas permitiam verificar funcionamento e levantar hipóteses, mas não representavam a avaliação final na divisão oficial de teste. Os números históricos não foram transportados como resultados do protocolo atual.

Também havia uma estrutura planejada em scripts Python e configuração YAML que não correspondia ao modo de trabalho real do grupo: Colab e Jupyter, com implementação e análise em `.ipynb`.

## 2. Como o trabalho foi organizado

O código experimental passou a cinco notebooks numerados, cada um executável de cima para baixo. Eles trocam arquivos, sem depender das variáveis em memória de outro kernel.

| Etapa | Papel | Evidências principais |
| --- | --- | --- |
| 01 — Dados | Obter o dataset, selecionar fotografias e separar os conjuntos | `dados/divisao.csv`, `resultados/manifesto_pares.csv`, `01_execucao.json` |
| 02 — Espectro | Medir o resíduo e compará-lo com ruído branco; preparar PSDs | `h1_planura.csv`, `espectros.json`, `02_execucao.json` e figuras |
| 03 — Clássicos | Implementar e calibrar média, mediana, passa-baixa e Wiener | `ajuste_classicos.csv`, `ajuste_comparacao_entrada.csv`, `parametros.json`, `03_execucao.json` |
| 04 — DnCNN | Carregar pesos de origem, ajustar a rede e escolher checkpoint | `dncnn_curva.csv`, `04_execucao.json` e pesos fora do Git |
| 05 — Avaliação | Comparar no teste com parâmetros congelados | `resultados.csv`, `resumo.csv`, `h2_comparacoes.csv`, `05_execucao.json` e figuras |

Os arquivos da tabela, exceto onde indicado, ficam em `resultados/`. O material do checkpoint 1 foi preservado em `checkpoints/checkpoint1/`; os protótipos em `notebooks/exploracao/`; os scripts/configuração antigos em `arquivo/`. READMEs orientam a navegação e `AGENTS.md` reúne as regras de colaboração. O dataset continua vindo do cache do KaggleHub; imagens, vídeos e pesos não são enviados ao Git.

## 3. Protocolo adotado

Foi usada a versão 2 do Neural Film Grain Rendering Dataset, somente com fotografias. Mantivemos o teste oficial e separamos 15% das imagens limpas de `train` para ajuste, com semente 42.

| Conjunto | Imagens limpas | Pares limpo/granulado | Uso |
| --- | ---: | ---: | --- |
| Treino | 85 | 1.700 | Ajustar pesos da DnCNN |
| Ajuste | 15 | 300 | PSDs, parâmetros dos filtros e escolha do checkpoint |
| Teste | 100 | 2.000 | Avaliação após congelar escolhas |

Todas as versões granuladas da mesma imagem limpa ficam no mesmo conjunto. A divisão foi verificada e seus hashes conferem nos registros das cinco etapas. Foram mantidas as cinco faixas de raio e PSNR/SSIM com `data_range=255`. As métricas são calculadas após limitar a saída ao intervalo 0–255.

A entrada granulada aparece como referência. Ela permite verificar se remover grão realmente melhora a aproximação à imagem limpa; uma imagem mais suave não é automaticamente uma restauração melhor.

## 4. O que aconteceu na calibração dos clássicos

A primeira grade produziu vários melhores valores em seus extremos. Isso não invalidava as medições: indicava que o melhor resultado entre as opções testadas poderia melhorar com outra configuração.

Na segunda rodada, aumentamos os tamanhos de janela e ampliamos a busca do passa-baixa e da escala do Wiener. A amostra permaneceu igual, com 300 pares de ajuste. Na terceira, acrescentamos mediana 13/15 e medimos explicitamente os ganhos sobre a entrada. O melhor kernel da mediana ficou em 11 na faixa 3 e 13 na faixa 4; as opções maiores já reduziram o PSNR.

Restaram quatro escolhas nos limites, todas na faixa 0. No ajuste, a entrada atingiu 26,545 dB; média, mediana, passa-baixa e Wiener atingiram 25,509; 25,951; 26,492 e 26,501 dB. A busca favorecia filtros fracos, próximos de preservar a entrada.

O grupo aprovou encerrar a busca para o checkpoint 2. Kernel 3 é a menor janela ímpar não trivial; kernel 1 equivale à referência sem filtragem. Para passa-baixa e Wiener, a busca permaneceu finita e essa limitação foi declarada. Não alegamos ótimo global. A justificativa foi registrada antes da avaliação e vinculada ao hash dos parâmetros. Mantivemos cada filtro com sua saída própria, sem trocar automaticamente pela entrada na faixa 0.

Essa sequência explica o erro de bordas que apareceu em 05: era uma proteção deliberada, resolvida após inspeção e decisão explícita, não uma falha no cálculo das métricas.

## 5. Treinamento e infraestrutura da DnCNN

A rede partiu dos pesos pré-treinados em ruído branco e foi ajustada com recortes 64×64, giros/espelhamentos, MSE, Adam, taxa de aprendizado 1e-4 e lote 64. Foram executados 2.000 passos, com validação a cada 100. São passos com amostragem aleatória, não épocas completas do dataset.

No ambiente inicial, o PyTorch era de CPU. Foi preparado um ambiente separado para DirectML no Windows, compatível com a Radeon RX 7600. A seleção compartilhada também admite CUDA no Colab e CPU. O teste de cálculo, gradientes e atualização passou, e a execução real foi registrada como `privateuseone:0`. Há operação do Adam com fallback para CPU; não se deve interpretar o backend como execução integral de todas as operações na GPU.

O PSNR médio de ajuste passou de 20,321 dB na pré-treinada para 25,328 dB no melhor checkpoint, passo 1.700. O passo 2.000 terminou em 25,122 dB; por isso foram preservados os melhores pesos, não simplesmente os últimos. O treinamento levou 1.261,46 s e a validação 319,66 s, aproximadamente 26,4 minutos somados, sem incluir toda a preparação do ambiente. Os pesos conferem com o hash registrado e permanecem fora do Git.

## 6. Resultados no checkpoint 2

### H1 — O grão tem espectro não plano que muda com o raio?

No ajuste, a planura do grão foi 0,719; 0,389; 0,299; 0,224 e 0,174, sempre menor que o controle branco, próximo de 1. A meia potência caiu de 0,3594 para 0,1563 ciclos/pixel entre as faixas extremas: redução de 56,52%, superior aos 10% exigidos. Os critérios de H1 foram satisfeitos. As faixas 1–3 têm a mesma meia potência na resolução usada; não afirmamos queda estrita em toda transição.

![Perfis radiais no ajuste](../resultados/figuras/h1_perfis.png)

### H2 — Como clássicos e redes se comportaram no teste?

A avaliação concluída em 22/11/2026 gerou 14.000 registros: sete casos nos mesmos 2.000 pares. Foram verificadas cobertura, ausência de duplicações por par/método, métricas finitas e concordância do resumo com os dados individuais.

PSNR médio no teste, em dB:

| Faixa | Entrada | Média | Mediana | Passa-baixa | Wiener | DnCNN pré | DnCNN ajustada |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 26,948 | 25,936 | 26,428 | 26,903 | 26,906 | 26,946 | 28,877 |
| 1 | 22,558 | 23,581 | 23,840 | 23,740 | 23,964 | 22,570 | 25,977 |
| 2 | 19,597 | 22,185 | 22,265 | 22,356 | 22,544 | 19,615 | 24,353 |
| 3 | 17,402 | 21,718 | 21,577 | 21,777 | 22,125 | 17,419 | 23,657 |
| 4 | 15,697 | 20,950 | 20,582 | 21,138 | 21,339 | 15,711 | 22,840 |

Wiener foi o melhor clássico nas cinco faixas. A pré-treinada perdeu para ele em quatro, cumprindo a primeira condição de H2. Na faixa 0, ficou apenas 0,040 dB acima dele, com Wilcoxon pareado p = 3,62 × 10⁻¹³, mas praticamente igual à entrada. Significância estatística nessa comparação não significa uma diferença perceptualmente importante.

A ajustada superou todos os clássicos nas cinco faixas. Os ganhos sobre Wiener foram 1,971; 2,012; 1,809; 1,532 e 1,501 dB, sempre superiores a 0,5 dB. A segunda condição também foi satisfeita. Portanto, H2 satisfaz os critérios predefinidos neste protocolo sintético.

| Caso | PSNR global (dB) | SSIM global | Tempo médio (ms/imagem) |
| --- | ---: | ---: | ---: |
| Entrada | 20,526 | 0,4186 | 0,06 |
| Média | 22,923 | 0,5390 | 1,14 |
| Mediana | 22,990 | 0,5363 | 120,60 |
| Passa-baixa | 23,244 | 0,5629 | 22,56 |
| Wiener | 23,434 | 0,5667 | 54,85 |
| DnCNN pré | 20,537 | 0,4192 | 20,22 |
| DnCNN ajustada | 25,200 | 0,6662 | 18,37 |

As médias globais são sobre os pares, não uma média simples das cinco faixas. A ajustada ganhou 4,674 dB sobre a entrada e 1,766 dB sobre Wiener. A pré-treinada mudou pouco em PSNR e SSIM; o ajuste ao grão foi determinante neste experimento.

![PSNR no teste por faixa](../resultados/figuras/h2_psnr.png)

![Curva de validação da DnCNN](../resultados/figuras/dncnn_curva.png)

### Inspeção qualitativa

Os painéis abaixo usam recortes fixos dos primeiros pares das faixas extremas, sem seleção pelo maior ganho. A linha inferior mostra erro absoluto na mesma escala 0–50. Na faixa alta, a pré-treinada preserva muito grão; os métodos que o reduzem também perdem texturas. Mesmo o maior PSNR não implica recuperação perfeita dos detalhes. A equipe deve inspecionar as figuras em resolução adequada antes de escolher exemplos para slides.

![Faixa 0: recortes e erro](../resultados/figuras/qualitativo_0.png)

![Faixa 4: recortes e erro](../resultados/figuras/qualitativo_4.png)

## 7. Limites e pontos para a validação humana

- **Escopo:** o teste contém fotografias com grão renderizado. H1/H2 satisfeitas não demonstram generalização a filmes reais. H3, seus rankings e Spearman ainda não foram avaliados. O checkpoint é parcial em relação ao projeto completo, embora a avaliação sintética esteja concluída.
- **Dependência das observações:** versões granuladas compartilham a mesma imagem limpa. A divisão por imagem impede vazamento, mas não torna todos os pares independentes. Os p-valores do Wilcoxon por par, sem correção das múltiplas comparações, devem ser comunicados com essa limitação; não são a única sustentação do resultado. As vantagens da ajustada excederam o limiar de 0,5 dB em todas as faixas.
- **Busca finita:** os clássicos foram ajustados nas grades documentadas e o Wiener recebeu a faixa correta do dataset. Não afirmar que são ótimos globais ou que o procedimento já funciona sem conhecer o nível do grão.
- **Tempo:** clássicos em CPU e redes via DirectML não constituem comparação controlada de eficiência algorítmica. Há custos de transferência, fallback e ausência de benchmark repetido com aquecimento. Os tempos não incluem leitura de arquivos ou métricas. O tempo da entrada representa apenas o caminho sem filtragem.
- **Rastreabilidade:** conferir as tabelas com os CSVs, os números de pares, a semente, os registros das rodadas e os pesos. Preservar os resultados anteriores no histórico, sem recalibrar depois de observar o teste.
- **Qualidade visual:** discutir preservação de textura e artefatos além do PSNR/SSIM. Confirmar se os recortes escolhidos explicam as conclusões e se são legíveis nos slides.

Os valores e critérios acima foram checados computacionalmente; isso não substitui a revisão científica da equipe. Nenhuma alteração de hipótese ou método foi feita para acomodar resultados do teste.

## 8. Como comunicar nos slides

Uma sequência possível, a ser adaptada pela equipe ao tempo disponível:

1. Retomar a pergunta: o espectro do grão ajuda os clássicos e uma rede de ruído branco generaliza?
2. Mostrar a passagem da exploração do checkpoint 1 para a divisão reproduzível e a separação treino/ajuste/teste.
3. Apresentar a PSD e o resultado de H1, conectando o espectro à motivação do Wiener.
4. Explicar brevemente as três rodadas e por que manter a entrada como referência foi importante.
5. Mostrar a curva de ajuste da DnCNN e a escolha do melhor checkpoint.
6. Mostrar PSNR por faixa, SSIM agregado e um painel qualitativo; comunicar H2 conforme os critérios.
7. Encerrar com limitações e próximos passos: filmes reais/H3, revisão final do relatório e entrega.

Formulação sugerida para a mensagem principal:

> No dataset sintético, o grão apresentou espectro não plano e mudança entre as faixas extremas. Wiener foi o melhor clássico dentro das configurações investigadas. A DnCNN pré-treinada ficou abaixo dele em quatro faixas, enquanto o ajuste ao grão fez a mesma arquitetura superar os clássicos nas cinco. A rede ajustada atingiu 25,200 dB no teste; ainda verificaremos se o ranking se mantém nos filmes reais.

Evitar afirmações como “funciona em filmes reais”, “a rede é sempre mais rápida”, “o grão foi completamente removido” ou “encontramos o melhor filtro possível”. Não apresentar os valores de validação como resultados de teste.

## 9. O que falta para fechar a entrega

A equipe deve validar este documento, o relatório da raiz e as figuras; produzir os slides e inserir o link correspondente no relatório; revisar o conjunto de arquivos antes do commit/push e decidir sobre o PR com as colegas. A antiga ideia de excluir a execução 04 foi revista: código portátil e outputs verificados podem ser versionados; ambientes virtuais, dados grandes e pesos continuam fora do Git. Para a etapa seguinte, falta implementar e avaliar os filmes reais e responder H3.

Fontes para conferência: [relatório da disciplina](../readme.md), [decisões](decisoes.md), [plano](plano.md), [guia de resultados](../resultados/README.md), [métricas individuais](../resultados/resultados.csv), [resumo por faixa](../resultados/resumo.csv) e [comparações de H2](../resultados/h2_comparacoes.csv).

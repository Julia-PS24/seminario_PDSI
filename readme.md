# INF0413 - Seminário

## Remoção de granulação de filme: filtros clássicos vs. redes neurais

## Equipe:

- 202504015 - Júlia Pereira Souza
- 202504003 - Gustavo Duarte
- 202503992 - Ana Lowe
- 202505970 - Jamily Vieira Gonçalves

## Apresentações

1. [Checkpoint 1 (13/11/2026): Introdução e Metodologia](https://docs.google.com/presentation/d/1o8EEpkREUcDGYooZVqyNC6JLwPFGbFePJ8e0hOuDSao/edit?usp=sharing)
2. [checkpoint 2 (27/11/2026)](https://www.canva.com/design/DAHb43fGm2I/rS0DiIAM8ZbpI6KzCcH7Bg/edit)
3. [checkpoint 3 (04/12/2026): Resultados](https://canva.link/d1enl86scioxukz)

## Resumo

A granulação de filme é a textura aleatória deixada pelos cristais de prata da película e está presente nos filmes analógicos digitalizados. Removê-la é útil, por exemplo, antes da compressão de vídeo, já que o grão é caro de codificar e pode ser ressintetizado no decodificador. Diferente do ruído branco usado na maioria dos estudos de remoção de ruído, o grão é espacialmente correlacionado e depende da intensidade da imagem.

Medimos o espectro de potência do grão com a DFT 2D, por faixa de raio, no Neural Film Grain Rendering Dataset, que traz pares limpo/granulado em tons de cinza. Comparamos filtros clássicos (média, mediana, passa-baixa gaussiano e um filtro de Wiener desenhado com o espectro medido) com a rede DnCNN, antes e depois de ajustá-la ao grão. A avaliação usa PSNR, SSIM e tempo no dataset, e métricas sem referência em quadros reais de filmes em domínio público do Prelinger Archives.

Na avaliação do checkpoint 2, o espectro do grão satisfez os critérios de ruído colorido e mudança com o raio, e a DnCNN pré-treinada perdeu para o melhor clássico em quatro das cinco faixas. Após o ajuste, a rede superou os clássicos nas cinco faixas, atingindo PSNR médio de 25,200 dB nos 2.000 pares de teste, contra 23,434 dB do Wiener. A verificação do ranking em quadros reais permanece pendente.

Com isso, o trabalho busca indicar quando um filtro clássico desenhado a partir do espectro do grão basta e quando uma rede neural compensa o custo de treinar.

## Introdução

### Motivação

Remover ruído é um dos problemas centrais do processamento digital de imagens. A abordagem clássica usa filtros no domínio espacial e no domínio da frequência (GONZALEZ; WOODS, 2018). Redes convolucionais trouxeram outra abordagem, em geral treinada com ruído branco gaussiano (ZHANG et al., 2017), um modelo conveniente que nem sempre descreve o ruído encontrado na prática.

A granulação de filme é um caso em que esse modelo não se aplica diretamente. O grão vem dos cristais de prata da película e aparece em filmes analógicos digitalizados, como os de cinema, televisão e arquivos históricos. O modelo físico de Newson, Delon e Galerne (2017) trata o grão como um processo estocástico booleano, o que explica por que ele é espacialmente correlacionado e depende da intensidade da imagem.

O problema também tem uso prático. O grão é caro de comprimir, e o codec AV1 permite modelá-lo em relação ao sinal sem grão, transmitir apenas os parâmetros do modelo e sintetizá-lo no decodificador (NORKIN; BIRKBECK, 2018). Para isso, é preciso separar o grão da imagem.

Esse cenário reúne duas perguntas. A primeira é de processamento de sinais: como o grão tem um espectro de potência que pode ser medido com a DFT 2D, é possível desenhar um filtro de Wiener sob medida e explicar, com a teoria da disciplina, por que um método funciona ou falha. A segunda é de aprendizado de máquina: uma rede treinada em ruído branco generaliza para um ruído colorido, e quanto o ajuste fino ajuda?

### Revisão bibliográfica

**Modelo físico do grão.** Newson, Delon e Galerne (2017) propõem um modelo estocástico baseado no modelo booleano da geometria estocástica e um algoritmo de renderização independente de resolução. Newson et al. (2017) descrevem e disponibilizam implementações desse algoritmo, o que serve de plano B para gerar dados neste trabalho.

**Dados de granulação.** Lesné et al. (2025) usam esse modelo físico para gerar o dataset adotado aqui, com grãos em 32 raios, ao propor uma rede leve para renderizar grão a baixo custo computacional.

**Remoção de grão com redes.** Ameur et al. (2023) propõem um modelo de remoção de grão com arquitetura codificador-decodificador e um modelo de síntese baseado em redes adversárias condicionais, e criam o FilmGrain Dataset. Avaliam a remoção com o nível de grão conhecido e desconhecido, situação que também discutimos na escolha do espectro usado no filtro de Wiener.

**Rede usada.** Zhang et al. (2017) introduzem a DnCNN, que aprende o resíduo (o ruído) em vez da imagem limpa e trata ruído gaussiano de nível desconhecido. É a rede usada aqui, tanto com pesos treinados em ruído branco quanto ajustada ao grão.

**Codificação de vídeo.** Norkin e Birkbeck (2018) descrevem a modelagem e a síntese de grão no AV1, que dão a motivação prática para separar o grão da imagem.

**Filmes antigos reais.** Wan et al. (2022) restauram filmes antigos degradados com uma rede recorrente baseada em transformer. Filmes reais não têm uma versão limpa para comparação, limitação que também afeta a nossa validação e leva ao uso de métricas sem referência.

**Fundamentos.** Gonzalez e Woods (2018) são a base dos filtros espaciais, dos filtros na frequência e do filtro de Wiener. Welch (1967) define o método de estimativa do espectro de potência por média de periodogramas modificados, usado para medir o espectro do grão. Wang et al. (2004) definem o SSIM, uma das métricas de qualidade adotadas.

### Objetivos

**Objetivo geral:** entender e aplicar a análise espectral do grão de filme para determinar quando um filtro clássico desenhado a partir desse espectro basta e quando uma rede neural compensa o custo de treinar.

**Objetivos específicos:**

1. Medir o espectro de potência do grão por faixa de raio e compará-lo ao de um ruído branco.
2. Implementar e ajustar filtros clássicos espaciais e na DFT 2D, incluindo um filtro de Wiener com o espectro medido.
3. Comparar esses filtros com a DnCNN pré-treinada em ruído branco e com a DnCNN ajustada ao grão.
4. Verificar se as conclusões obtidas com grão sintético valem em quadros reais de filmes antigos.

**Hipóteses**, definidas antes dos resultados:

| Hipótese | Enunciado | Confirma se… |
| --- | --- | --- |
| H1 | O grão é ruído colorido, e seu espectro muda com o raio do grão | A planura espectral do grão é menor que a do controle em todas as faixas, e a frequência de meia potência do perfil radial cai pelo menos 10% da faixa 0 para a faixa 4 |
| H2 | Uma rede treinada em ruído branco perde para o melhor clássico; ajustada ao grão, vence todos | Pelo PSNR médio de cada faixa: DnCNN pré-treinada abaixo do melhor clássico em ≥ 3 das 5 faixas, e DnCNN ajustada acima de todos os clássicos nas 5. Uma diferença menor que 0,5 dB só conta se o teste de Wilcoxon pareado der p < 0,05. O SSIM é apresentado como complemento |
| H3 | O ranking do dataset vale nos filmes reais | O ranking dos 6 métodos nos quadros reais, pela média das posições em ruído residual e nitidez, tem correlação de Spearman ≥ 0,8 com o ranking por PSNR médio no teste do dataset |

Um resultado que refuta uma hipótese é um resultado válido e será apresentado como tal.

## Metodologia

### Conjunto de dados (*Dataset*)

Os dados **não foram coletados pela equipe**. Todos vêm da literatura ou de acervos públicos.

**Neural Film Grain Rendering Dataset (principal).** Publicado por Lesné et al. (2025) e disponível no Kaggle ([`gwilhermlsn/neuralfilmgrainrendering`](https://www.kaggle.com/datasets/gwilhermlsn/neuralfilmgrainrendering)), com download compactado de cerca de 2,2 GB e licença CC BY-NC 4.0.

- O dataset já vem dividido em treino e teste. Cada conjunto tem 200 imagens limpas com 20 versões granuladas cada, ou seja, 4.000 pares. As pastas de imagens limpas têm outras 200 imagens sem versão granulada, que não usamos.
- Em cada conjunto, 100 imagens limpas são fotografias (481×321 ou 321×481) e 100 são sintéticas (512×512, com formas geométricas e gradientes).
- Todos os arquivos são PNG de 8 bits. As limpas estão em tons de cinza, e as granuladas estão em RGB com os três canais iguais, dos quais usamos um.
- O raio do grão de cada versão é sorteado entre 32 valores igualmente espaçados de 0,025 a 0,8, com o modelo físico de Newson, Delon e Galerne (2017).
- Cada pasta de imagens granuladas tem um arquivo `hyperparameters.json` com a imagem de origem, a semente e o raio.
- Os 32 raios são agrupados em 5 faixas de largura igual, que fazem o papel de níveis de intensidade do grão:

| Faixa | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Raio | 0,025–0,18 | 0,18–0,335 | 0,335–0,49 | 0,49–0,645 | 0,645–0,8 |

**Divisão.** Usamos a divisão oficial do dataset: a pasta `test` é o nosso conjunto de teste, e 15% das imagens limpas de `train` formam o conjunto de ajuste. Com só as fotografias (ver Imagens usadas, abaixo), ficam 85 imagens limpas no treino (1.700 pares), 15 no ajuste (300 pares) e 100 no teste (2.000 pares). A separação é **por imagem limpa**, para que as 20 versões granuladas de uma imagem fiquem no mesmo conjunto e não haja vazamento. A semente é fixa (42). Os nomes de arquivo se repetem entre `train` e `test` sem serem a mesma imagem, então cada imagem é identificada pelo conjunto e pelo nome. Entre as fotografias não há repetição entre treino e teste. Entre as sintéticas, uma imagem aparece idêntica nos dois conjuntos, o que precisará ser corrigido se elas forem usadas.

**Quadros reais (validação, sem gabarito).** Três filmes em preto e branco, em película e marcados como domínio público no [Internet Archive](https://archive.org): *Bronenosets Potyomkin* (URSS, 1925), *The Phantom of the Opera* (EUA, 1925) e *Trader Thorne* (EUA, ca. 1956, coleção [Prelinger Archives](https://archive.org/details/prelinger)). Usamos o arquivo de maior qualidade de cada item, porque a compressão forte apaga o grão. Em vez de baixar os filmes inteiros, cortamos 5 trechos de 20 s de cada um, em 15%, 30%, 50%, 70% e 85% da duração, sem recodificar (`ffmpeg -c copy`), e extraímos cerca de 20 quadros por filme. Os arquivos têm resolução baixa (de 368×480 a 640×384), então os recortes são de 256×256. O grão é nítido no Potemkin e mais fraco nos outros dois: o Phantom parece digitalizado de VHS e o Trader Thorne é entrelaçado, o que será discutido como limitação da validação.

**FilmGrain Dataset (opcional).** Dataset de Ameur et al. (2023), propriedade da InterDigital, com acesso por pedido. Se chegar a tempo, será um teste extra de generalização.

**Análise Exploratória de Dados (AED).** O arquivo baixado tem 8.800 imagens PNG e 2 arquivos de rótulos, com MD5 igual ao publicado no Kaggle. Os raios se distribuem assim entre as 4.000 imagens granuladas de cada conjunto:

| Faixa | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Treino | 891 | 735 | 714 | 803 | 857 |
| Teste | 911 | 791 | 708 | 749 | 841 |
| Treino, só fotografias | 443 | 362 | 365 | 402 | 428 |
| Teste, só fotografias | 431 | 400 | 357 | 394 | 418 |

Medimos o resíduo (granulada − limpa) somente no conjunto de treino, para não observar o teste antes da avaliação. Os valores são médias por imagem, na escala de 0 a 255:

| Faixa | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Desvio do resíduo, fotografias | 11,31 | 18,41 | 26,78 | 34,26 | 41,83 |
| Desvio do resíduo, sintéticas | 7,64 | 15,25 | 22,98 | 29,71 | 37,18 |
| PSNR da granulada, fotografias (dB) | 27,48 | 22,93 | 19,62 | 17,48 | 15,73 |
| PSNR da granulada, sintéticas (dB) | 30,87 | 24,63 | 20,99 | 18,78 | 16,81 |

A média do resíduo fica próxima de zero (de +0,04 a +0,18). O desvio cresce com o raio e é maior nas fotografias. Nas fotografias, ele vai de 11 a 42, dentro da faixa de σ de 0 a 55 em que a DnCNN pré-treinada foi treinada. A análise espectral da H1 e o desvio do resíduo em função da intensidade da imagem limpa completam a descrição do grão.

**Imagens usadas.** Nesta etapa, ajustes e avaliação usam só as fotografias, que se parecem mais com os quadros de filmes reais usados na H3. As imagens sintéticas têm formas geométricas e gradientes, em que filtros que suavizam tendem a ir bem, o que poderia distorcer a comparação. O uso do dataset completo será avaliado na próxima etapa.

### Modelos

**Filtros clássicos**, com parâmetros escolhidos por faixa no conjunto de ajuste:

| Método | O que faz | Parâmetros testados |
| --- | --- | --- |
| Média | Convolução 2D com kernel k×k de valores iguais | k ∈ {3, 5, 7, 9} |
| Mediana | Mediana da vizinhança k×k (não linear) | k ∈ {3, 5, 7} |
| Passa-baixa gaussiano | Multiplica a DFT 2D por uma gaussiana | d0 de 0,05 a 0,45 ciclos/pixel |
| Wiener em frequência | Multiplica a DFT de cada bloco por $H = S_x / (S_x + S_n)$ | Bloco de 32 ou 64 pixels; escala de $S_n$ de 0,5 a 2,0 |

**Filtro de Wiener com espectro medido.** No conjunto de ajuste, para cada faixa de raio, estimamos o espectro de potência do grão $S_n(u,v)$ pelo método de Welch (WELCH, 1967), usando blocos com janela de Hann do resíduo (granulada − limpa). Estimamos da mesma forma o espectro do sinal limpo $S_x(u,v)$. Cada imagem é filtrada em blocos com sobreposição de 50% e janela de Hann, e os blocos são somados de volta com normalização pela soma das janelas. O raio é conhecido no dataset, então usamos o espectro da faixa correta. Na prática a faixa precisaria ser estimada, e essa limitação será discutida.

**Redes neurais.**

- **DnCNN pré-treinada (cega):** pesos `dncnn_gray_blind.pth` do repositório [KAIR](https://github.com/cszn/KAIR), treinados em ruído gaussiano branco com σ entre 0 e 55. A arquitetura tem 20 convoluções 3×3, 64 canais, ReLU e aprendizado residual (ZHANG et al., 2017).
- **DnCNN ajustada:** parte dos mesmos pesos e é treinada no conjunto de treino com recortes aleatórios 64×64 de todas as faixas misturadas, perda MSE, Adam com taxa 1e-4 e lote 64. O orçamento é de até 1 hora de GPU, e o melhor ponto é escolhido pelo PSNR no conjunto de ajuste.

**Tecnologias e infraestrutura.** Python 3.10+, NumPy, SciPy, scikit-image, pandas, matplotlib, PyYAML e PyTorch. `ffmpeg` para extrair quadros. Filtros e avaliação rodam em CPU local, e o ajuste fino roda em GPU do Google Colab.

Para reproduzir, a partir da raiz do repositório:

```bash
pip install -r requirements.txt
mkdir -p pesos
curl -L -o pesos/dncnn_gray_blind.pth https://github.com/cszn/KAIR/releases/download/v1.0/dncnn_gray_blind.pth
python src/filtros.py      # autoteste dos filtros
python src/dncnn.py        # autoteste da DnCNN
```

### Métricas

| Onde | Métrica | Para quê |
| --- | --- | --- |
| Dataset (ajuste) | Espectro de potência 2D, perfil radial e planura espectral, comparados a um ruído gaussiano branco processado igual | Natureza do grão (H1) |
| Dataset (teste) | PSNR e SSIM (WANG et al., 2004) por imagem, com `data_range=255` | Qualidade com gabarito (H2) |
| Dataset (teste) | Ganho de PSNR sobre a imagem granulada | Comparar faixas diferentes |
| Dataset (teste) | Tempo por imagem | Custo |
| Quadros reais | Ruído residual estimado em regiões planas | Quanto grão sobrou (H3) |
| Quadros reais | Variância do laplaciano em regiões de borda | Quanto detalhe se perdeu (H3) |
| Todos | Recortes com zoom e mapas de erro | Análise qualitativa |

- **Planura espectral:** $SF = \exp(\overline{\ln P}) / \overline{P}$, calculada sobre o espectro médio. Vale perto de 1 para ruído branco e cai quando a energia se concentra em algumas frequências.
- **Frequência de meia potência:** a menor frequência, a partir do pico do perfil radial, em que o perfil cai abaixo da metade do valor do pico, sem contar a frequência zero. Grãos maiores concentram energia em frequências mais baixas, então essa frequência deve cair com o raio.
- **Ranking nos quadros reais (H3):** cada um dos 6 métodos recebe uma posição pelo ruído residual (menor é melhor) e outra pela nitidez (maior é melhor). O ranking final é a ordem da média dessas duas posições, o que impede que um método vença só por suavizar demais ou por deixar grão.
- **Estatística:** média e desvio padrão por método e faixa, e teste pareado de Wilcoxon (α = 0,05) entre o melhor clássico e cada rede quando a diferença de médias for menor que 0,5 dB.
- **Justiça da comparação:** parâmetros dos clássicos, espectros do Wiener e escolha do ponto da rede usam só o conjunto de ajuste. O conjunto de teste é usado apenas na avaliação final.

### Fluxograma

![Fluxograma das fases do projeto](resultados/figuras/fluxograma.png)

O cronograma e as tarefas de cada semana estão em [`docs/plano.md`](docs/plano.md), e a proposta completa está em [`docs/proposta.md`](docs/proposta.md).

## Resultados

Os resultados do checkpoint 2 abrangem fotografias do dataset sintético: 1.700 pares no treino, 300 no ajuste e 2.000 no teste, separados por imagem limpa. A avaliação completa dos sete casos (entrada e seis métodos) gerou 14.000 registros, sem pares ausentes ou duplicados. Os números abaixo vêm de `resultados/resultados.csv`, `resumo.csv`, `h1_planura.csv`, `h2_comparacoes.csv` e dos registros de execução 01–05. A validação em filmes reais permanece pendente.

A calibração dos clássicos passou por três rodadas no mesmo conjunto de ajuste. Na última, a mediana incluiu kernels 13 e 15, com ótimos em 11 e 13 nas faixas 3 e 4. Restaram limites apenas na faixa 0: média/mediana com kernel 3, passa-baixa com 0,80 ciclos/pixel e Wiener com bloco 32/escala 0,125. Todos ficaram abaixo da entrada nessa faixa no ajuste. A busca foi encerrada com justificativa registrada antes da avaliação no teste; os parâmetros são os melhores nas grades investigadas, sem alegação de ótimo global. A entrada sem filtragem foi mantida como referência separada. As grades efetivamente executadas estão em `resultados/03_execucao.json`.

A DnCNN foi ajustada durante 2.000 passos de 64 recortes. O melhor ponto foi o passo 1.700, com PSNR de ajuste de 25,33 dB, contra 20,32 dB da pré-treinada. O treinamento levou 1.261,46 s e a validação 319,66 s, via DirectML. A escolha do ponto não usou o teste.

### Gráficos

![Perfis radiais do grão e do controle branco no ajuste](resultados/figuras/h1_perfis.png)

Os mapas de PSD por faixa estão em `resultados/figuras/h1_psd_0.png` a `h1_psd_4.png`. A planura diminui com a faixa de raio, enquanto o controle branco permanece próximo de 1.

![PSNR médio por método e faixa no teste](resultados/figuras/h2_psnr.png)

![PSNR de ajuste durante o treinamento da DnCNN](resultados/figuras/dncnn_curva.png)

### Tabelas

Análise espectral no conjunto de ajuste:

| Faixa | Pares | Planura do grão | Planura do controle | Meia potência (ciclos/pixel) |
| --- | ---: | ---: | ---: | ---: |
| 0 | 65 | 0,7190 | 0,9999 | 0,3594 |
| 1 | 49 | 0,3888 | 0,9999 | 0,1719 |
| 2 | 56 | 0,2990 | 0,9999 | 0,1719 |
| 3 | 60 | 0,2241 | 0,9999 | 0,1719 |
| 4 | 70 | 0,1743 | 0,9999 | 0,1563 |

A planura foi menor que a do controle nas cinco faixas e a frequência de meia potência caiu 56,52% entre as faixas 0 e 4, satisfazendo os critérios de H1 no ajuste.

PSNR médio no teste (dB):

| Faixa | Granulada | Média | Mediana | Passa-baixa | Wiener | DnCNN pré | DnCNN ajustada |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 26,948 | 25,936 | 26,428 | 26,903 | 26,906 | 26,946 | 28,877 |
| 1 | 22,558 | 23,581 | 23,840 | 23,740 | 23,964 | 22,570 | 25,977 |
| 2 | 19,597 | 22,185 | 22,265 | 22,356 | 22,544 | 19,615 | 24,353 |
| 3 | 17,402 | 21,718 | 21,577 | 21,777 | 22,125 | 17,419 | 23,657 |
| 4 | 15,697 | 20,950 | 20,582 | 21,138 | 21,339 | 15,711 | 22,840 |

Resumo global sobre os 2.000 pares de teste. O desvio padrão descreve a dispersão entre pares; não é intervalo de confiança. As médias globais ponderam as faixas por seus números de pares (431, 400, 357, 394 e 418).

| Caso | PSNR médio ± desvio (dB) | SSIM médio | Tempo médio (ms/imagem) |
| --- | ---: | ---: | ---: |
| Granulada | 20,526 ± 4,313 | 0,4186 | 0,06 |
| Média | 22,923 ± 2,807 | 0,5390 | 1,14 |
| Mediana | 22,990 ± 2,965 | 0,5363 | 120,60 |
| Passa-baixa | 23,244 ± 2,934 | 0,5629 | 22,56 |
| Wiener | 23,434 ± 2,897 | 0,5667 | 54,85 |
| DnCNN pré-treinada | 20,537 ± 4,308 | 0,4192 | 20,22 |
| DnCNN ajustada | 25,200 ± 3,080 | 0,6662 | 18,37 |

Os clássicos foram executados em CPU e as redes via DirectML na Radeon RX 7600. Os tempos são observações dessa execução e incluem transferência de entrada/saída das redes; não incluem leitura dos arquivos nem o cálculo das métricas. A referência granulada não executa filtragem, portanto seu tempo não mede um algoritmo de restauração. Médias e desvios de PSNR, SSIM e tempo por faixa estão em `resultados/resumo.csv`.

Wiener foi o melhor clássico por PSNR nas cinco faixas. A pré-treinada ficou abaixo dele em quatro, cumprindo a primeira condição de H2. Na faixa 0, ficou 0,040 dB acima, com Wilcoxon pareado p = 3,62 × 10⁻¹³, mas permaneceu praticamente igual à entrada. A ajustada superou todos os clássicos nas cinco faixas; seus ganhos sobre Wiener foram 1,971; 2,012; 1,809; 1,532 e 1,501 dB. Todos excedem 0,5 dB. Assim, H2 satisfaz os critérios definidos para esse teste sintético. No agregado, a ajustada ganhou 4,674 dB sobre a entrada e 1,766 dB sobre Wiener.

O ranking nos filmes reais e a correlação de Spearman ainda não foram calculados; H3 permanece pendente.

### Multimídia

Os painéis mostram recortes fixos de 128×128 pixels do primeiro par de teste em cada faixa extrema, com as saídas acima e mapas de erro absoluto abaixo, em escala comum de 0 a 50. Os exemplos não foram escolhidos pelo maior ganho e não substituem as métricas do conjunto completo.

![Recorte e mapas de erro na faixa 0](resultados/figuras/qualitativo_0.png)

![Recorte e mapas de erro na faixa 4](resultados/figuras/qualitativo_4.png)

Na faixa 4, a pré-treinada mantém grande parte do grão e os métodos que o removem também suavizam texturas. Mesmo a ajustada, com maior PSNR médio, não recupera todos os detalhes da imagem limpa. A comparação em quadros reais será acrescentada após a etapa de H3.

## Discussão

Os espectros medidos são compatíveis com a motivação baseada no modelo de grão de Newson, Delon e Galerne (2017): o controle branco não reproduz a distribuição de energia observada no resíduo. H1 foi satisfeita pela regra definida, embora a meia potência não caia estritamente a cada faixa: as faixas 1–3 têm o mesmo valor na resolução espectral usada.

O Wiener superou os demais clássicos nas cinco faixas, indicando utilidade da PSD medida no ajuste. Na faixa 0, entretanto, todos os clássicos ficaram abaixo da entrada no teste. A suavização pode custar mais detalhe do que o ganho obtido com a redução do grão. Esse resultado sustenta apresentar a entrada como referência, inclusive quando não filtrar é melhor que os filtros investigados. O Wiener usa a faixa correta conhecida e estatísticas de ajuste; sua aplicação cega em filmes reais continua sendo uma limitação.

A DnCNN pré-treinada ficou praticamente igual à entrada em PSNR e SSIM globais. Após ajuste ao dataset, houve melhoria nas cinco faixas e no SSIM agregado, compatível com o descompasso entre o ruído branco de treinamento e o grão estudado. Essa comparação com a mesma arquitetura apoia a utilidade do ajuste, mas não estabelece superioridade sobre outros modelos da literatura nem permite atribuir toda a diferença exclusivamente à correlação espectral do ruído.

O custo de ajuste foi de cerca de 21 minutos de treinamento e 5,3 minutos de validação. A inferência da ajustada levou em média 18,37 ms nesta execução. Não se deve concluir que redes são intrinsecamente mais rápidas que os clássicos: os dispositivos e backends diferem, há operações DirectML com execução em CPU e não foi realizado benchmark controlado com repetição e aquecimento.

As 20 versões granuladas de uma mesma imagem compartilham conteúdo. A divisão por imagem evita vazamento, mas não torna os 2.000 pares estatisticamente independentes. O Wilcoxon foi aplicado por par, conforme o protocolo; seus valores de p devem ser interpretados com essa dependência e as múltiplas comparações em mente. A diferença de 0,040 dB na faixa 0 é estatisticamente detectada por esse cálculo, mas pequena em termos práticos. Para a ajustada, todas as vantagens sobre o melhor clássico excederam 0,5 dB.

Os resultados abrangem fotografias com grão renderizado do dataset de Lesné et al. (2025). Ainda não permitem afirmar que o ranking se mantém em filmes reais, com compressão e outras degradações. Essa questão exige a etapa de H3 e a discussão das limitações dos filmes selecionados.

## Conclusão

Até o checkpoint 2, H1 e H2 satisfizeram os critérios previamente definidos no dataset estudado. O grão apresentou espectro não plano e mudança entre as faixas extremas; a rede pré-treinada perdeu para o melhor clássico em quatro faixas, enquanto a ajustada superou os clássicos nas cinco. Wiener foi o melhor clássico dentro das grades e condições investigadas. A DnCNN ajustada alcançou 25,200 dB e SSIM 0,6662 no teste, contra 23,434 dB e 0,5667 do Wiener.

A conclusão é restrita a esse protocolo e ao grão sintético nas fotografias usadas. A validação em filmes reais e o veredito de H3 permanecem pendentes; o relatório será complementado após essa etapa.

## Referências

AMEUR, Zoubida; HAMIDOUCHE, Wassim; FRANÇOIS, Edouard; RADOSAVLJEVIĆ, Miloš; MÉNARD, Daniel; DEMARTY, Claire-Hélène. Deep-based film grain removal and synthesis. **IEEE Transactions on Image Processing**, v. 32, p. 5046-5059, 2023.

GONZALEZ, Rafael C.; WOODS, Richard E. **Digital image processing**. 4. ed. New York: Pearson, 2018.

LESNÉ, Gwilherm; GOUSSEAU, Yann; LADJAL, Saïd; NEWSON, Alasdair. Neural film grain rendering. **Computer Graphics Forum**, v. 44, n. 2, e70076, 2025. DOI: 10.1111/cgf.70076.

NEWSON, Alasdair; DELON, Julie; GALERNE, Bruno. A stochastic film grain model for resolution-independent rendering. **Computer Graphics Forum**, v. 36, n. 8, p. 684-699, 2017. DOI: 10.1111/cgf.13159.

NEWSON, Alasdair; FARAJ, Noura; DELON, Julie; GALERNE, Bruno. Realistic film grain rendering. **Image Processing On Line**, v. 7, p. 165-183, 2017. DOI: 10.5201/ipol.2017.192.

NORKIN, Andrey; BIRKBECK, Neil. Film grain synthesis for AV1 video codec. *In*: DATA COMPRESSION CONFERENCE, 2018, Snowbird. **Proceedings** [...]. [*S. l.*]: IEEE, 2018. p. 3-12.

WAN, Ziyu; ZHANG, Bo; CHEN, Dongdong; LIAO, Jing. Bringing old films back to life. *In*: IEEE/CVF CONFERENCE ON COMPUTER VISION AND PATTERN RECOGNITION, 2022, New Orleans. **Proceedings** [...]. [*S. l.*]: IEEE, 2022. p. 17694-17703.

WANG, Zhou; BOVIK, Alan C.; SHEIKH, Hamid R.; SIMONCELLI, Eero P. Image quality assessment: from error visibility to structural similarity. **IEEE Transactions on Image Processing**, v. 13, n. 4, p. 600-612, abr. 2004. DOI: 10.1109/TIP.2003.819861.

WELCH, Peter D. The use of fast Fourier transform for the estimation of power spectra: a method based on time averaging over short, modified periodograms. **IEEE Transactions on Audio and Electroacoustics**, v. 15, n. 2, p. 70-73, 1967. DOI: 10.1109/TAU.1967.1161901.

ZHANG, Kai; ZUO, Wangmeng; CHEN, Yunjin; MENG, Deyu; ZHANG, Lei. Beyond a Gaussian denoiser: residual learning of deep CNN for image denoising. **IEEE Transactions on Image Processing**, v. 26, n. 7, p. 3142-3155, jul. 2017. DOI: 10.1109/TIP.2017.2662206.

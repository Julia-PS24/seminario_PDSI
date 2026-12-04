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

A granulação de filme, textura deixada pelos cristais de prata da película, é espacialmente correlacionada, ao contrário do ruído branco usado na maioria dos estudos. Medimos seu espectro com a DFT 2D no Neural Film Grain Rendering Dataset e comparamos média, mediana, passa-baixa gaussiano e um filtro de Wiener desenhado com esse espectro à rede DnCNN, antes e depois de ajustá-la ao grão, por PSNR, SSIM e tempo no dataset e por métricas sem referência em 24 quadros de três filmes antigos. O grão mostrou espectro não plano, que muda com o raio (H1 confirmada). A DnCNN pré-treinada em ruído branco perdeu para o Wiener em quatro das cinco faixas de raio, e a ajustada venceu todos os clássicos nas cinco, com 25,20 dB contra 23,43 dB (H2 confirmada). Nos filmes reais, o ranking do dataset não se manteve com nenhuma faixa de raio ($\rho \le 0$; H3 refutada), sinal de descompasso entre o grão sintético e o dos filmes digitalizados. Na mesma CPU, a rede é 13,5 vezes mais lenta que o Wiener, mas em GPU leva 19 ms por imagem.

## Introdução

### Motivação

Filtros espaciais e na frequência (GONZALEZ; WOODS, 2018) e redes convolucionais treinadas com ruído branco gaussiano (ZHANG et al., 2017) são as abordagens usuais para remover ruído, mas o grão de filme é espacialmente correlacionado e depende da intensidade da imagem (NEWSON; DELON; GALERNE, 2017). Removê-lo tem uso prático: o codec AV1 transmite só os parâmetros do grão e o ressintetiza no decodificador (NORKIN; BIRKBECK, 2018). Como o espectro do grão pode ser medido com a DFT 2D, é possível desenhar um filtro de Wiener sob medida e compará-lo a uma rede ajustada ao grão.

### Revisão bibliográfica

Newson, Delon e Galerne (2017) modelam o grão como um processo booleano, que Lesné et al. (2025) usam para gerar o dataset adotado, com grãos em 32 raios. Ameur et al. (2023) removem e sintetizam grão com redes e criam o FilmGrain Dataset. Zhang et al. (2017) propõem a DnCNN, que estima o ruído por aprendizado residual. Wan et al. (2022) restauram filmes antigos, que, como nossos quadros reais, não têm versão limpa.

### Objetivos

**Objetivo geral:** determinar, pela análise espectral do grão, quando um filtro clássico desenhado com esse espectro basta e quando uma rede neural compensa o custo de treinar. **Objetivos específicos:** medir o espectro do grão por faixa de raio; ajustar filtros clássicos, incluindo um Wiener com esse espectro; compará-los à DnCNN pré-treinada e ajustada; e verificar se o ranking vale em quadros reais. Hipóteses fixadas em 12/11/2026, antes dos resultados:

| Hipótese | Confirma se… |
| --- | --- |
| H1: o grão é ruído colorido e seu espectro muda com o raio | A planura espectral é menor que a de um ruído branco processado igual em todas as faixas, e a frequência de meia potência cai ao menos 10% da faixa 0 para a 4 |
| H2: a rede treinada em ruído branco perde para o melhor clássico; ajustada, vence todos | Por PSNR médio: DnCNN pré abaixo do melhor clássico em ≥ 3 das 5 faixas e ajustada acima de todos nas 5; diferença < 0,5 dB exige Wilcoxon pareado com p < 0,05 |
| H3: o ranking do dataset vale nos filmes reais | Spearman ≥ 0,8 entre o ranking real (média das posições em ruído residual e nitidez) e o ranking por PSNR no teste |

## Metodologia

### Conjunto de dados (*Dataset*)

Os dados não foram coletados pela equipe. O Neural Film Grain Rendering Dataset (LESNÉ et al., 2025; Kaggle [`gwilhermlsn/neuralfilmgrainrendering`](https://www.kaggle.com/datasets/gwilhermlsn/neuralfilmgrainrendering), CC BY-NC 4.0) traz imagens limpas em tons de cinza, cada uma com 20 versões granuladas por um modelo físico, com raio de 0,025 a 0,8, que agrupamos em 5 faixas de largura igual (0 a 4). Usamos só as fotografias. Pela divisão oficial, com 15% das limpas de treino separadas para ajuste (semente 42) e nenhuma imagem limpa em dois conjuntos, ficam 1.700 pares de treino, 300 de ajuste e 2.000 de teste. Para a validação sem gabarito, extraímos 24 quadros 256×256 (8 por filme; SHA-256 em `dados/reais/fontes.csv`) de três filmes em domínio público do Internet Archive, todos em MPEG2 de baixa resolução: *Bronenosets Potyomkin* (1925), *The Phantom of the Opera* (1925, aparentemente de VHS) e *Trader Thorne* (ca. 1956, entrelaçado).

### Modelos

**Clássicos**, com parâmetros escolhidos por faixa só no conjunto de ajuste: média e mediana em vizinhança k×k; passa-baixa gaussiano sobre a DFT 2D; e Wiener em blocos com janela de Hann, que multiplica a DFT por $S_x/(S_x + \alpha S_n)$, com os espectros do grão ($S_n$) e do sinal ($S_x$) estimados pelo método de Welch (1967). **Redes:** a DnCNN, com 20 convoluções que estimam o ruído e pesos do KAIR treinados em ruído branco ($\sigma \in [0, 55]$), e a mesma rede ajustada em recortes 64×64 do treino (MSE, Adam), com o passo escolhido pelo PSNR de ajuste (1.700 de 2.000). No dataset, cada clássico usa a faixa conhecida; nos quadros reais, a faixa foi escolhida comparando o ruído estimado na entrada ao desvio de cada faixa obtido de $S_n$ pelo Teorema de Parseval. O pipeline é feito em notebooks Python ([`notebooks/README.md`](notebooks/README.md)).

### Métricas

No dataset, medimos PSNR e SSIM (WANG et al., 2004) com `data_range=255` e o tempo por imagem. Para H1, usamos a planura espectral $SF = \exp(\overline{\ln P})/\overline{P}$, próxima de 1 para ruído branco, e a frequência de meia potência do perfil radial. Nos quadros reais, cada método recebe uma posição pelo ruído residual (`estimate_sigma` nos blocos mais planos; menor é melhor) e outra pela nitidez (variância do laplaciano nas bordas; maior é melhor), e o ranking segue a média das posições.

### Fluxograma

<img src="resultados/figuras/fluxograma.png" alt="Fluxograma das fases do projeto" width="30%">

## Resultados

### Gráficos

<p align="center"><img src="resultados/figuras/h2_psnr.png" alt="PSNR médio por método e faixa no teste" width="32%"> <img src="resultados/figuras/h3_regua_sensibilidade.png" alt="Régua de seleção de faixa e Spearman de H3 com cada faixa fixa" width="64%"></p>

À esquerda, PSNR por faixa no teste (H2); à direita, régua de seleção de faixa e Spearman de H3 por faixa fixa.

### Tabelas

**H1.** No ajuste, a planura do grão caiu de 0,719 (faixa 0) para 0,174 (faixa 4), contra 0,9999 do ruído branco, e a frequência de meia potência caiu 56,5% (de 0,359 para 0,156 ciclo/pixel): H1 confirmada.

**H2.** PSNR médio no teste (dB):

| Faixa | Granulada | Média | Mediana | Passa-baixa | Wiener | DnCNN pré | DnCNN ajustada |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 26,948 | 25,936 | 26,428 | 26,903 | 26,906 | 26,946 | 28,877 |
| 1 | 22,558 | 23,581 | 23,840 | 23,740 | 23,964 | 22,570 | 25,977 |
| 2 | 19,597 | 22,185 | 22,265 | 22,356 | 22,544 | 19,615 | 24,353 |
| 3 | 17,402 | 21,718 | 21,577 | 21,777 | 22,125 | 17,419 | 23,657 |
| 4 | 15,697 | 20,950 | 20,582 | 21,138 | 21,339 | 15,711 | 22,840 |
| Global | 20,526 | 22,923 | 22,990 | 23,244 | 23,434 | 20,537 | 25,200 |

O Wiener foi o melhor clássico nas cinco faixas. A DnCNN pré ficou abaixo dele em quatro e, na faixa 0, 0,040 dB acima (Wilcoxon p = 3,6 × 10⁻¹³), praticamente igual à entrada. A ajustada venceu todos os clássicos nas cinco faixas, por 1,50 a 2,01 dB sobre o Wiener (SSIM 0,666 contra 0,567): H2 confirmada.

**H3.** Médias nos 24 quadros reais (escala 0–255) e rankings:

| | Entrada | DnCNN pré | DnCNN ajustada | Média | Mediana | Wiener | Passa-baixa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ruído residual (↓) | 0,72 | 0,23 | 0,35 | 0,10 | 0,33 | 0,64 | 0,58 |
| Nitidez (↑) | 560,4 | 514,6 | 2.573,4 | 114,0 | 403,0 | 489,0 | 468,9 |
| Ranking real | — | 1 | 2 | 3 | 4 | 5,5 | 5,5 |
| Ranking no dataset | — | 6 | 1 | 5 | 4 | 2 | 3 |

A regra escolheu a faixa 0 em todos os quadros, com $\rho = -0{,}41$ ($p = 0{,}42$); com cada faixa fixa, $\rho$ ficou entre $-0{,}41$ e $0{,}00$, e por filme entre $-0{,}35$ e $-0{,}03$: H3 refutada. No ajuste, o `estimate_sigma` captou só 13% a 19% do desvio verdadeiro do grão; com a mesma medida, o grão fino dos quadros reais (0,72) é cerca de 2,4 vezes mais fraco que o da faixa 0 sintética (1,74).

**Custo.** Num benchmark com 25 imagens 481×321 do teste e todos os métodos na mesma CPU, os tempos por imagem foram 1,3 ms (média), 21,7 ms (passa-baixa), 53,8 ms (Wiener), 116,2 ms (mediana) e 724,5 ms (DnCNN ajustada); numa GPU AMD Radeon RX 7600, a rede levou 19,4 ms. A DnCNN tem 665.921 parâmetros e exige 205,64 GFLOPs por imagem.

### Multimídia

<img src="resultados/figuras/qualitativo_reais.png" alt="Comparação qualitativa nos quadros reais dos três filmes" width="55%">

Um quadro de cada filme nos sete casos (recortes 128×128): na faixa 0, Wiener e passa-baixa quase não alteram a entrada, e a DnCNN ajustada cria halos e listras.

## Discussão

O espectro medido confirma que o grão é ruído colorido (NEWSON; DELON; GALERNE, 2017), o que explica H2: o Wiener, que usa esse espectro, foi o melhor clássico, e a DnCNN treinada em ruído branco quase não alterou a entrada. Na faixa 0, nenhum clássico superou a entrada: suavizar custa mais detalhe do que remove de grão. As 20 versões de cada imagem compartilham conteúdo, o que limita a independência dos pares no Wilcoxon.

Em H3, a regra de seleção de faixa, registrada em 01/12/2026 já com o resultado e fora do critério de 12/11, comparava medidas diferentes: o `estimate_sigma` supõe ruído branco e, como o grão é colorido (H1), capta só parte dele. O grão real é mais fraco que o sintético, o que condiz com a compressão MPEG2, o VHS e o entrelaçamento, ausentes do dataset (*domain shift*). A nitidez da DnCNN ajustada, 4,6 vezes a da entrada, vem de artefatos, que a variância do laplaciano premia: as métricas sem referência limitam esta validação.

## Conclusão

H1 e H2 foram confirmadas e H3, refutada. No grão sintético, o espectro medido faz do Wiener o melhor clássico, mas a DnCNN ajustada vence em todas as faixas e, em GPU, pagaria os 26,35 min de treino em cerca de 46 mil imagens (~32 min de vídeo a 24 fps); em CPU, os clássicos, não medidos em GPU, são de 6,2 a 561,8 vezes mais rápidos. Como nenhum ranking do dataset se manteve nos filmes reais, não é possível recomendar um método para acervos digitalizados sem validação no próprio material. Propomos treinar com degradações compostas (grão, compressão e entrelaçamento), validar em digitalizações sem perda e estimar o grão com uma medida coerente com seu espectro colorido.

## Referências

AMEUR, Zoubida; HAMIDOUCHE, Wassim; FRANÇOIS, Edouard; RADOSAVLJEVIĆ, Miloš; MÉNARD, Daniel; DEMARTY, Claire-Hélène. Deep-based film grain removal and synthesis. **IEEE Transactions on Image Processing**, v. 32, p. 5046-5059, 2023.

GONZALEZ, Rafael C.; WOODS, Richard E. **Digital image processing**. 4. ed. New York: Pearson, 2018.

LESNÉ, Gwilherm; GOUSSEAU, Yann; LADJAL, Saïd; NEWSON, Alasdair. Neural film grain rendering. **Computer Graphics Forum**, v. 44, n. 2, e70076, 2025.

NEWSON, Alasdair; DELON, Julie; GALERNE, Bruno. A stochastic film grain model for resolution-independent rendering. **Computer Graphics Forum**, v. 36, n. 8, p. 684-699, 2017.

NORKIN, Andrey; BIRKBECK, Neil. Film grain synthesis for AV1 video codec. *In*: DATA COMPRESSION CONFERENCE, 2018, Snowbird. **Proceedings** [...]. [*S. l.*]: IEEE, 2018. p. 3-12.

WAN, Ziyu; ZHANG, Bo; CHEN, Dongdong; LIAO, Jing. Bringing old films back to life. *In*: IEEE/CVF CONFERENCE ON COMPUTER VISION AND PATTERN RECOGNITION, 2022, New Orleans. **Proceedings** [...]. [*S. l.*]: IEEE, 2022. p. 17694-17703.

WANG, Zhou; BOVIK, Alan C.; SHEIKH, Hamid R.; SIMONCELLI, Eero P. Image quality assessment: from error visibility to structural similarity. **IEEE Transactions on Image Processing**, v. 13, n. 4, p. 600-612, abr. 2004.

WELCH, Peter D. The use of fast Fourier transform for the estimation of power spectra: a method based on time averaging over short, modified periodograms. **IEEE Transactions on Audio and Electroacoustics**, v. 15, n. 2, p. 70-73, 1967.

ZHANG, Kai; ZUO, Wangmeng; CHEN, Yunjin; MENG, Deyu; ZHANG, Lei. Beyond a Gaussian denoiser: residual learning of deep CNN for image denoising. **IEEE Transactions on Image Processing**, v. 26, n. 7, p. 3142-3155, jul. 2017.

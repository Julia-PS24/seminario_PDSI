# Relatório estendido (versão de 03/12/2026, antes da redução a 5 páginas)

> Cópia integral do `readme.md` no commit `1ac301c`, guardada como apoio para a equipe e para os slides. O relatório avaliado é o [`../readme.md`](../readme.md), reduzido ao limite de 5 páginas da disciplina. Os números aqui são os mesmos de `resultados/`.


## Remoção de granulação de filme: filtros clássicos vs. redes neurais

## Equipe:

- 202504015 - Júlia Pereira Souza
- 202504003 - Gustavo Duarte
- 202503992 - Ana Lowe
- 202505970 - Jamily Vieira Gonçalves

## Apresentações

1. [Checkpoint 1 (13/11/2026): Introdução e Metodologia](https://docs.google.com/presentation/d/1o8EEpkREUcDGYooZVqyNC6JLwPFGbFePJ8e0hOuDSao/edit?usp=sharing)
2. [checkpoint 2 (27/11/2026)](https://www.canva.com/design/DAHb43fGm2I/rS0DiIAM8ZbpI6KzCcH7Bg/edit)
3. [link da apresentação do checkpoint 3]

## Resumo

A granulação de filme é a textura aleatória deixada pelos cristais de prata da película e está presente nos filmes analógicos digitalizados. Removê-la é útil, por exemplo, antes da compressão de vídeo, já que o grão é caro de codificar e pode ser ressintetizado no decodificador. Diferente do ruído branco usado na maioria dos estudos de remoção de ruído, o grão é espacialmente correlacionado e depende da intensidade da imagem.

Medimos o espectro de potência do grão com a DFT 2D, por faixa de raio, no Neural Film Grain Rendering Dataset, que traz pares limpo/granulado em tons de cinza. Comparamos filtros clássicos (média, mediana, passa-baixa gaussiano e um filtro de Wiener desenhado com o espectro medido) com a rede DnCNN, antes e depois de ajustá-la ao grão. A avaliação usa PSNR, SSIM e tempo no dataset, e métricas sem referência em quadros reais de três filmes em domínio público do Internet Archive.

Na avaliação sintética (2.000 pares de teste), o espectro do grão satisfez H1 (planura abaixo do controle branco nas cinco faixas e queda de 56,52% na frequência de meia potência entre as faixas extremas), e H2 foi confirmada: a DnCNN pré-treinada perdeu para o melhor clássico (Wiener) em quatro das cinco faixas, enquanto a DnCNN ajustada superou todos os clássicos nas cinco, atingindo PSNR médio de 25,200 dB (SSIM 0,6662) contra 23,434 dB (SSIM 0,5667) do Wiener. Na validação em 24 quadros reais dos três filmes antigos, H3 foi refutada ($\rho = -0{,}4058$, $p = 0{,}4247$) e continuou refutada com qualquer faixa de raio fixada nos clássicos ($\rho$ entre $-0{,}41$ e $0{,}00$), o que indica descompasso de domínio (*domain shift*) entre o grão sintético e os transfers digitalizados em MPEG2/VHS, cujo grão fino medido é cerca de 2,4 vezes mais fraco que o da faixa mais fina do dataset. Por fim, o benchmark controlado mostrou que a DnCNN ajustada (665.921 parâmetros, 205,64 GFLOPs/imagem) é 13,5× mais lenta que o Wiener na mesma CPU (724,47 ms vs. 53,82 ms); na GPU Radeon RX 7600 ela leva 19,36 ms por imagem (lote 1), 2,8× menos que o Wiener em CPU, o que amortizaria os 26,35 min de treino em cerca de 45–46 mil quadros (~31–32 min de vídeo a 24 fps), ressalvando que os clássicos não foram medidos em GPU.

Com isso, o trabalho indica que, no grão sintético, a rede ajustada compensa o custo de treinar quando há GPU e volume de vídeo, que em CPU os filtros clássicos são muito mais baratos, e que nenhum ranking obtido no dataset se manteve nos filmes reais testados.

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

**Quadros reais (validação, sem gabarito).** Três filmes em preto e branco, em película e marcados como domínio público no [Internet Archive](https://archive.org): *Bronenosets Potyomkin* (URSS, 1925), *The Phantom of the Opera* (EUA, 1925) e *Trader Thorne* (EUA, ca. 1956, coleção [Prelinger Archives](https://archive.org/details/prelinger)). Usamos o arquivo de maior qualidade de cada item, porque a compressão forte apaga o grão. Extraímos 8 quadros por filme (total de 24 quadros, registrados com URL, timestamp e SHA-256 em `dados/reais/fontes.csv`), recortados em 256×256 em tons de cinza (compatível com as resoluções originais de 368×480 a 640×384). O grão é mais visível no Potemkin e mais fraco nos outros dois: o Phantom parece digitalizado de VHS e o Trader Thorne é entrelaçado, características consideradas na interpretação de H3.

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

**Tecnologias e infraestrutura.** Python 3.10+, NumPy, SciPy, scikit-image (com PyWavelets), pandas, matplotlib, Pillow, PyTorch, KaggleHub e `ffmpeg` (via imageio-ffmpeg) para extrair quadros. O pipeline é uma sequência de notebooks em `notebooks/`, executáveis no Jupyter local ou no Google Colab. Nesta execução, os clássicos rodaram em CPU e as redes, incluindo o ajuste fino, na GPU AMD Radeon RX 7600 via DirectML (`torch-directml`, opcional; no Colab, CUDA).

Para reproduzir, a partir da raiz do repositório:

```bash
pip install -r requirements.txt
pip install torch-directml   # opcional: GPU AMD/Intel no Windows
```

Depois, execute os notebooks em ordem, cada um de cima para baixo (detalhes em [`notebooks/README.md`](../notebooks/README.md)). Cada etapa lê os artefatos da anterior em `resultados/` e grava um registro `NN_execucao.json` com hashes SHA-256:

1. `01_dados/01_dados_e_divisao.ipynb`: obtém o dataset via KaggleHub e gera `dados/divisao.csv`.
2. `02_espectro/02_analise_espectral.ipynb`: espectros do grão e H1.
3. `03_classicos/03_filtros_e_wiener.ipynb`: ajuste dos clássicos e `resultados/parametros.json`.
4. `04_dncnn/04_dncnn.ipynb`: baixa os pesos do KAIR e ajusta a DnCNN em GPU; os pesos ficam em `pesos/`, fora do Git.
5. `05_avaliacao/05_avaliacao_e_figuras.ipynb`: avaliação no teste e H2.
6. `06_reais/06_reais.ipynb` e `06_reais/06b_sensibilidade.ipynb`: quadros reais e H3.
7. `07_benchmark/07_benchmark.ipynb`: tempo e custo computacional.

Os scripts `.py` da primeira versão ficam em `arquivo/` apenas para consulta.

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
- **Ranking nos quadros reais (H3):** cada um dos 6 métodos recebe uma posição pelo ruído residual (média de `estimate_sigma` nos 25% blocos 32×32 mais planos; menor é melhor) e outra pela nitidez (variância do laplaciano nos 25% pixels de maior gradiente de Sobel, excluindo margem de 4 px; maior é melhor), usando máscaras determinísticas definidas na entrada suavizada ($\sigma = 1{,}5$). O ranking final é a ordem da média dessas duas posições, o que impede que um método vença só por suavizar demais ou por deixar grão.
- **Seleção objetiva de faixa em quadros reais (sem recalibração):** como o raio real é desconhecido, calculamos o desvio-padrão de referência de cada faixa pelo Teorema de Parseval sobre a PSD congelada $S_n^{(f)}$ (`bloco=64`) de `resultados/espectros.json`: $\sigma_{\text{ref}}(f) = \sqrt{\overline{S_n^{(f)}}}$ (13,09; 19,01; 27,25; 34,58 e 41,72 nas faixas 0 a 4). Para cada quadro real, selecionamos $f^* = \arg\min_f |\hat{\sigma}_{\text{real}} - \sigma_{\text{ref}}(f)|$ com os parâmetros e espectros congelados das etapas 02–03. Como verificação de sensibilidade, repetimos a avaliação fixando a faixa mediana `2` para todos os quadros.
- **Benchmark justo de tempo e custo computacional (`07_benchmark`):** sobre 25 imagens estratificadas do conjunto de teste (5 por faixa, semente 42, resolução nativa `481×321`), medimos todos os 6 métodos na mesma CPU (`AMD Ryzen 5 4600G`, aquecimento de 3 execuções, 5 repetições para clássicos e 3 para redes) e, separadamente, as redes em GPU (`AMD Radeon RX 7600` via DirectML, `batch=1` com 5 repetições e `batch=8` com 10 repetições), forçando sincronização real GPU→CPU (`.cpu().numpy()`) antes de parar o cronômetro. Medimos ainda parâmetros, MACs/FLOPs por imagem, pico de RAM, escalabilidade (`256×256` a `1024×1024`) e ponto de amortização do treino.
- **Estatística:** média e desvio padrão por método e faixa, e teste pareado de Wilcoxon (α = 0,05) entre o melhor clássico e cada rede quando a diferença de médias for menor que 0,5 dB.
- **Justiça da comparação:** parâmetros dos clássicos, espectros do Wiener e escolha do ponto da rede usam só o conjunto de ajuste. O conjunto de teste e os quadros reais são usados apenas na avaliação final, com parâmetros e pesos congelados.

### Fluxograma

![Fluxograma das fases do projeto](../resultados/figuras/fluxograma.png)

O cronograma e as tarefas de cada semana estão em [`docs/plano.md`](plano.md), e a proposta completa está em [`docs/proposta.md`](proposta.md).

## Resultados

Os resultados completos abrangem as sete etapas executadas (notebooks 01–07): a avaliação sintética em fotografias do dataset (1.700 pares no treino, 300 no ajuste e 2.000 no teste, separados por imagem limpa, totalizando 14.000 registros em `resultados/resultados.csv`, sem pares ausentes ou duplicados), a validação em 24 quadros reais de três filmes antigos (168 registros em `resultados/h3_reais.csv`, `h3_resumo.csv` e `06_execucao.json`) e o benchmark controlado de tempo e custo computacional (`resultados/benchmark_tempo.csv`, `benchmark_custo.json` e `07_execucao.json`). Os demais números vêm de `resultados/resumo.csv`, `h1_planura.csv`, `h2_comparacoes.csv` e dos registros de execução 01–05.

A calibração dos clássicos passou por três rodadas no mesmo conjunto de ajuste. Na última, a mediana incluiu kernels 13 e 15, com ótimos em 11 e 13 nas faixas 3 e 4. Restaram limites apenas na faixa 0: média/mediana com kernel 3, passa-baixa com 0,80 ciclos/pixel e Wiener com bloco 32/escala 0,125. Todos ficaram abaixo da entrada nessa faixa no ajuste. A busca foi encerrada com justificativa registrada antes da avaliação no teste; os parâmetros são os melhores nas grades investigadas, sem alegação de ótimo global. A entrada sem filtragem foi mantida como referência separada. As grades efetivamente executadas estão em `resultados/03_execucao.json`.

A DnCNN foi ajustada durante 2.000 passos de 64 recortes. O melhor ponto foi o passo 1.700, com PSNR de ajuste de 25,33 dB, contra 20,32 dB da pré-treinada. O treinamento levou 1.261,46 s e a validação 319,66 s (26,35 min no total), via DirectML. A escolha do ponto não usou o teste, e nenhum parâmetro ou peso foi recalibrado após a avaliação.

### Gráficos

![Perfis radiais do grão e do controle branco no ajuste](../resultados/figuras/h1_perfis.png)

Os mapas de PSD por faixa estão em `resultados/figuras/h1_psd_0.png` a `h1_psd_4.png`. A planura diminui com a faixa de raio, enquanto o controle branco permanece próximo de 1.

![PSNR médio por método e faixa no teste](../resultados/figuras/h2_psnr.png)

![PSNR de ajuste durante o treinamento da DnCNN](../resultados/figuras/dncnn_curva.png)

![Trade-off ruído residual vs. nitidez e comparação de rankings em quadros reais (H3)](../resultados/figuras/h3_ranking.png)

![Diagnóstico da régua de seleção de faixa no ajuste e Spearman de H3 com cada faixa fixa](../resultados/figuras/h3_regua_sensibilidade.png)

![Fronteira de Pareto: PSNR no teste versus tempo de inferência em CPU e GPU](../resultados/figuras/benchmark_pareto.png)

![Ganho de PSNR por faixa e escalabilidade de tempo por resolução](../resultados/figuras/benchmark_tradeoff.png)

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

Wiener foi o melhor clássico por PSNR nas cinco faixas. A pré-treinada ficou abaixo dele em quatro, cumprindo a primeira condição de H2. Na faixa 0, ficou 0,040 dB acima, com Wilcoxon pareado p = 3,62 × 10⁻¹³, mas permaneceu praticamente igual à entrada. A ajustada superou todos os clássicos nas cinco faixas; seus ganhos sobre Wiener foram 1,971; 2,012; 1,809; 1,532 e 1,501 dB. Todos excedem 0,5 dB. Assim, **H2 é confirmada** para o teste sintético. No agregado, a ajustada ganhou 4,674 dB sobre a entrada e 1,766 dB sobre Wiener.

**Validação em quadros reais (H3 — 24 quadros, 8 por filme, recorte 256×256).** Pelo protocolo objetivo via Parseval sobre as PSDs congeladas, todos os 24 quadros selecionaram a faixa 0, pois o ruído estimado nas regiões planas da entrada (`0,719 ± 0,537`) ficou muito abaixo do $\sigma_{\text{ref}}$ da faixa 0 sintética (`13,089`). Essas duas grandezas, porém, não medem a mesma coisa (ver a análise complementar abaixo). A tabela abaixo consolida `resultados/h3_resumo.csv`:

| Caso | Ruído residual (↓) | Nitidez / Laplaciano (↑) | Pos. ruído | Pos. nitidez | Pos. média | Rank real | Rank sintético |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Granulada (ref.) | 0,719 ± 0,537 | 560,4 ± 660,9 | — | — | — | — | — |
| DnCNN pré-treinada | 0,234 ± 0,168 | 514,6 ± 642,4 | 2 | 2 | 2,0 | 1,0 | 6,0 |
| DnCNN ajustada | 0,351 ± 0,287 | 2.573,4 ± 3.722,0 | 4 | 1 | 2,5 | 2,0 | 1,0 |
| Média | 0,096 ± 0,062 | 114,0 ± 105,3 | 1 | 6 | 3,5 | 3,0 | 5,0 |
| Mediana | 0,331 ± 0,212 | 403,0 ± 405,5 | 3 | 5 | 4,0 | 4,0 | 4,0 |
| Wiener | 0,638 ± 0,478 | 489,0 ± 560,6 | 6 | 3 | 4,5 | 5,5 | 2,0 |
| Passa-baixa | 0,581 ± 0,429 | 468,9 ± 521,6 | 5 | 4 | 4,5 | 5,5 | 3,0 |

A correlação de Spearman entre o ranking nos quadros reais e o ranking por PSNR no teste sintético foi **$\rho = -0{,}4058$ ($p = 0{,}4247$)**, abaixo do limiar pré-fixado de $0{,}8$ — portanto, **H3 é refutada**. A análise de sensibilidade com faixa 2 fixa para todos os quadros também refutou H3 ($\rho = 0{,}0000$, $p = 1{,}0000$), assim como a avaliação separada por filme: *Bronenosets Potyomkin* ($\rho = -0{,}1765$, $p = 0{,}7379$), *The Phantom of the Opera* ($\rho = -0{,}3479$, $p = 0{,}4993$) e *Trader Thorne* ($\rho = -0{,}0304$, $p = 0{,}9545$).

**Análise complementar de H3 (feita após os resultados; `notebooks/06_reais/06b_sensibilidade.ipynb`).** Esta análise não altera o critério nem o protocolo principal. Os 24 quadros foram reextraídos com SHA-256 idêntico ao de `dados/reais/fontes.csv`, e o notebook reproduz `h3_reais.csv` na faixa 0 com diferença zero. As redes são cegas e não recebem a faixa, então suas métricas por quadro não mudam; só os clássicos foram recalculados. Fixando a mesma faixa para todos os quadros (`resultados/h3_sensibilidade.csv`):

| Faixa fixa nos clássicos | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\rho$ de Spearman | −0,4058 | −0,3947 | 0,0000 | −0,3381 | −0,3381 |
| $p$ | 0,4247 | 0,4387 | 1,0000 | 0,5122 | 0,5122 |

Nenhuma faixa atinge 0,8: H3 é refutada com qualquer escolha de faixa. A régua da regra de seleção foi verificada nos 300 pares do conjunto de ajuste, cuja faixa é conhecida, com o mesmo recorte central 256×256 dos quadros reais (`resultados/h3_regua.csv`, na escala 0–255):

| Faixa | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Desvio do grão verdadeiro (granulada − limpa) | 13,61 | 19,49 | 27,62 | 35,06 | 42,02 |
| $\sigma_{\text{ref}}$ por Parseval (usado na regra) | 13,09 | 19,01 | 27,25 | 34,58 | 41,72 |
| $\hat{\sigma}$ por `estimate_sigma` (mesma medida dos quadros reais) | 1,74 | 3,72 | 5,32 | 6,36 | 6,79 |

O $\sigma_{\text{ref}}$ acompanha o desvio verdadeiro, mas o `estimate_sigma` capta só 13% a 19% dele. Por isso, a regra escolheu a faixa 0 em todos os 300 pares do ajuste, inclusive nos 70 da faixa 4 (acerto de 21,7%, igual à fração de pares da faixa 0). Comparando a mesma medida dos dois lados, o $\hat{\sigma}$ dos quadros reais (0,72 ± 0,54; máximo de 1,87) fica mais próximo da faixa 0 sintética (1,74) que da faixa 1 (3,72), de modo que os 24 quadros continuariam na faixa 0.

**Benchmark justo de tempo e custo computacional (`resultados/benchmark_tempo.csv` e `benchmark_custo.json`).** Medições controladas em 25 imagens estratificadas do teste (`481×321`, 5 por faixa, aquecimento 3) na mesma CPU (`AMD Ryzen 5 4600G`, 12 threads lógicos) e na GPU `AMD Radeon RX 7600` (DirectML, com sincronização `.cpu().numpy()`):

| Método (dispositivo) | Média (ms) | Mediana (ms) | p95 (ms) | Vazão (img/s) | Speedup vs. CPU | Complexidade / imagem |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Média (CPU) | 1,29 | 1,23 | 1,73 | 775,5 | 1,0× | 0,93 MFLOPs |
| Passa-baixa (CPU) | 21,73 | 21,71 | 22,11 | 46,0 | 1,0× | 27,23 MFLOPs |
| Wiener (CPU) | 53,82 | 48,58 | 75,12 | 18,6 | 1,0× | 126,66 MFLOPs (média) |
| Mediana (CPU) | 116,15 | 84,85 | 255,26 | 8,6 | 1,0× | 28,80 Mops (média) |
| DnCNN pré (CPU) | 733,13 | 721,16 | 819,96 | 1,4 | 1,0× | 205,64 GFLOPs |
| DnCNN ajustada (CPU) | 724,47 | 724,55 | 750,42 | 1,4 | 1,0× | 205,64 GFLOPs |
| DnCNN pré (GPU, b=1) | 19,29 | 18,93 | 20,67 | 51,8 | 38,0× | 205,64 GFLOPs |
| DnCNN ajustada (GPU, b=1) | 19,36 | 18,78 | 22,65 | 51,7 | 37,4× | 205,64 GFLOPs |
| DnCNN ajustada (GPU, b=8) | 18,49 | 18,47 | 18,60 | 54,1 | 39,2× | 205,64 GFLOPs |

A DnCNN possui 665.921 parâmetros (2,55 MiB em disco; 20 camadas `Conv2d`) e exige 102,63 GMACs (205,64 GFLOPs) por imagem `481×321` — cerca de 1.624× os FLOPs médios do Wiener. Em `1024×1024`, a inferência da `dncnn_ajustada` sobe para 5.110,69 ms em CPU versus 131,75 ms na GPU (speedup de 38,8×), contra 219,50 ms do Wiener em CPU. Comparando a `dncnn_ajustada` em GPU contra o Wiener em CPU (economia de 34,46 ms/img em `batch=1` e 35,33 ms/img em `batch=8`), o custo total de treinamento e validação (1.581,12 s = 26,35 min) é amortizado após **45.881 imagens (~31,86 min de vídeo a 24 fps)** em lote 1 ou **44.756 imagens (~31,08 min)** em lote 8.

### Multimídia

Os painéis mostram recortes fixos de 128×128 pixels do primeiro par de teste em cada faixa extrema, com as saídas acima e mapas de erro absoluto abaixo, em escala comum de 0 a 50. Os exemplos não foram escolhidos pelo maior ganho e não substituem as métricas do conjunto completo.

![Recorte e mapas de erro na faixa 0](../resultados/figuras/qualitativo_0.png)

![Recorte e mapas de erro na faixa 4](../resultados/figuras/qualitativo_4.png)

Na faixa 4, a pré-treinada mantém grande parte do grão e os métodos que o removem também suavizam texturas. Mesmo a ajustada, com maior PSNR médio, não recupera todos os detalhes da imagem limpa.

Nos quadros reais (recortes 128×128 de um quadro de cada filme, nos sete casos), o painel abaixo ilustra o *domain shift* detectado em H3: a granulação nos transfers MPEG2/VHS é mais sutil que no dataset sintético, e a `dncnn_ajustada` acentua bordas e linhas de entrelaçamento (especialmente em *Trader Thorne*), enquanto a `dncnn_pre` atenua o ruído fino preservando a aparência original:

![Comparação qualitativa nos quadros reais dos três filmes](../resultados/figuras/qualitativo_reais.png)

## Discussão

Os espectros medidos são compatíveis com a motivação baseada no modelo de grão de Newson, Delon e Galerne (2017): o controle branco não reproduz a distribuição de energia observada no resíduo. H1 foi satisfeita pela regra definida, embora a meia potência não caia estritamente a cada faixa: as faixas 1–3 têm o mesmo valor na resolução espectral usada.

O Wiener superou os demais clássicos nas cinco faixas, indicando utilidade da PSD medida no ajuste. Na faixa 0, entretanto, todos os clássicos ficaram abaixo da entrada no teste. A suavização pode custar mais detalhe do que o ganho obtido com a redução do grão. Esse resultado sustenta apresentar a entrada como referência, inclusive quando não filtrar é melhor que os filtros investigados. O Wiener usa a faixa correta conhecida e estatísticas de ajuste; sua aplicação cega em filmes reais continua sendo uma limitação.

A DnCNN pré-treinada ficou praticamente igual à entrada em PSNR e SSIM globais. Após ajuste ao dataset, houve melhoria nas cinco faixas e no SSIM agregado, compatível com o descompasso entre o ruído branco de treinamento e o grão estudado. Essa comparação com a mesma arquitetura apoia a utilidade do ajuste, mas não estabelece superioridade sobre outros modelos da literatura nem permite atribuir toda a diferença exclusivamente à correlação espectral do ruído.

O custo de ajuste foi de 26,35 min (21,0 min de treinamento e 5,3 min de validação) na Radeon RX 7600 via DirectML. O benchmark controlado da etapa 07 corrigiu a comparação assimétrica anterior (clássicos em CPU vs. redes em GPU): na **mesma CPU**, a `dncnn_ajustada` (724,47 ms) é **13,5× mais lenta que o Wiener** (53,82 ms) e **561,8× mais lenta que a média** (1,29 ms), coerente com sua carga de 205,64 GFLOPs por imagem (1.624× a do Wiener). Com GPU dedicada, porém, o paralelismo das convoluções produz speedup de 37,4× (`batch=1`: 19,36 ms) a 39,2× (`batch=8`: 18,49 ms/img), tornando a inferência da rede 2,8× mais rápida que o Wiener em CPU e amortizando o treino em ~45–46 mil quadros (~31–32 min de filme a 24 fps). Essa comparação mistura dispositivos: os clássicos não foram medidos em GPU, então a amortização compara a rede em GPU com o Wiener em CPU, e não os dois métodos no mesmo hardware.

As 20 versões granuladas de uma mesma imagem compartilham conteúdo. A divisão por imagem evita vazamento, mas não torna os 2.000 pares estatisticamente independentes. O Wilcoxon foi aplicado por par, conforme o protocolo; seus valores de p devem ser interpretados com essa dependência e as múltiplas comparações em mente. A diferença de 0,040 dB na faixa 0 é estatisticamente detectada por esse cálculo, mas pequena em termos práticos. Para a ajustada, todas as vantagens sobre o melhor clássico excederam 0,5 dB.

A refutação de **H3** ($\rho = -0{,}4058$, $p = 0{,}4247$) se manteve com qualquer faixa fixa nos clássicos ($\rho$ entre $-0{,}41$ e $0{,}00$), portanto não depende da regra de seleção de faixa. A explicação, porém, exige cuidado. A regra comparava o $\hat{\sigma}$ do `estimate_sigma`, que mede só a sub-banda de mais alta frequência e supõe ruído branco, com o $\sigma_{\text{ref}}$ de Parseval, que mede a banda inteira. Como o grão é colorido (H1), o `estimate_sigma` o subestima de 5 a 8 vezes, e a regra escolheria a faixa 0 mesmo para grão da faixa 4. Medido do mesmo jeito nos dois lados, o grão fino dos quadros reais (0,72) é cerca de 2,4 vezes mais fraco que o da faixa 0 sintética (1,74), e não mais de uma ordem de grandeza, como a comparação direta com 13,09 sugeria. A diferença continua compatível com o descompasso de domínio (*domain shift*): nos transfers MPEG2/VHS a compressão remove parte da alta frequência, e *Trader Thorne* tem entrelaçamento, degradações ausentes do dataset. A regra de seleção foi registrada em `docs/decisoes.md` em 01/12/2026, já com o resultado; ela não faz parte do critério de H3 fixado em 12/11/2026.

Na faixa 0, `wiener` (`escala=0,125`) e `passa_baixa` (desvio da gaussiana de 0,80 ciclo/pixel, acima da frequência de Nyquist de 0,5) quase não filtram a entrada. Por isso ficaram em 5,5º no ranking real, e não por falharem em remover o grão. A `dncnn_pre` (cega em ruído branco $\sigma \in [0, 55]$) reduziu o ruído fino mantendo a nitidez próxima à da entrada (514,6 vs. 560,4) e ficou em 1º. A `dncnn_ajustada` elevou a variância do laplaciano para 2.573,4 (4,6× a entrada), mas o painel qualitativo mostra que isso vem de halos e listras criados nas bordas e nas linhas de entrelaçamento, e não de detalhe recuperado. A métrica de nitidez premia esses artefatos, o que é uma limitação das métricas sem referência usadas em H3.

**Quando compensa rede neural vs. quando métodos clássicos bastam?** Os resultados de qualidade, generalização e custo permitem uma resposta parcial à pergunta científica do projeto:

- **Rede neural ajustada compensa** quando há **GPU disponível**, volume suficiente para diluir o treino (~31–32 min de vídeo 24 fps já amortizam os 26,35 min de treino frente ao Wiener em CPU), exigência de máxima fidelidade (+1,50 a +2,01 dB e +0,10 em SSIM sobre o Wiener em todas as faixas, incluindo ganho real na faixa 0) e **pares de treino representativos do domínio alvo** (por exemplo, pré-processamento para codificação AV1 sobre digitalizações de alta qualidade sem compressão destrutiva prévia).
- **Métodos clássicos são preferíveis** em cenários **somente CPU ou embarcados** (onde a DnCNN leva 724 ms por quadro de `481×321` e >5 s em `1024×1024`, contra 1,3 ms da média, 21,7 ms do passa-baixa e 53,8 ms do Wiener). Quando o grão é muito fino (faixa 0) e não há rede ajustada, **não filtrar** preserva melhor a imagem do que os filtros clássicos testados.
- **Sem pares limpo/granulado do domínio alvo, os dados não indicam um método.** Nos filmes reais testados, nenhum ranking do dataset se manteve, e a métrica de nitidez premiou artefatos. Nesse cenário, a escolha precisa ser validada no próprio material.

## Conclusão

O estudo completou todas as sete etapas planejadas e produziu vereditos rastreáveis para as três hipóteses previamente fixadas:

- **H1 confirmada:** no conjunto de ajuste (300 pares), o grão de filme apresentou planura espectral inferior à do controle branco nas cinco faixas (de 0,7190 a 0,1743 contra ~0,9999) e queda de 56,52% na frequência de meia potência entre as faixas 0 e 4 (superando o critério de 10%).
- **H2 confirmada:** nos 2.000 pares de teste sintético, o filtro de Wiener com PSD medida venceu todos os demais clássicos nas cinco faixas (23,434 dB, SSIM 0,5667); a DnCNN pré-treinada em ruído branco perdeu para o Wiener em quatro faixas (20,537 dB global, praticamente igual à entrada de 20,526 dB); e a DnCNN ajustada ao grão superou todos os clássicos nas cinco faixas (+1,501 a +2,012 dB sobre Wiener; 25,200 dB e SSIM 0,6662 globais).
- **H3 refutada:** nos 24 quadros reais de três filmes em domínio público, o ranking sem referência não reproduziu o ranking sintético ($\rho = -0{,}4058$, $p = 0{,}4247$; com qualquer faixa fixa nos clássicos, $\rho$ entre $-0{,}41$ e $0{,}00$). Isso indica *domain shift* entre o grão físico simulado e arquivos históricos já submetidos a compressão MPEG2, transferência VHS e entrelaçamento, cujo grão fino medido é cerca de 2,4 vezes mais fraco que na faixa 0 sintética.

Em conjunto com o benchmark controlado de custo computacional (205,64 GFLOPs e 665.921 parâmetros na DnCNN; 724,47 ms em CPU vs. 18,49–19,36 ms na RX 7600; amortização em ~45–46 mil quadros), conclui-se que, no grão sintético, **a rede ajustada oferece a melhor qualidade** e, em GPU, leva menos tempo por imagem que o Wiener em CPU, enquanto **na mesma CPU os filtros clássicos são de 6,2× (mediana) a 561,8× (média) mais rápidos que a rede**. Os clássicos não foram medidos em GPU, então a comparação entre dispositivos não define qual método é mais rápido no mesmo hardware. Nos filmes reais testados, nenhum ranking do dataset se manteve e a métrica de nitidez premiou artefatos; os resultados, portanto, não permitem recomendar um método para acervos digitalizados sem validação no próprio material. Os resultados são restritos ao protocolo e às degradações avaliadas; extensões naturais incluem treinar com degradações compostas (grão + compressão/entrelaçamento), validar sobre digitalizações sem compressão destrutiva e estimar o nível de grão com uma medida coerente com seu espectro colorido.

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

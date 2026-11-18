# Proposta — Remoção de granulação de filme: filtros clássicos vs. redes neurais

> Documento de concepção. O fluxo executável atual usa notebooks e KaggleHub; veja `../notebooks/README.md` e `../AGENTS.md`. Descrições de scripts, download manual ou caminhos locais abaixo registram o planejamento original e não substituem a metodologia aprovada no `../readme.md`.

Seminário de INF0413 — Processamento Digital de Sinais e Imagens (UFG), 2026/2.
Equipe: Júlia Souza, Gustavo Duarte, Ana Lowe, Jamily Vieira Gonçalves.

---

## 1. Resumo

A granulação de filme é a textura aleatória deixada pelos cristais de prata da película fotográfica. Ela aparece em todo filme analógico digitalizado e precisa ser removida, por exemplo, antes da compressão para streaming (depois ela é ressintetizada no decodificador). Diferente do ruído usado na maioria dos estudos, o grão **não é ruído branco**: ele é espacialmente correlacionado e depende da intensidade da imagem.

Este trabalho mede essa diferença no domínio da frequência e compara filtros clássicos (espaciais e na DFT 2D, incluindo um filtro de Wiener desenhado com o espectro medido do grão) com uma rede neural (DnCNN), antes e depois de ajustá-la ao grão. A comparação é feita no Neural Film Grain Rendering Dataset, que tem pares limpo/granulado em tons de cinza com o raio do grão conhecido, e validada em quadros reais de filmes antigos em domínio público.

## 2. Motivação

- **Problema real e específico.** Filmes antigos digitalizados (cinema, TV, arquivos) carregam grão. Remover o grão antes da codificação e sintetizá-lo depois é uma estratégia usada em codificação de vídeo (AV1, VVC), porque o grão é caro de comprimir.
- **Bom problema de DSP.** O grão tem um espectro de potência característico, que pode ser medido com a DFT 2D. Isso permite desenhar um filtro clássico "sob medida" (Wiener) e explicar, com a teoria da disciplina, por que um método funciona ou falha.
- **Bom problema de IA.** Redes treinadas em ruído branco gaussiano são o padrão da literatura. Testar se elas generalizam para um ruído colorido, e quanto o ajuste fino (fine-tuning) ajuda, é uma pergunta de generalização fora da distribuição.
- **Atende ao retorno do professor:** dataset específico de granulação de filme e exemplos reais (quadros de filmes antigos).

## 3. Contexto e referências

| Ref. | Contribuição para o trabalho |
| --- | --- |
| Lesné, Gousseau, Ladjal e Newson (2025), *Neural Film Grain Rendering*, Computer Graphics Forum 44(2), e70076 (acesso aberto, CC BY 4.0) | Publica o dataset que usamos (Kaggle), gerado com o modelo físico de Newson et al. em 32 raios de grão. |
| Newson, Delon e Galerne (2017), *A Stochastic Film Grain Model for Resolution-Independent Rendering*, Computer Graphics Forum 36(8), 684–699 | Modelo físico (modelo booleano) que gera o grão do dataset. Explica por que o grão é correlacionado e depende da intensidade. |
| Newson, Faraj, Galerne e Delon (2017), *Realistic Film Grain Rendering*, IPOL 7, 165–183 | Implementação pública do modelo. É o nosso plano B para gerar dados. |
| Ameur et al. (2022), *Deep-based Film Grain Removal and Synthesis*, arXiv:2206.07411 | Trabalho de referência em remoção de grão com redes (compara DnCNN, FFDNet, DRUNet) e cria o FilmGrain Dataset. |
| Zhang et al. (2017), *Beyond a Gaussian Denoiser: Residual Learning of Deep CNN for Image Denoising*, IEEE TIP 26(7) | DnCNN: a rede que usamos, com pesos pré-treinados em ruído branco (repositório KAIR). |
| Gonzalez e Woods, *Digital Image Processing*, 4. ed., Pearson, 2018 | Base dos filtros espaciais, dos filtros na frequência e do filtro de Wiener. |
| Wang et al. (2004), *Image quality assessment: from error visibility to structural similarity*, IEEE TIP 13(4) | Métrica SSIM. |
| Wan et al. (2022), *Bringing Old Films Back to Life*, CVPR | Contexto: restauração de filmes antigos com redes; mostra a falta de gabarito em filmes reais. |
| Prelinger Archives (Internet Archive), archive.org/details/prelinger | Fonte dos quadros reais: milhares de filmes em domínio público, livres para download e reuso. |

Alternativa considerada e descartada: restauração de fitas VHS (novelas), com o dataset TAPE (Agnolucci et al., WACV 2024). Descartada porque os defeitos principais (perda de sincronismo, ondulação de borda) não são ruído e porque novelas têm direitos autorais. Ver `docs/historico.md`.

## 4. Pergunta e hipóteses

**Pergunta:** o grão de filme não é ruído branco. Quando um filtro clássico desenhado a partir do espectro do grão basta, e quando uma rede neural compensa o custo de treinar?

| Hipótese | Enunciado | Como testar | Confirma se… |
| --- | --- | --- | --- |
| H1 | O grão é ruído colorido, e seu espectro muda com o raio do grão | PSD 2D (Welch) do resíduo granulado − limpo, perfil radial e planura espectral, por faixa de raio; controle: ruído gaussiano branco com a mesma variância, processado igual | A planura do grão é menor que a do controle em todas as faixas, e a frequência de meia potência do perfil radial cai pelo menos 10% da faixa 0 para a faixa 4 |
| H2 | Rede treinada em ruído branco perde para o melhor clássico; ajustada ao grão, vence todos | PSNR/SSIM no teste: DnCNN pré-treinada vs. clássicos vs. DnCNN ajustada | Pelo PSNR médio por faixa: DnCNN pré-treinada < melhor clássico em ≥ 3 das 5 faixas; DnCNN ajustada > todos os clássicos nas 5 faixas. Diferença < 0,5 dB só conta com Wilcoxon pareado p < 0,05. SSIM como complemento |
| H3 | O ranking do dataset vale nos filmes reais | Nos quadros reais: ruído residual estimado e nitidez de cada método | Ranking dos 6 métodos nos quadros reais pela média das posições em ruído residual (menor é melhor) e nitidez (maior é melhor), com correlação de Spearman ≥ 0,8 em relação ao ranking por PSNR médio no teste do dataset |

Um resultado que refuta uma hipótese é um resultado válido e será apresentado como tal.

## 5. Dados

### 5.1 Neural Film Grain Rendering Dataset (principal)

- **Onde:** Kaggle, `kaggle.com/datasets/gwilhermlsn/neuralfilmgrainrendering`, indicado no repositório oficial `github.com/Gwilherm-LESNE/Neural_Film_Grain_Rendering`. Precisa só de uma conta gratuita no Kaggle (download pelo site ou pela API `kaggle datasets download -d gwilhermlsn/neuralfilmgrainrendering`).
- **Como foi gerado** (lido no código do repositório, `utils.py`, classe `GrainDatasetGenerator`): imagens em **tons de cinza, PNG**; para cada imagem limpa, **20 versões granuladas**, cada uma com um raio de grão sorteado entre **32 valores igualmente espaçados de 0,025 a 0,8**, usando o código oficial em GPU do modelo de Newson et al. (filtro de 0,8, zoom 1).
- **Rótulos:** cada pasta de imagens granuladas tem um `hyperparameters.json` com, para cada arquivo granulado, o nome da imagem limpa de origem, a semente e o raio.
- **Pastas:** imagens granuladas de treino em `Mixed_grain/train` e limpas em `Mixed/train` (segundo o README). Conferir se há outras divisões (teste/validação) ao baixar.
- **Tamanho do download:** cerca de 2 GB em zip, segundo a página do Kaggle.
- **Conferido no arquivo baixado (10/11/2026):** divisão oficial em `train` e `test`, com 200 imagens limpas com grão em cada (100 fotografias e 100 sintéticas) e licença CC BY-NC 4.0. Detalhes em `docs/decisoes.md`.
- **Imagens usadas (12/11/2026):** no checkpoint 1, só as fotografias. Usar o dataset inteiro, com as sintéticas, será avaliado para o checkpoint 2.
- **Faixas de raio:** os 32 raios são agrupados em 5 faixas de largura igual, com limites 0,025 / 0,18 / 0,335 / 0,49 / 0,645 / 0,8. Cada faixa faz o papel de "nível de intensidade".
- **Divisão:** se houver divisão oficial, usar a de teste como teste e separar 15% do treino como ajuste. Se não houver, 70% treino, 15% ajuste, 15% teste. Sempre **por imagem limpa** (as 20 versões granuladas ficam juntas). Semente 42. Salvar em `dados/divisao.csv`.

### 5.2 Alternativas

- **FilmGrain Dataset (InterDigital), opcional:** pares limpo/granulado em 5 intensidades (raio médio μr de 0,010 a 0,100), gerados com o mesmo modelo físico. Acesso por e-mail para filmgrainmanagement@interdigital.com. Se chegar a tempo, serve como teste extra de generalização entre datasets.
- **Plano B (se o Kaggle não funcionar):** gerar os pares com o mesmo modelo físico, usando o código em GPU de Newson et al. (o mesmo usado pelo dataset; o repositório Neural Film Grain Rendering traz o script `dataset.py` que automatiza isso) ou o pacote Python `silvergrain` (implementação do mesmo modelo; com GPU, porque em CPU é muito lento), no Colab, sobre imagens limpas públicas (BSD68 e Set12, da pasta `testsets` de github.com/cszn/DnCNN).

### 5.3 Quadros reais (validação, sem gabarito)

- 3 a 5 filmes do **Prelinger Archives** (Internet Archive), preto e branco, em película (16 mm ou 35 mm), com grão visível e marcados como domínio público.
- Usar o arquivo de maior qualidade de cada item; a compressão forte apaga o grão.
- Extrair cerca de 20 quadros por filme com `ffmpeg`, evitando cortes de cena, e recortar 512×512 de regiões com áreas planas e bordas.
- Registrar em `dados/reais/fontes.csv`: título, ano, URL do item, arquivo usado, tempos dos quadros.

## 6. Métodos

### 6.1 Filtros clássicos

| Método | O que faz | Parâmetro (escolhido no conjunto de ajuste, por faixa) |
| --- | --- | --- |
| Média | Convolução 2D com kernel k×k de valores iguais | k ∈ {3, 5, 7, 9} |
| Mediana | Mediana da vizinhança k×k (não linear) | k ∈ {3, 5, 7} |
| Passa-baixa gaussiano | Multiplica a DFT 2D por uma gaussiana | d0 ∈ {0,05 … 0,45} ciclos/pixel |
| Wiener em frequência | Multiplica a DFT de cada bloco por H = S_x / (S_x + S_n) | Tamanho do bloco (32 ou 64) e fator de escala de S_n |

**Wiener com espectro medido (o método "sob medida" da disciplina).**

1. No conjunto de ajuste, para cada faixa de raio, estimar a PSD do grão S_n(u, v) pela média de |DFT|² de blocos 64×64 com janela de Hann do resíduo (granulado − limpo) — método de Welch.
2. Do mesmo modo, estimar a PSD do sinal limpo S_x(u, v).
3. Filtrar cada imagem do teste em blocos 64×64 com sobreposição de 50% e janela de Hann, multiplicando a DFT de cada bloco por H e somando os blocos de volta (overlap-add, com normalização pela soma das janelas).
4. Variante principal: PSD da faixa correta (o raio é conhecido no dataset). Limitação a discutir: na prática a faixa precisa ser estimada.

### 6.2 Redes

- **DnCNN pré-treinada (cega):** pesos `dncnn_gray_blind.pth` do KAIR, treinados em ruído gaussiano branco com σ entre 0 e 55. Arquitetura: 20 convoluções 3×3, 64 canais, ReLU, aprendizado residual. Sem treino.
- **DnCNN ajustada:** parte dos mesmos pesos e é treinada no conjunto de treino do dataset, com recortes aleatórios 64×64 de todas as faixas misturadas, perda MSE, Adam com taxa 1e-4, lote 64. Orçamento: até 1 hora em GPU do Colab. Escolher o melhor ponto pelo PSNR no conjunto de ajuste.

## 7. Avaliação

| Onde | Métrica | Para quê |
| --- | --- | --- |
| Dataset (teste) | PSNR e SSIM por imagem, `data_range=255` | Qualidade com gabarito (H2) |
| Dataset (teste) | Ganho de PSNR sobre a imagem granulada | Comparar faixas diferentes |
| Dataset (teste) | Tempo por imagem (CPU e GPU) | Custo |
| Dataset (ajuste) | PSD 2D, perfil radial, planura espectral | Natureza do grão (H1) |
| Quadros reais | Ruído residual estimado (`skimage.restoration.estimate_sigma`) em regiões planas | Quanto grão sobrou (H3) |
| Quadros reais | Nitidez: variância do laplaciano em regiões de borda | Quanto detalhe se perdeu (H3) |
| Todos | Recortes com zoom e mapas de erro | Análise visual |

- **Planura espectral:** SF = exp(média de ln P) / média de P, calculada sobre a PSD média (Welch). Vale perto de 1 para ruído branco e cai quando a energia se concentra em algumas frequências.
- **Estatística:** média e desvio padrão por método e faixa; teste pareado de Wilcoxon (α = 0,05) entre o melhor clássico e cada rede quando a diferença de médias for menor que 0,5 dB.
- **Análise extra:** desvio padrão do resíduo em função da intensidade da imagem limpa (o grão depende do sinal?).

## 8. Diagrama de blocos da metodologia

```
Dataset (limpa + 20 granuladas,       Quadros reais (Prelinger)
raio conhecido -> 5 faixas)                    │
          │                                    │
          ▼                                    │
Divisão por imagem: treino / ajuste / teste    │
          │                                    │
   ┌──────┴───────────────┐                    │
   ▼                      ▼                    │
Ajuste (conj. ajuste)   Fine-tuning DnCNN      │
- parâmetros clássicos  (conj. treino)         │
- PSD do grão (H1)                             │
   └──────┬───────────────┘                    │
          ▼                                    ▼
Métodos: média · mediana · passa-baixa · Wiener · DnCNN pré · DnCNN ajustada
          │                                    │
          ▼                                    ▼
Teste: PSNR, SSIM, tempo (H2)      Ruído residual + nitidez (H3)
          └──────────────┬─────────────────────┘
                         ▼
          Respostas a H1, H2 e H3 · figuras · relatório
```

## 9. Cronograma

| Semana | Período | Meta | Pronto quando… |
| --- | --- | --- | --- |
| 0 | 10/11 – 13/11 | Baixar o dataset do Kaggle. Criar o repositório. Escolher os filmes reais. Atualizar os slides. Checkpoint 1 (13/11), com Introdução e Metodologia definidas no README. | Dataset baixado; repositório com este contexto; lista de filmes; Introdução e Metodologia sem pendências |
| 1 | 13/11 – 19/11 | Dados inspecionados e divididos. Análise espectral do grão (H1). Clássicos e Wiener implementados e ajustados. | `dados/divisao.csv`; figuras de PSD; parâmetros salvos |
| 2 | 20/11 – 26/11 | DnCNN pré-treinada e fine-tuning no Colab. Avaliação completa no teste. | `resultados/resultados.csv` com os 6 métodos |
| 3 | 27/11 – 03/12 | Quadros reais (H3). Estatística, figuras, respostas às hipóteses. | H1–H3 respondidas com figuras |
| 4 | 27/11 – 03/12 (em paralelo com a semana 3) | Relatório no README, slides e ensaio. | Entrega final em 04/12 |

Datas supõem aulas às sextas e entrega final em 04/12; ajustar se o calendário mudar.

## 10. Riscos e contingência

| Risco | Prevenção | Se acontecer |
| --- | --- | --- |
| Download do Kaggle falha ou o dataset é grande demais | Baixar na semana 0 e conferir o tamanho | Usar um subconjunto (registrar quantas imagens) ou o plano B (5.2) |
| Quadros reais muito comprimidos, sem grão visível | Escolher o arquivo de maior qualidade; testar 2–3 filmes antes | Trocar de filme; registrar critério de escolha |
| Fine-tuning sem GPU | Colab gratuito; recortes 64×64 | Reduzir iterações; reportar o orçamento usado |
| Wiener bloco a bloco com artefatos de borda | Janela de Hann e sobreposição de 50% | Aumentar a sobreposição; discutir no relatório |
| Atraso | Tarefas com critério de aceite | Cortar a análise extra antes do núcleo |

## 11. Decisões e justificativas

- **Por que granulação de filme?** É um ruído real e específico, com dataset próprio, e é colorido — o que dá uma pergunta de DSP clara (o espectro importa) e uma pergunta de IA clara (generalização de ruído branco para ruído colorido).
- **Por que o dataset do Kaggle e não o FilmGrain?** Mesmo modelo físico de grão, acesso imediato (sem pedido por e-mail), já em tons de cinza e com mais variedade de raios (32 contra 5).
- **Por que tons de cinza?** O dataset já é em cinza, os quadros reais são de filmes P&B e o grão está principalmente na luminância.
- **Por que 5 faixas de raio?** Os 32 raios dariam poucas imagens por valor no teste; 5 faixas de largura igual mantêm a análise por intensidade com amostras suficientes e são fáceis de explicar.
- **Por que Wiener com PSD medida?** É a resposta clássica ótima (no sentido do erro quadrático) para ruído aditivo colorido e estacionário. Se ele perder para a rede, a explicação provável é que o grão não é estacionário (depende da intensidade) — o que a análise extra testa.
- **Por que ajustar a DnCNN em vez de treinar do zero?** Cabe no orçamento de GPU do Colab e isola o efeito do tipo de ruído: mesma arquitetura, só muda o que ela viu no treino.
- **Por que validar em quadros reais sem gabarito?** O grão do dataset é sintético (modelo físico). Os quadros reais mostram se as conclusões valem no mundo real; sem gabarito, usamos métricas sem referência e inspeção visual.

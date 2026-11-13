# Plano de trabalho (backlog)

Execute na ordem. Cada tarefa só está feita quando o **critério de aceite** for verificado rodando o código.
Marque `[x]` ao concluir e anote o resultado em uma linha. Decisões novas vão para `docs/decisoes.md`.

Legenda de responsáveis (preencher): A = [nome], B = [nome], C = [nome], D = [nome].
"Faixa" = faixa de raio do grão (5 faixas, limites em `configs/config.yaml`).

---

## Semana 0 — 10/11 a 13/11

- [x] **T00 · Baixar o dataset** (humano, com conta no Kaggle). Feito: zip de 2,2 GB com MD5 igual ao do Kaggle, extraído em `dados/NeuralFilmGrainRendering/` (8.800 PNGs e 2 JSONs).
  Pelo site ou pela API: `pip install kaggle`, colocar o token em `~/.kaggle/kaggle.json` e rodar
  `kaggle datasets download -d gwilhermlsn/neuralfilmgrainrendering -p dados/ --unzip`.
  Opcional: pedir o FilmGrain (InterDigital) por e-mail para filmgrainmanagement@interdigital.com.
  *Aceite:* dados em `dados/`; tamanho e licença do Kaggle registrados em `docs/decisoes.md`.

- [x] **T01 · Esqueleto do repositório**. Feito: dependências instaladas e autoteste dos filtros ok (ruidosa 20,58 dB; passa-baixa 27,11 dB); `src/__init__.py` não foi necessário.
  Conferir `CLAUDE.md`, `.gitignore`, `requirements.txt`, `configs/config.yaml`. Criar `src/__init__.py` vazio se precisar.
  *Aceite:* `pip install -r requirements.txt` funciona; `python src/filtros.py` imprime o autoteste sem erro.

- [x] **T02 · Escolher os filmes reais**. Feito em 12/11: `dados/reais/candidatos.csv` com 3 escolhidos (Potemkin, Phantom of the Opera, Trader Thorne) e 2 reservas; 5 trechos de 20 s por filme em `dados/reais/trechos/`. Ressalva: o grão é claro no Potemkin, fraco no Phantom (aspecto de VHS) e o Trader Thorne é entrelaçado; mantidos por decisão do grupo.
  Usar o pacote `internetarchive` (`pip install internetarchive`; comando `ia`) para buscar na coleção `prelinger` filmes P&B em película, com grão visível e licença de domínio público. Listar 5 candidatos com URL, ano, formato e tamanho do maior arquivo disponível.
  *Aceite:* `dados/reais/candidatos.csv` com 5 filmes; o grupo escolhe 3.

- [x] **T03 · Introdução e Metodologia definidas no README (até 13/11, pedido do professor)**. Feito em 12/11: critérios de H1–H3 fixados, AED preenchida, checkpoint 1 só com fotografias.
  Fechar os critérios abertos das hipóteses H1–H3 e preencher a AED. A AED depende da parte de inspeção da T10, que fica adiantada para esta semana.
  *Aceite:* nenhum `[A preencher]` em Introdução e Metodologia; critério de cada hipótese sem ambiguidade; decisões em `docs/decisoes.md`.

## Semana 1 — 13/11 a 19/11

- [ ] **T10 · `src/dados.py`: leitura, faixas e divisão**
  Inspecionar o dataset e registrar em `docs/decisoes.md`: pastas e divisões existentes, nº de imagens limpas e granuladas, resolução, formato.
  Funções:
  - `listar_pares(raiz)` → DataFrame com `id_limpa`, `caminho_limpa`, `caminho_granulada`, `raio`, `faixa`, lendo o `hyperparameters.json` de cada pasta granulada (campos `img_name`, `seed`, `radius`).
  - `faixa_do_raio(raio)` → 0 a 4, pelos limites de `configs/config.yaml`.
  - `carregar_cinza(caminho)` → float64 0–255.
  - `dividir(df, semente=42)` → coluna `conjunto` (treino/ajuste/teste) **por `id_limpa`**; usar a divisão oficial (teste = `test`; ajuste = 15% das limpas de `train`), só com as fotografias enquanto `usar_sinteticas` for `false`. Salvar `dados/divisao.csv`.
  *Aceite:* nenhuma `id_limpa` em dois conjuntos (verificação automática no `__main__`); contagem por conjunto e faixa impressa; todas as faixas presentes no teste.

- [ ] **T11 · Plano B, só se T00 falhar**
  Gerar pares com o código em GPU de Newson et al. (via `dataset.py` do repositório Neural Film Grain Rendering) ou com `silvergrain[gpu]`, no Colab, sobre BSD68 + Set12 (github.com/cszn/DnCNN, pasta `testsets`), com raios entre 0,025 e 0,8, no mesmo formato (pasta limpa, pasta granulada, `hyperparameters.json`).
  *Aceite:* `src/dados.py` lê os pares gerados sem mudanças.

- [ ] **T12 · `src/espectro.py`: análise do grão (H1)**
  Funções: `psd_welch(img, bloco=64)` (janela de Hann, média de |DFT|²), `perfil_radial(psd)`, `planura_espectral(psd)`.
  No conjunto de ajuste, por faixa: PSD média do resíduo (granulada − limpa) e de um controle (ruído gaussiano branco com o mesmo desvio padrão, mesma semente, processado igual).
  Figuras: mapa da PSD (log, com `fftshift`) por faixa; perfis radiais das 5 faixas + controle no mesmo gráfico. Tabela: planura por faixa vs. controle e frequência de meia potência por faixa (critério da H1).
  Extra: desvio padrão do resíduo em função da intensidade da limpa (10 faixas de intensidade).
  *Aceite:* figuras em `resultados/figuras/`; tabela `resultados/h1_planura.csv`; frase de conclusão sobre H1 em `docs/decisoes.md`.

- [ ] **T13 · `src/wiener.py`: Wiener em frequência**
  `estimar_psds(pares_ajuste, faixa, bloco)` → (S_x, S_n); `wiener_blocos(img, S_x, S_n, bloco, escala=1.0)` com janela de Hann, sobreposição de 50% e overlap-add normalizado pela soma das janelas.
  *Aceite:* teste de sanidade no `__main__`: com S_n = 0 a saída é igual à entrada (erro máximo < 1e-6); em uma imagem do ajuste, PSNR do Wiener > PSNR da granulada.

- [ ] **T14 · `src/ajustar.py`: escolha de parâmetros**
  Para cada faixa e cada método clássico, testar a grade de `configs/config.yaml` no conjunto de ajuste e escolher o maior PSNR médio. Se o melhor ficar na borda da grade, ampliar a grade e repetir. Salvar `resultados/parametros.json`.
  *Aceite:* JSON com 4 métodos × 5 faixas; nenhum escolhido na borda (ou justificativa registrada).

## Semana 2 — 20/11 a 26/11

- [ ] **T20 · DnCNN pré-treinada no teste**
  Usar `src/dncnn.py` (já testado) com `pesos/dncnn_gray_blind.pth`.
  *Aceite:* roda em 3 imagens do teste e imprime PSNR antes/depois.

- [ ] **T21 · `src/treinar_dncnn.py` + `notebooks/finetuning_colab.ipynb`**
  Partir de `dncnn_gray_blind.pth`; recortes aleatórios 64×64 do conjunto de treino (todas as faixas misturadas), aumento com giros e espelhamentos, perda MSE, Adam lr 1e-4, lote 64. Validar no conjunto de ajuste a cada N iterações e salvar o melhor em `pesos/dncnn_grao.pth`. Registrar curva de treino (CSV + figura). Orçamento: até 1 h de GPU.
  *Aceite:* PSNR no ajuste da DnCNN ajustada > PSNR da pré-treinada; curva salva; orçamento usado registrado.

- [ ] **T22 · `src/avaliar.py`: avaliação completa no teste**
  Métodos: `granulada`, `media`, `mediana`, `passa_baixa`, `wiener`, `dncnn_pre`, `dncnn_ajustada`. Para cada (imagem granulada, método): PSNR, SSIM, tempo, com `raio` e `faixa`. Saída `resultados/resultados.csv` e `resultados/resumo.csv` (média e desvio por método e faixa). Aceitar `--limite N`.
  *Aceite:* CSV completo; resumo impresso; tempo total registrado.

## Semana 3 — 27/11 a 03/12

- [ ] **T30 · `src/reais.py`: quadros reais (H3)**
  Baixar os 3 filmes escolhidos (maior qualidade), extrair ~20 quadros por filme com `ffmpeg`, converter para cinza, recortar 512×512. Registrar `dados/reais/fontes.csv`.
  Métricas por quadro e método: ruído residual (`estimate_sigma` em regiões planas) e nitidez (variância do laplaciano em regiões de borda). Máscaras de regiões planas/bordas pelo gradiente da imagem original. Para o Wiener, usar a PSD da faixa cujo perfil radial mais se parece com o do grão real (medido em regiões planas).
  *Aceite:* `resultados/reais.csv`; ranking dos métodos; correlação de Spearman com o ranking do dataset.

- [ ] **T31 · `src/analise.py`: respostas às hipóteses**
  - H1: figura dos perfis radiais + tabela de planura.
  - H2: gráfico PSNR × faixa (uma linha por método) e tabela; Wilcoxon pareado entre melhor clássico e cada rede quando a diferença < 0,5 dB. Extra: PSNR × raio (32 valores).
  - H3: tabela dos rankings dataset vs. reais + Spearman.
  - Figura qualitativa: mesmo recorte com zoom em todos os métodos (uma faixa baixa e uma alta) e um quadro real.
  *Aceite:* cada hipótese com veredito (confirmada / refutada / inconclusiva) e a evidência em `docs/resultados.md`.

## Reta final — em paralelo com a semana 3, até a entrega em 04/12

- [ ] **T40 · Relatório e slides** (humano, com apoio do Claude Code para tabelas e figuras)
  O relatório é o `README.md`, na estrutura exigida pela disciplina: preencher AED, Resultados, Discussão e Conclusão, hoje marcados com `[A preencher]`.
  *Aceite:* figuras finais em `resultados/figuras/`; números do relatório batem com `resultados/resumo.csv`.

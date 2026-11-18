# CLAUDE.md — Seminário INF0413: remoção de granulação de filme

Contexto fixo do projeto. Leia antes de qualquer tarefa. Detalhes em `docs/` (leia sob demanda):
`docs/proposta.md` (proposta completa), `docs/plano.md` (backlog com critérios de aceite),
`docs/historico.md` (por que chegamos neste tema).

## O projeto em 5 linhas

- Disciplina: INF0413 — Processamento Digital de Sinais e Imagens (UFG). Seminário em grupo, 4 pessoas.
- Tema: **remover a granulação de filme** de imagens, comparando **filtros clássicos** (DSP) e **redes neurais**.
- Pergunta: o grão de filme não é ruído branco. Quando um filtro clássico desenhado a partir do espectro do grão basta, e quando uma rede neural compensa?
- Dados: **Neural Film Grain Rendering Dataset** (Lesné et al., 2025; Kaggle, acesso livre), pares limpo/granulado em tons de cinza com raio do grão conhecido, + **quadros reais** de filmes antigos em domínio público (Prelinger Archives, Internet Archive), sem gabarito. O FilmGrain Dataset (InterDigital) é opcional.
- Entrega final: relatório (o próprio `README.md`) com tabelas, figuras e resposta às hipóteses H1–H3, em 04/12/2026. São 3 apresentações até lá, uma por checkpoint. Introdução e Metodologia precisam estar definidas no README até 13/11/2026 (pedido do professor).

## Hipóteses (critério definido antes dos resultados)

- **H1 — o grão é ruído colorido:** o resíduo (granulado − limpo) tem espectro de potência não plano; a planura espectral é menor que a de um ruído gaussiano branco processado igual, em todas as faixas, e a frequência de meia potência do perfil radial cai pelo menos 10% da faixa 0 para a faixa 4.
- **H2 — descompasso de ruído:** a DnCNN pré-treinada em ruído branco perde para o melhor clássico em ≥ 3 das 5 faixas de raio; depois de ajustada (fine-tuning) no dataset, vence todos os clássicos nas 5. Decide o PSNR médio por faixa (SSIM só como complemento); diferença < 0,5 dB só conta com Wilcoxon pareado p < 0,05.
- **H3 — vale no mundo real:** em quadros reais, o ranking dos 6 métodos pela média das posições em ruído residual (menor é melhor) e nitidez (maior é melhor) tem Spearman ≥ 0,8 com o ranking por PSNR médio no teste do dataset.

Critérios fixados em 12/11/2026, antes de qualquer resultado (ver `docs/decisoes.md`).

Resultado que refuta uma hipótese é resultado válido: reporte como está, nunca ajuste o critério depois.

## Métodos (escopo fechado — não adicionar sem pedir)

| Família | Método | Arquivo |
| --- | --- | --- |
| Espacial | Média k×k, mediana k×k | `src/filtros.py` |
| Frequência (DFT 2D) | Passa-baixa gaussiano | `src/filtros.py` |
| Frequência (DFT 2D) | Wiener com espectro do grão medido (bloco a bloco) | `src/wiener.py` |
| Rede | DnCNN cega pré-treinada (KAIR, ruído branco) | `src/dncnn.py` |
| Rede | DnCNN ajustada no dataset (fine-tuning, Colab) | `src/treinar_dncnn.py` |

Trabalhamos em **tons de cinza** em todo o projeto (o dataset já é em cinza).
**Faixas de raio:** os grãos do dataset têm 32 raios entre 0,025 e 0,8. Agrupamos em 5 faixas de largura igual,
limites `[0.025, 0.18, 0.335, 0.49, 0.645, 0.8]` (em `configs/config.yaml`). "Nível" no código = faixa de raio.

## Estrutura do repositório

```
seminario-granulacao/
├── CLAUDE.md            este arquivo
├── README.md            relatório do seminário, na estrutura exigida pela disciplina
├── requirements.txt
├── docs/                proposta, plano (backlog), histórico, decisões
├── configs/             parâmetros em YAML (grades de ajuste, treino)
├── src/
│   ├── dados.py         leitura do dataset (hyperparameters.json), faixas de raio, divisão, quadros reais
│   ├── espectro.py      PSD 2D (Welch), perfil radial, planura espectral   (H1)
│   ├── filtros.py       média, mediana, passa-baixa gaussiano   [já existe, testado]
│   ├── wiener.py        Wiener em frequência com PSD medida
│   ├── dncnn.py         arquitetura + carregar/aplicar pesos   [já existe, testado]
│   ├── treinar_dncnn.py fine-tuning (roda no Colab)
│   ├── ajustar.py       escolha de parâmetros dos clássicos no conjunto de ajuste
│   ├── avaliar.py       PSNR/SSIM/tempo no teste -> resultados/resultados.csv
│   ├── reais.py         métricas sem referência nos quadros reais (H3)
│   ├── analise.py       tabelas e figuras finais
│   └── fluxograma.py    gera o fluxograma do README (resultados/figuras/fluxograma.png)
├── notebooks/           Colab do fine-tuning e explorações
├── dados/               NÃO versionado (dataset do Kaggle, quadros reais)
├── pesos/               NÃO versionado (pesos da DnCNN)
└── resultados/          CSVs e figuras (versionar só os finais, leves)
```

## Comandos

```bash
pip install -r requirements.txt
python src/filtros.py                 # teste rápido dos filtros
python src/dncnn.py                   # teste rápido da DnCNN (precisa de pesos/)
python src/avaliar.py --limite 3      # avaliação rápida em 3 imagens
python src/avaliar.py                 # avaliação completa
```

Sempre rodar **a partir da raiz do repositório**. Pesos da DnCNN:
`curl -L -o pesos/dncnn_gray_blind.pth https://github.com/cszn/KAIR/releases/download/v1.0/dncnn_gray_blind.pth`

## Regras invioláveis (metodologia)

1. **Divisão por imagem limpa:** todas as versões granuladas de uma mesma imagem limpa (20 por imagem no dataset) ficam no mesmo conjunto (treino, ajuste ou teste). Sem isso há vazamento. O dataset traz divisão oficial (pastas `train`/`test`): usar a oficial e tirar o ajuste do treino. Os nomes de arquivo se repetem entre `train` e `test` sem serem a mesma imagem, então `id_limpa` precisa incluir o conjunto. As granuladas vêm em RGB com R=G=B: usar um canal. Por enquanto, só as fotografias (481×321 ou 321×481); as sintéticas (512×512) ficam de fora (`usar_sinteticas: false` em `configs/config.yaml`).
2. **Ajuste só no conjunto de ajuste.** Parâmetros dos clássicos, PSD do Wiener e escolha de época da rede nunca usam o teste.
3. **Semente fixa** (`SEMENTE = 42` em `configs/`) para divisão, recortes e treino. Registrar a divisão em `dados/divisao.csv`.
4. **Imagens em float64, escala 0–255.** Converter antes de qualquer conta. Cortar em [0, 255] **só a saída**, antes das métricas.
5. **Métricas:** `skimage.metrics` com `data_range=255`. Uma linha por (imagem granulada, método) em `resultados/resultados.csv`, com `raio`, `faixa`, `psnr`, `ssim`, `tempo_s`. Incluir sempre o método `granulada` (entrada sem filtro) como referência.
6. **Filtros na DFT:** montar com `np.fft.fftfreq` (sem shift). `fftshift` só para visualizar.
7. **Quadros reais:** usar o arquivo de **maior qualidade** do Internet Archive; compressão forte apaga o grão. Só filmes marcados como domínio público. Nada de novelas ou filmes protegidos por direitos autorais.
8. Não versionar `dados/`, `pesos/` nem arquivos grandes (> 5 MB). Exceções em `dados/`: `divisao.csv`, `reais/fontes.csv` e `reais/candidatos.csv`, que são leves e necessários para reproduzir o trabalho.

## Convenções de código

- Python 3.10+. Nomes de funções, variáveis e comentários **em português**, sem acentos nos identificadores.
- Funções pequenas e puras; I/O só nos `if __name__ == '__main__':` e em `dados.py`.
- Cada script aceita `--limite N` para teste rápido.
- Type hints e docstring de uma linha nas funções públicas.
- Dependências só as de `requirements.txt`; pedir antes de adicionar outra.
- Figuras com matplotlib, salvas em `resultados/figuras/` em PNG 150 dpi, com eixos rotulados e unidades.

## Como trabalhar neste repositório

- Pegue a próxima tarefa em `docs/plano.md`, na ordem. Cada tarefa tem **critério de aceite**: só considere feita quando ele for verificado (rode o código).
- Antes de mudar método, métrica ou divisão de dados, **pergunte**. Registre decisões em `docs/decisoes.md` (data, decisão, motivo).
- Ao terminar uma tarefa: marque `[x]` em `docs/plano.md`, rode o teste rápido e proponha um commit com mensagem curta em português.
- Explique escolhas técnicas com o porquê: o grupo apresenta para o professor e precisa justificar cada decisão.
- O `README.md` é o relatório avaliado: não mudar as seções do modelo da disciplina (Equipe, Apresentações, Resumo em até 10 orações, Introdução, Metodologia, Resultados, Discussão, Conclusão, Referências em ABNT). Resultados, Discussão e Conclusão só com números verificados em `resultados/`.
- Dataset principal: Kaggle `gwilhermlsn/neuralfilmgrainrendering` (precisa de conta gratuita no Kaggle). O FilmGrain (InterDigital, pedido por e-mail) é opcional, para uma validação extra se chegar a tempo.

## Estado atual (atualize ao fim de cada sessão)

- [x] Tema convergido para granulação de filme (10/11/2026), após retorno do professor.
- [x] Dataset principal trocado para o Neural Film Grain Rendering (Kaggle, acesso livre) em 10/11/2026.
- [x] `src/filtros.py` e `src/dncnn.py` testados (vindos da versão anterior do projeto).
- [x] Dataset baixado, extraído em `dados/NeuralFilmGrainRendering/` e inspecionado: metade das imagens é sintética, ver `docs/decisoes.md`.
- [x] Critérios de H1–H3 fixados (12/11/2026).
- [x] Checkpoint 1 usa só as fotografias (12/11/2026). O uso do dataset inteiro, com as sintéticas, será avaliado para o checkpoint 2.
- [x] Checkpoint 1 (13/11/2026): Introdução e Metodologia fechadas no README; link dos slides em Apresentações.
- [x] T02: filmes reais escolhidos (Potemkin, Phantom of the Opera, Trader Thorne), trechos extraídos, recortes 256×256 (12/11/2026).
- [ ] Demais tarefas: ver `docs/plano.md` (próxima: T10, `src/dados.py`).

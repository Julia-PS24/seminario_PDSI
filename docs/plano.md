# Plano de trabalho — notebooks

O relatório `../readme.md` contém a metodologia. `decisoes.md` registra os critérios fixados. Cada tarefa só é concluída após executar o notebook e conferir o aceite. Veja `../notebooks/README.md` para o fluxo Colab/Jupyter. Notebooks de `../checkpoints/` e `../notebooks/exploracao/` são históricos.

## Checkpoint 1 — concluído

- [x] Tema, dataset, filmes, Introdução, Metodologia e critérios H1–H3 definidos.
- [x] Dataset acessado pelo KaggleHub; notebook exploratório de filtros e Wiener apresentado. Os resultados usam amostras de `train` e são preliminares.

## Checkpoint 2 — resultados parciais

- [x] **01 Dados e divisão** (`notebooks/01_dados/`): obter dataset via KaggleHub, indexar pares e raios, usar fotografias, preservar `test` oficial e tirar 15% das limpas de `train` para ajuste (semente 42). Exportar `dados/divisao.csv` e manifesto com caminhos relativos. **Aceite:** nenhuma limpa em dois conjuntos; contagens por conjunto/faixa; cinco faixas no teste; versão registrada.
- [x] **02 Espectro e H1** (`notebooks/02_espectro/`): no ajuste, PSD de Welch do resíduo e controle branco de igual desvio, perfis radiais, planura e meia potência. Exportar `resultados/h1_planura.csv`, figuras e PSDs para Wiener. **Aceite:** amostras por faixa, gráficos rotulados e veredito preliminar com números verificados.
- [x] **03 Clássicos e Wiener** (`notebooks/03_classicos/`): média, mediana, passa-baixa gaussiano na DFT 2D e Wiener com PSD do ajuste. Calibrar grades só no ajuste; ampliar quando o ótimo cair na borda ou justificar. Exportar `resultados/parametros.json` e métricas de ajuste. **Aceite:** identidade do Wiener com ruído zero; parâmetros rastreáveis; comparação pareada nas mesmas imagens.
- [x] **04 DnCNN** (`notebooks/04_dncnn/`): obter pesos KAIR sem versioná-los; medir pré-treinada; ajustar no treino e escolher ponto pelo ajuste. Salvar curva, tempo e métricas. **Aceite:** execução e contagens registradas; comparação pré/ajustada no ajuste; pesos persistidos fora do Git.
- [x] **05 Avaliação sintética** (`notebooks/05_avaliacao/`): avaliar granulada e métodos disponíveis nas mesmas imagens de `test`, com PSNR, SSIM e tempo. Exportar `resultados/resultados.csv`, `resultados/resumo.csv` e figuras. **Aceite:** uma linha por imagem/método, contagens conferidas, parâmetros documentados. Se a rede ajustada faltar, identificar o resultado como parcial e não declarar H2 final.
- [x] Preparar slides do checkpoint 2 usando somente CSVs e figuras verificados; informar protocolo, amostras, resultados preliminares e pendências.

## Após o checkpoint 2

- [x] **06 Quadros reais e H3** (`notebooks/06_reais/`): registrar fontes e hashes em `dados/reais/fontes.csv` (24 quadros, 8 por filme, recorte `256×256`), aplicar regra objetiva de seleção de faixa via Parseval sobre PSD congelada (+ sensibilidade faixa 2 fixa), medir ruído residual e nitidez, comparar rankings por Spearman. **Aceite:** `resultados/h3_reais.csv` (168 linhas), `resultados/h3_resumo.csv`, `resultados/06_execucao.json`, `h3_ranking.png` e `qualitativo_reais.png` auditados.
- [x] **06b Sensibilidade de H3** (`notebooks/06_reais/06b_sensibilidade.ipynb`, 03/12/2026, análise complementar feita após os resultados): repetir o ranking com cada faixa fixa (0 a 4) nos clássicos e diagnosticar a régua de seleção de faixa nos 300 pares de ajuste. **Aceite:** quadros com SHA-256 idêntico a `fontes.csv`; reprodução de `h3_reais.csv` na faixa 0 com diferença zero e do $\rho$ da faixa 2 de `06_execucao.json`; `resultados/h3_sensibilidade.csv`, `h3_regua.csv`, `06b_execucao.json` e `h3_regua_sensibilidade.png` gerados.
- [x] **07 Benchmark justo e custo computacional** (`notebooks/07_benchmark/`): medir todos os 6 métodos na mesma CPU (25 imagens estratificadas do teste, warmup + repetições) e DnCNN em GPU DirectML (`batch=1` e `batch=8`) com sincronização `.cpu().numpy()`; calcular parâmetros, MACs/FLOPs, escalabilidade e amortização. **Aceite:** `resultados/benchmark_tempo.csv`, `resultados/benchmark_custo.json`, `resultados/07_execucao.json`, `benchmark_pareto.png` e `benchmark_tradeoff.png` auditados.
- [x] Análise final de H1–H3: aplicar critérios fixados (H1 confirmada, H2 confirmada, H3 refutada com $\rho = -0{,}4058$) e produzir figuras qualitativas e de trade-off.
- [x] Relatório e guia para slides finais: atualizar somente o conteúdo das seções existentes em `../readme.md`, conferir todos os números com `resultados/` e criar `docs/relatorio_checkpoint3.md`. Entrega prevista: 04/12/2026.

Não mude divisão, hipóteses, métricas ou métodos sem decisão do grupo registrada em `decisoes.md`. Não marque tarefa concluída com base só em código escrito ou outputs antigos. Cada saída deve indicar notebook produtor, versão do dataset, semente, parâmetros e tamanho da amostra. Leia `../AGENTS.md` antes de editar.

## Implementação disponível em 18/11/2026

Os cinco notebooks numerados foram escritos e os outputs começam vazios. Verificada sintaxe de todas as células, identidade numérica do Wiener para blocos 32/64 (erro < 1e-6) e integração de espectro/ajuste clássico com dados artificiais temporários, descartados após o teste. Não foram executados download completo, treino PyTorch nem avaliação no dataset real. As tarefas acima seguem pendentes até as execuções humanas e inspeção dos artefatos.

## Histórico de evidências em 22/11/2026 — antes do teste

O parágrafo anterior descreve o estado na implementação inicial. Desde então, o grupo executou as etapas e gerou os artefatos abaixo:

- Análise espectral: `resultados/h1_planura.csv` contém 300 pares de ajuste. A planura é menor que a do controle nas cinco faixas; a frequência de meia potência cai 56,52% entre as faixas 0 e 4. Os critérios de H1 foram satisfeitos nesse conjunto.
- Segunda calibração: `resultados/ajuste_classicos.csv`, `parametros.json` e `03_execucao.json` registram a grade ampliada e os mesmos 300 pares. Wiener tem o maior PSNR de ajuste entre os clássicos nas cinco faixas, mas há seis escolhas na borda. A calibração ainda não está encerrada.
- DnCNN: `resultados/dncnn_curva.csv` e `04_execucao.json` registram 2.000 passos via DirectML; melhor validação no passo 1.700, de 20,32 para 25,33 dB. Treinamento: 1.261,46 s; validação: 319,66 s. Não são métricas de teste.
- Avaliação final: bloqueada pela verificação das bordas; H2 permanece pendente. H3 ainda exige a etapa dos filmes reais.

Atualização após a terceira rodada: mediana 13/15 foi verificada, com ótimos internos em 11/13 nas faixas 3/4. A referência sem filtragem superou os clássicos na faixa 0. O grupo aprovou em 22/11/2026 a justificativa dos quatro limites restantes e o congelamento dos parâmetros para o checkpoint 2. Próximo passo: executar 05 e inspecionar os CSVs de teste antes de escrever conclusões de H2. Não repetir 01–04 nem recalibrar a partir do desempenho no teste.

## Estado atual do checkpoint 2

As etapas 01–05 foram executadas. A avaliação de 22/11/2026 contém 14.000 registros, sete casos nos mesmos 2.000 pares de teste, sem duplicações ou métricas ausentes. Os registros conferem com a divisão e os parâmetros/pesos inspecionados. H1 e H2 satisfizeram os critérios no dataset; H3 permanece pendente. O relatório da raiz foi atualizado e `relatorio_checkpoint2.md` apresenta a evolução e a comunicação dos resultados para revisão humana.

Faltam a validação do texto e das figuras pela equipe, a preparação dos slides, seu link em Apresentações e o versionamento dos materiais aprovados. Não repetir a calibração com base nos resultados do teste. As seções históricas acima descrevem estados anteriores, não bloqueios atuais.

## Estado final — Checkpoint 3 pronto (02/12/2026)

Todas as sete etapas (`01_dados` a `07_benchmark`) foram executadas de cima para baixo e auditadas sem recalibração pós-teste:

- **H1 confirmada** (`02_espectro`): planura do grão (0,7190 → 0,1743) < controle branco (~0,9999) nas 5 faixas; queda de 56,52% na meia potência entre as faixas 0 e 4.
- **H2 confirmada** (`05_avaliacao`): Wiener venceu os clássicos nas 5 faixas (23,434 dB); DnCNN pré perdeu para Wiener em 4/5 faixas (20,537 dB); DnCNN ajustada venceu todos nas 5 faixas (+1,501 a +2,012 dB; 25,200 dB e SSIM 0,6662).
- **H3 refutada** (`06_reais`): em 24 quadros reais dos 3 filmes, Spearman $\rho = -0{,}4058$ ($p = 0{,}4247$; sensibilidade faixa 2 fixa $\rho = 0{,}0$, $p = 1{,}0$), evidenciando *domain shift* nos transfers MPEG2/VHS.
- **Benchmark justo concluído** (`07_benchmark`): na mesma CPU (`Ryzen 5 4600G`), `dncnn_ajustada` (724,47 ms) é 13,5× mais lenta que Wiener (53,82 ms) e exige 205,64 GFLOPs (665.921 parâmetros); na GPU `RX 7600` (DirectML), cai para 19,36 ms (`b=1`) e 18,49 ms/img (`b=8`), amortizando os 26,35 min de treino em ~45–46 mil quadros (~31–32 min de vídeo 24 fps).

O relatório da raiz (`../readme.md`), o guia de slides (`relatorio_checkpoint3.md`) e os READMEs de apoio estão atualizados. Resta apenas montar os slides finais usando `relatorio_checkpoint3.md` e inserir o link do Checkpoint 3 em `../readme.md` antes da apresentação de 04/12/2026.

**Atualização de 03/12/2026.** A análise complementar `06b_sensibilidade` mostrou que H3 é refutada com qualquer faixa fixa ($\rho$ de $-0{,}41$ a $0{,}00$) e que a regra de seleção de faixa comparava medidas diferentes: o `estimate_sigma` capta só 13–19% do grão colorido. O grão fino dos quadros reais é cerca de 2,4× mais fraco que o da faixa 0 sintética, e não mais de uma ordem de grandeza. `../readme.md`, `relatorio_checkpoint3.md` (com um slide novo e cuidados para a apresentação) e as instruções de reprodução, que ainda citavam `src/`, foram corrigidos. Depois, `../readme.md` foi reduzido ao limite de 5 páginas da disciplina (A4, 11 pt, espaço simples, margens de 2,5 cm); a versão completa ficou em `relatorio_estendido.md`. Pendentes: o link dos slides do Checkpoint 3, a conferência da contagem de páginas no editor da equipe e o push dessas mudanças, a combinar com o Gustavo.

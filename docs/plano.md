# Plano de trabalho — notebooks

O relatório `../readme.md` contém a metodologia. `decisoes.md` registra os critérios fixados. Cada tarefa só é concluída após executar o notebook e conferir o aceite. Veja `../notebooks/README.md` para o fluxo Colab/Jupyter. Notebooks de `../checkpoints/` e `../notebooks/exploracao/` são históricos.

## Checkpoint 1 — concluído

- [x] Tema, dataset, filmes, Introdução, Metodologia e critérios H1–H3 definidos.
- [x] Dataset acessado pelo KaggleHub; notebook exploratório de filtros e Wiener apresentado. Os resultados usam amostras de `train` e são preliminares.

## Checkpoint 2 — resultados parciais

- [ ] **01 Dados e divisão** (`notebooks/01_dados/`): obter dataset via KaggleHub, indexar pares e raios, usar fotografias, preservar `test` oficial e tirar 15% das limpas de `train` para ajuste (semente 42). Exportar `dados/divisao.csv` e manifesto com caminhos relativos. **Aceite:** nenhuma limpa em dois conjuntos; contagens por conjunto/faixa; cinco faixas no teste; versão registrada.
- [ ] **02 Espectro e H1** (`notebooks/02_espectro/`): no ajuste, PSD de Welch do resíduo e controle branco de igual desvio, perfis radiais, planura e meia potência. Exportar `resultados/h1_planura.csv`, figuras e PSDs para Wiener. **Aceite:** amostras por faixa, gráficos rotulados e veredito preliminar com números verificados.
- [ ] **03 Clássicos e Wiener** (`notebooks/03_classicos/`): média, mediana, passa-baixa gaussiano na DFT 2D e Wiener com PSD do ajuste. Calibrar grades só no ajuste; ampliar quando o ótimo cair na borda ou justificar. Exportar `resultados/parametros.json` e métricas de ajuste. **Aceite:** identidade do Wiener com ruído zero; parâmetros rastreáveis; comparação pareada nas mesmas imagens.
- [ ] **04 DnCNN** (`notebooks/04_dncnn/`): obter pesos KAIR sem versioná-los; medir pré-treinada; ajustar no treino e escolher ponto pelo ajuste. Salvar curva, tempo e métricas. **Aceite:** execução e contagens registradas; comparação pré/ajustada no ajuste; pesos persistidos fora do Git.
- [ ] **05 Avaliação sintética** (`notebooks/05_avaliacao/`): avaliar granulada e métodos disponíveis nas mesmas imagens de `test`, com PSNR, SSIM e tempo. Exportar `resultados/resultados.csv`, `resultados/resumo.csv` e figuras. **Aceite:** uma linha por imagem/método, contagens conferidas, parâmetros documentados. Se a rede ajustada faltar, identificar o resultado como parcial e não declarar H2 final.
- [ ] Preparar slides do checkpoint 2 usando somente CSVs e figuras verificados; informar protocolo, amostras, resultados preliminares e pendências.

## Após o checkpoint 2

- [ ] Quadros reais e H3: registrar fontes e tempos, medir ruído residual e nitidez, comparar rankings. Pode ser seção de `05_avaliacao` ou notebook `06_reais`, documentado antes de criar.
- [ ] Análise final de H1–H3: aplicar critérios fixados, inclusive para hipóteses refutadas ou inconclusivas, e produzir figuras qualitativas.
- [ ] Relatório e slides finais: atualizar somente o conteúdo das seções existentes em `../readme.md` e conferir números com `resultados/`. Entrega prevista: 04/12/2026.

Não mude divisão, hipóteses, métricas ou métodos sem decisão do grupo registrada em `decisoes.md`. Não marque tarefa concluída com base só em código escrito ou outputs antigos. Cada saída deve indicar notebook produtor, versão do dataset, semente, parâmetros e tamanho da amostra. Leia `../AGENTS.md` antes de editar.

## Implementação disponível em 18/11/2026

Os cinco notebooks numerados foram escritos e os outputs começam vazios. Verificada sintaxe de todas as células, identidade numérica do Wiener para blocos 32/64 (erro < 1e-6) e integração de espectro/ajuste clássico com dados artificiais temporários, descartados após o teste. Não foram executados download completo, treino PyTorch nem avaliação no dataset real. As tarefas acima seguem pendentes até as execuções humanas e inspeção dos artefatos.

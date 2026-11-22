# 05 — Avaliação e consolidação

## Estado atual — checkpoint 2

Avaliação concluída em 22/11/2026, com 14.000 linhas e sete casos nos mesmos 2.000 pares de teste. `resultados.csv`, `resumo.csv`, `h2_comparacoes.csv` e `05_execucao.json` foram gerados e inspecionados. H2 satisfaz o critério no dataset; H3 ainda depende dos filmes reais. O bloqueio descrito abaixo é histórico e foi resolvido pela justificativa aprovada.

Veja também o [relatório descritivo para a equipe](../../docs/relatorio_checkpoint2.md).


## Justificativa aprovada em 22/11/2026

Após a inspeção da terceira rodada, o grupo autorizou registrar `JUSTIFICATIVA_BORDAS` e encerrar a calibração para o checkpoint 2. Permanecem limites somente na faixa 0, onde todos os clássicos testados ficaram abaixo da referência sem filtragem no ajuste. Os limites e a busca finita são explicitados na justificativa; os filtros mantêm suas saídas próprias e a entrada continua como método de referência.

A justificativa está vinculada ao hash de `resultados/parametros.json`; uma mudança nesse arquivo exige revisar a decisão antes de avaliar. Execute o notebook 05 desde o início com `LIMITE_POR_FAIXA = None`. A justificativa aprovada permite superar o bloqueio correspondente, mas não garante que toda a avaliação já tenha sido executada. As checagens de divisão, espectros e pesos continuam ativas. A seção seguinte registra o estado anterior à aprovação.

## Histórico — bloqueio anterior à aprovação

A execução permanece bloqueada pela verificação de ótimos na borda da segunda calibração. O aviso não invalida as métricas já obtidas no ajuste; impede que sejam usadas como uma calibração encerrada sem inspeção ou justificativa. Não há conclusão final de H2 disponível nos artefatos inspecionados.

Para o checkpoint, apresentar os resultados espectrais de H1 e os resultados de calibração/validação dos clássicos e da DnCNN com esse escopo explícito. `resultados/h1_planura.csv` mostra planura menor que o controle nas cinco faixas e redução de 56,52% na frequência de meia potência entre as faixas extremas, satisfazendo H1 no ajuste. Os resultados de H2 devem aguardar parâmetros congelados, execução no teste e comparações pareadas. H3 depende dos filmes reais.

Este notebook consolida **arquivos de resultados**, não código dos outros notebooks. Lê manifestos, parâmetros e métricas produzidos nas etapas anteriores; executa ou reúne a avaliação pareada no teste, com PSNR, SSIM, ganho sobre a granulada e tempo por método/faixa. Gera `resultados/resultados.csv`, `resultados/resumo.csv` e figuras finais. O relatório da raiz e os slides usam essas saídas verificadas.

Antes de comparar, conferir que os métodos foram avaliados nas mesmas imagens, que nenhum parâmetro foi escolhido no teste, que as contagens batem e que tempo de CPU e GPU está identificado. A análise de quadros reais (H3) entra aqui em uma seção própria ou em um notebook posterior, sem reescrever os resultados sintéticos.

Notebook implementado: `05_avaliacao_e_figuras.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução desta etapa foi concluída e as saídas verificadas; a interpretação final continua sujeita à revisão humana da equipe.

## Dispositivo e pesos da DnCNN

A seleção de dispositivo segue o notebook 04: CUDA quando disponível, DirectML no Windows quando instalado e disponível, ou CPU. As opções locais `PDSI_BACKEND` e `PDSI_GPU_INDEX` também se aplicam aqui. Consulte o [guia de ambiente e GPU da etapa 04](../04_dncnn/README.md#gpu-e-ambiente-de-execução). No Jupyter/IDE local preparado para Radeon, selecione `.venv-directml\Scripts\python.exe` e reinicie o kernel antes de executar as células.

Disponibilize `pesos/dncnn_grao.pth` e o registro `resultados/04_execucao.json` da mesma execução de treinamento. O notebook verifica o hash dos pesos e da divisão. Os pesos são carregados por CPU e transferidos ao dispositivo escolhido, permitindo avaliar no Windows ou no Colab. A adaptação do código e os outputs verificados podem ser versionados normalmente; ambientes virtuais e pesos grandes continuam fora do Git.

Os resultados identificam o dispositivo usado por método. Interprete os tempos considerando o hardware e o backend: DirectML pode executar operações não suportadas na CPU. O teste de um passo da DnCNN passou em DirectML e CPU; isso não substitui a execução da avaliação completa no dataset.

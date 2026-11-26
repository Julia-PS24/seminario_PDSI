# 04 — DnCNN

## Estado atual — checkpoint 2

Treinamento concluído em 2.000 passos via DirectML; melhor checkpoint no passo 1.700. A avaliação posterior no teste, em 05, atingiu 25,200 dB de PSNR médio e SSIM 0,6662 para a rede ajustada.

Veja também o [relatório descritivo para a equipe](../../docs/relatorio_checkpoint2.md).


## Histórico — resultado de validação antes do teste

`resultados/dncnn_curva.csv` e `04_execucao.json` registram uma execução de 2.000 passos com DirectML (`privateuseone:0`). O PSNR médio no ajuste passou de 20,32 dB na rede pré-treinada para 25,33 dB no melhor ponto, passo 1.700: ganho de 5,01 dB. O passo final alcançou 25,12 dB; os pesos salvos correspondem ao melhor ponto de validação.

Foram registrados 1.261,46 segundos de treinamento e 319,66 segundos de validação. A média de ajuste do Wiener calibrado foi 23,62 dB, contra 25,33 dB da rede ajustada, nos mesmos 300 pares. A seleção de parâmetros e do checkpoint utiliza esse conjunto; a comparação é preliminar e não confirma H2. Ainda é necessário avaliar por faixa no teste e aplicar o critério estatístico previsto.

Entrada: divisão de `01_dados`, dataset via KaggleHub e pesos KAIR obtidos na sessão ou em armazenamento persistente. Avaliar a rede pré-treinada e ajustar a mesma arquitetura no conjunto de treino, escolhendo o ponto pelo conjunto de ajuste.

Saídas previstas: curva de treino e métricas leves em `resultados/`; pesos `.pth` permanecem fora do Git. Registrar CPU/GPU, tempo, semente, número de iterações e local dos pesos. No Colab, salvar pesos em Drive ou baixá-los antes de encerrar a sessão.

Notebook implementado: `04_dncnn.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução desta etapa foi concluída e as saídas verificadas; a interpretação final continua sujeita à revisão humana da equipe.

## GPU e ambiente de execução

O notebook escolhe CUDA quando disponível; no Windows sem CUDA, tenta DirectML; caso o pacote DirectML não esteja instalado ou não haja adaptadores disponíveis, usa CPU. Confira o dispositivo impresso antes de iniciar o treinamento. No Colab, ative um ambiente com GPU e reinicie a execução desde o início.

Para Radeon no Windows, use um ambiente compatível com `torch-directml`. No ambiente local preparado para este projeto, selecione no Jupyter/IDE o interpretador `.venv-directml\Scripts\python.exe` (Python 3.11) e reinicie o kernel. A `.venv` anterior pode conter somente PyTorch para CPU. O ambiente virtual fica fora do Git; os notebooks compartilhados não fixam um modelo de placa.

Opcionalmente, defina as variáveis de ambiente `PDSI_BACKEND` (`auto`, `cuda`, `directml` ou `cpu`) e `PDSI_GPU_INDEX` (índice do adaptador, começando em 0) antes da célula de seleção de dispositivo. Sem configuração local, o modo é `auto` e o índice é 0. Para DirectML, os nomes dos adaptadores são impressos. Um pedido explícito de DirectML sem o pacote instalado gera erro, em vez de trocar silenciosamente para CPU.

Antes do experimento, o notebook verifica um passo de cálculo, gradientes e atualização com Adam. Esse teste passou na Radeon RX 7600 via DirectML e em CPU; o treinamento e o teste posteriores estão registrados em `resultados/04_execucao.json` e `05_execucao.json`. No teste DirectML, uma operação do Adam emitiu aviso de execução na CPU, o que pode afetar o desempenho.

O treinamento usa até 2.000 passos de 64 recortes aleatórios, com validação a cada 100 passos. Interrompe ao atingir aproximadamente 3.600 segundos acumulados de treinamento; a validação é contabilizada separadamente e aumenta o tempo total. Os pesos do melhor ponto no ajuste são salvos em `pesos/dncnn_grao.pth`, como tensores em CPU para permitir carregamento em outro dispositivo. Preserve esse arquivo antes de encerrar uma sessão do Colab.

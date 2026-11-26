# Instruções para agentes — Seminário INF0413

Leia este arquivo antes de trabalhar. O projeto investiga remoção de granulação de filme, comparando média, mediana, passa-baixa gaussiano na DFT, Wiener com espectro medido, DnCNN pré-treinada e DnCNN ajustada. O relatório avaliado é `readme.md`. Sua estrutura de seções deve ser preservada; nesta reorganização, seu conteúdo permanece intocado.

Ao encerrar cada tarefa, aplique `.agents/skills/revisar-documentacao/SKILL.md`: avalie se a documentação precisa ser atualizada e consulte o usuário antes de editá-la. A skill é local ao repositório e temporária.

## Onde obter contexto

1. Leia `docs/README.md` para escolher apenas os documentos necessários à tarefa.
2. Para método e critérios, consulte `readme.md` (Metodologia), `docs/proposta.md` e `docs/decisoes.md`. Havendo divergência, registre-a e não invente uma terceira regra. Os critérios H1–H3 foram fixados antes dos resultados.
3. Leia `notebooks/README.md` e o README da etapa que vai trabalhar. Consulte `resultados/README.md` antes de produzir números ou figuras.
4. `docs/plano.md` é o backlog; `checkpoints/` é histórico de apresentações, não é o pipeline atual.

## Fluxo de trabalho obrigatório

- Toda exploração, implementação de métodos, treinamento, análise e avaliação experimental deve ficar em `.ipynb`. Não crie novos scripts `.py` para essas atividades. `arquivo/` guarda código antigo para consulta, sem autoridade sobre a metodologia atual.
- Os notebooks são etapas separadas. Não compartilham variáveis em memória nem exigem um notebook gigante. Cada etapa obtém seus dados ou lê artefatos salvos pela anterior e grava saídas documentadas em `resultados/`. O notebook de avaliação lê esses artefatos e produz tabelas e figuras para o relatório e os slides.
- Cada notebook deve rodar de cima para baixo, tanto no Colab quanto no Jupyter local. A primeira seção declara ambiente, semente, versão do dataset, entradas, saída e parâmetros. Use `kagglehub.dataset_download('gwilhermlsn/neuralfilmgrainrendering')` e detecte a raiz real do dataset; não fixe `/content` nem um caminho pessoal como requisito. Documente a configuração opcional para saída persistente (por exemplo, Google Drive no Colab).
- Para compartilhar resultados entre pessoas, versione apenas artefatos pequenos e finais em `resultados/`. Pesos, imagens do dataset, vídeos e temporários ficam fora do Git. Se uma etapa exigir um artefato grande de outro ambiente, forneça no notebook uma célula clara para localizar ou carregar esse artefato; nunca pressuponha que o Colab conserva arquivos entre sessões.
- Não copie números de outputs antigos como se fossem resultados atuais. Distinga exploração, calibração e teste final. Cada número apresentado deve ter notebook, entrada, parâmetros, contagem de amostras e arquivo de saída rastreáveis. Não fabrique métricas, gráficos, conclusões ou execução não realizada.

## Contrato metodológico já aprovado

- Dataset principal: Neural Film Grain Rendering, via KaggleHub. Usar fotografias enquanto `docs/decisoes.md` não registrar outra decisão. As imagens sintéticas apresentam ao menos um caso idêntico entre treino e teste; não incluí-las silenciosamente.
- Usar a divisão oficial `train`/`test`; separar 15% das imagens limpas de `train` para ajuste, com semente 42. Todas as 20 versões granuladas de uma imagem limpa devem permanecer no mesmo conjunto. O identificador inclui a partição original. Verificar ausência de vazamento.
- Cinco faixas de raio, limites `[0.025, 0.18, 0.335, 0.49, 0.645, 0.8]`. Trabalhar em cinza, `float64`, escala 0–255; aplicar clip à saída antes das métricas. PSNR/SSIM usam `data_range=255`.
- Ajustar parâmetros clássicos, PSD do Wiener e ponto de treinamento da DnCNN somente no conjunto de ajuste. Reservar `test` para avaliação final. Incluir a imagem granulada sem filtro como referência. Medir tempo e informar CPU/GPU para comparação justa.
- H1: planura do grão menor que a do ruído branco de controle em todas as faixas e frequência de meia potência ao menos 10% menor da faixa 0 para a 4. H2: DnCNN pré-treinada abaixo do melhor clássico em pelo menos 3 faixas; ajustada acima de todos os clássicos nas 5, por PSNR médio; diferença inferior a 0,5 dB exige Wilcoxon pareado com p < 0,05. H3: Spearman >= 0,8 entre rankings sintético e real conforme `readme.md`.
- Resultados que refutem hipóteses são válidos. Não mude hipótese, métrica, divisão ou método para obter um resultado desejado. Registre uma proposta de mudança em `docs/decisoes.md` e peça decisão ao grupo antes de aplicá-la.

## Colaboração e entrega

- Antes de editar um notebook, verifique suas entradas e saídas no README da etapa. Não renomeie colunas ou arquivos consumidos por outra etapa sem atualizar consumidor, documentação e validar o encadeamento.
- Execute as células alteradas e registre o que foi efetivamente verificado. Se dados, pesos ou GPU não estiverem disponíveis, deixe explícito o que não foi executado; nunca marque uma tarefa como concluída só porque escreveu o código.
- O `readme.md` da raiz é o relatório; preserve suas seções. Só insira resultados provenientes de artefatos verificados. Atualize `docs/plano.md` e `docs/decisoes.md` ao concluir uma etapa ou decidir mudança metodológica.

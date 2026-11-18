# Registro de decisões

Uma linha por decisão: data, decisão, motivo. Mais recente no topo.

| Data | Decisão | Motivo |
| --- | --- | --- |
| 12/11/2026 | Checkpoint 1 usa só as fotografias: 85 limpas no treino, 15 no ajuste e 100 no teste. Usar o dataset inteiro, com as sintéticas, será avaliado para o checkpoint 2 (`usar_sinteticas: false` no config) | Fotografias se parecem mais com os quadros reais da H3; formas e gradientes favorecem filtros que suavizam. Decisão do grupo |
| 12/11/2026 | Critérios das hipóteses fixados. H1: planura menor que o controle em todas as faixas e frequência de meia potência caindo ≥ 10% da faixa 0 para a 4. H2: decide o PSNR médio por faixa, SSIM como complemento, diferença < 0,5 dB só conta com Wilcoxon p < 0,05. H3: ranking pela média das posições em ruído residual e nitidez, Spearman ≥ 0,8 com o ranking por PSNR | Resposta do grupo às propostas; o critério precisa ser fixado antes dos resultados. Em todos os casos foi escolhida a proposta, e não a alternativa mais rígida |
| 12/11/2026 | Quadros reais: recortes de 256×256 (antes 512×512) | Os arquivos de maior qualidade têm 448×336 (Potemkin), 640×384 (Phantom) e 368×480 (Trader Thorne); 512×512 não cabe. Cada recorte cobre ~37–43% do quadro. A T30 pode usar o quadro inteiro se preferir |
| 12/11/2026 | Quadros reais: extrair só trechos (5 de 20 s por filme, em 15/30/50/70/85% da duração, `ffmpeg -c copy`, sem recodificar) em vez de baixar os filmes inteiros | Filmes de 0,6 a 2,2 GB; ~20 quadros por filme não exigem o filme todo; copiar o fluxo evita nova compressão que apagaria o grão. Trechos em `dados/reais/trechos/` (fora do Git) |
| 12/11/2026 | Filmes reais escolhidos: Encouraçado Potemkin (URSS, 1925), The Phantom of the Opera (EUA, 1925) e Trader Thorne (EUA, ca. 1956); reservas: Caligari (1919) e Going Steady? (1951). Secret Agent (Hitchcock, 1936) descartado | Domínio público: o Secret Agent provavelmente segue protegido (Hitchcock morreu em 1980; direitos restaurados nos EUA) e a marca do Internet Archive é do uploader. Os escolhidos são anteriores a 1931 ou da coleção Prelinger, que traz a licença no metadado. Lista em `dados/reais/candidatos.csv` |
| 11/11/2026 | Versionar `dados/divisao.csv`, `dados/reais/fontes.csv` e `dados/reais/candidatos.csv`; o resto de `dados/` continua fora do Git | São leves e necessários para reproduzir a divisão e identificar os filmes |
| 10/11/2026 | Inspeção do dataset: divisão oficial train/test, 200 limpas com grão por conjunto (100 fotografias 481×321 e 100 sintéticas 512×512), 20 granuladas por limpa, PNG de 8 bits (limpas em cinza, granuladas em RGB com R=G=B) | Lido direto do zip, com MD5 conferido. Pendente: decisão do grupo sobre o uso das sintéticas; uma sintética é idêntica em treino e teste; `Mixed/` tem 200 limpas por conjunto sem versão granulada |
| 10/11/2026 | Três apresentações, uma por checkpoint, até 04/12; Introdução e Metodologia definidas até 13/11 | Calendário da disciplina e pedido do professor |
| 10/11/2026 | Dataset no Kaggle: zip de 2,2 GB, versão 2 (atualizada em 17/09/2025), licença CC BY-NC 4.0 | Metadados do Kaggle. Nosso uso é acadêmico e não comercial, com citação de Lesné et al. O README do código diz "released for academic research use only" |
| 10/11/2026 | `README.md` passa a ser o relatório, na estrutura exigida pela disciplina | Exigência da disciplina; "Como rodar" e dados foram para a Metodologia |
| 10/11/2026 | Entrega final em 04/12/2026; relatório e slides passam a correr em paralelo com a semana 3 | Correção da data, antes registrada como 10/12; a semana 4 caía depois da entrega |
| 10/11/2026 | 5 faixas de raio de largura igual (0,025–0,8) | 32 raios dariam poucas imagens por valor; faixas mantêm a análise por intensidade |
| 10/11/2026 | Dataset principal: Neural Film Grain Rendering (Kaggle) | Acesso livre, mesmo modelo físico do FilmGrain, já em cinza; FilmGrain exige e-mail |
| 10/11/2026 | Trabalhar em tons de cinza | Dataset em cinza; quadros reais de filmes P&B; o grão está na luminância |
| 10/11/2026 | Divisão por imagem limpa, semente 42 | Evitar vazamento entre as versões granuladas da mesma imagem |
| 10/11/2026 | Tema: remoção de granulação de filme (+ quadros reais do Prelinger) | Retorno do professor: tema específico, dataset específico, exemplos reais |

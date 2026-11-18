# 05 — Avaliação e consolidação

Este notebook consolida **arquivos de resultados**, não código dos outros notebooks. Lê manifestos, parâmetros e métricas produzidos nas etapas anteriores; executa ou reúne a avaliação pareada no teste, com PSNR, SSIM, ganho sobre a granulada e tempo por método/faixa. Gera `resultados/resultados.csv`, `resultados/resumo.csv` e figuras finais. O relatório da raiz e os slides usam essas saídas verificadas.

Antes de comparar, conferir que os métodos foram avaliados nas mesmas imagens, que nenhum parâmetro foi escolhido no teste, que as contagens batem e que tempo de CPU e GPU está identificado. A análise de quadros reais (H3) entra aqui em uma seção própria ou em um notebook posterior, sem reescrever os resultados sintéticos.

Notebook implementado: `05_avaliacao_e_figuras.ipynb`. Execute todas as células na ordem. Consulte `../README.md` para persistência no Colab e transferência de artefatos. A execução experimental completa será feita pelo grupo; a presença do código não marca o critério de aceite como cumprido.

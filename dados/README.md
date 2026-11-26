# Dados

O dataset principal é obtido por código nos notebooks com `kagglehub.dataset_download('gwilhermlsn/neuralfilmgrainrendering')`. O KaggleHub guarda as imagens no cache do ambiente; não é necessário copiá-las para esta pasta. O notebook deve localizar a raiz real retornada e registrar a versão usada.

`reais/candidatos.csv` registra os filmes candidatos. `divisao.csv`, quando gerado, registra a divisão aprovada e é versionado aqui conforme `../docs/decisoes.md`. O manifesto de pares e as métricas ficam em `../resultados/`. Imagens, vídeos e trechos grandes ficam fora do Git.

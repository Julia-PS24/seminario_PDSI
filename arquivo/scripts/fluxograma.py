"""Desenha o fluxograma das fases do projeto em resultados/figuras/fluxograma.png."""
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.patches import FancyBboxPatch

COR_DADOS = '#dbe9f6'
COR_PROCESSO = '#eeeeee'
COR_METODOS = '#d9eedb'
COR_AVALIACAO = '#fde9d0'
COR_LINHA = '#444444'
Ponto = tuple[float, float]


def caixa(eixo: Axes, cx: float, cy: float, largura: float, altura: float, texto: str, cor: str) -> None:
    """Desenha uma caixa arredondada centrada em (cx, cy), com o texto no meio."""
    eixo.add_patch(FancyBboxPatch((cx - largura / 2, cy - altura / 2), largura, altura,
                                  boxstyle='round,pad=0,rounding_size=0.12',
                                  facecolor=cor, edgecolor=COR_LINHA, linewidth=1.2))
    eixo.text(cx, cy, texto, ha='center', va='center', fontsize=10.5, linespacing=1.35)


def linha(eixo: Axes, pontos: list[Ponto]) -> None:
    """Liga os pontos em sequência, sem ponta de seta."""
    xs, ys = zip(*pontos)
    eixo.plot(xs, ys, color=COR_LINHA, linewidth=1.4, solid_capstyle='round')


def seta(eixo: Axes, pontos: list[Ponto]) -> None:
    """Liga os pontos em sequência, com ponta de seta no último."""
    if len(pontos) > 2:
        linha(eixo, pontos[:-1])
    eixo.annotate('', xy=pontos[-1], xytext=pontos[-2],
                  arrowprops=dict(arrowstyle='-|>', color=COR_LINHA, linewidth=1.4,
                                  mutation_scale=16, shrinkA=0, shrinkB=0))


def desenhar(eixo: Axes) -> None:
    """Monta todas as caixas e setas do fluxograma."""
    caixa(eixo, 4.2, 11.0, 7.0, 1.1,
          'Neural Film Grain Rendering Dataset\nimagem limpa + 20 granuladas, raio conhecido → 5 faixas', COR_DADOS)
    caixa(eixo, 10.4, 11.0, 2.9, 1.1, '24 quadros reais\n3 filmes do Internet Archive\n(sem gabarito)', COR_DADOS)
    caixa(eixo, 4.2, 9.3, 7.0, 0.9, 'Divisão por imagem limpa: treino · ajuste · teste (semente 42)', COR_PROCESSO)
    caixa(eixo, 1.7, 7.3, 2.0, 1.7, 'Análise do grão\n(conj. de ajuste)\nPSD, perfil radial,\nplanura', COR_PROCESSO)
    caixa(eixo, 4.2, 7.3, 2.0, 1.7, 'Ajuste dos clássicos\n(conj. de ajuste)\nparâmetros e PSD\ndo Wiener', COR_PROCESSO)
    caixa(eixo, 6.7, 7.3, 2.0, 1.7, 'Ajuste da DnCNN\n(conj. de treino)\nmelhor ponto pelo\nconj. de ajuste', COR_PROCESSO)
    caixa(eixo, 4.2, 5.1, 7.0, 1.1,
          'Seis métodos\nmédia · mediana · passa-baixa · Wiener\nDnCNN pré-treinada · DnCNN ajustada', COR_METODOS)
    caixa(eixo, 4.2, 3.2, 7.0, 1.1, 'Avaliação no conjunto de teste\nPSNR, SSIM e tempo (H2)', COR_AVALIACAO)
    caixa(eixo, 10.4, 3.2, 2.9, 1.1, 'Avaliação nos quadros reais\nruído residual e nitidez (H3)', COR_AVALIACAO)
    caixa(eixo, 6.275, 1.2, 11.15, 1.0, 'Respostas a H1, H2 e H3 · figuras · relatório', COR_AVALIACAO)

    seta(eixo, [(4.2, 10.45), (4.2, 9.75)])
    for x in (1.7, 4.2, 6.7):
        seta(eixo, [(x, 8.85), (x, 8.15)])
    seta(eixo, [(2.7, 7.3), (3.2, 7.3)])
    seta(eixo, [(4.2, 6.45), (4.2, 5.65)])
    seta(eixo, [(6.7, 6.45), (6.7, 5.65)])
    seta(eixo, [(4.2, 4.55), (4.2, 3.75)])
    seta(eixo, [(10.4, 10.45), (10.4, 3.75)])
    linha(eixo, [(7.7, 5.1), (10.4, 5.1)])
    seta(eixo, [(4.2, 2.65), (4.2, 1.7)])
    seta(eixo, [(10.4, 2.65), (10.4, 1.7)])
    seta(eixo, [(0.7, 7.3), (0.3, 7.3), (0.3, 1.2), (0.7, 1.2)])
    eixo.text(0.14, 4.25, 'H1', ha='center', va='center', fontsize=10.5, rotation=90)


if __name__ == '__main__':
    fig, eixo = plt.subplots(figsize=(12.5, 11.5))
    eixo.set_xlim(0, 12)
    eixo.set_ylim(0.5, 11.8)
    eixo.axis('off')
    desenhar(eixo)
    destino = Path('resultados/figuras/fluxograma.png')
    destino.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(destino, dpi=150, bbox_inches='tight', facecolor='white')
    print(f'salvo em {destino}')

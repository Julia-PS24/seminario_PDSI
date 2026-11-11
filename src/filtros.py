"""Filtros clássicos: média, mediana (espaciais) e passa-baixa gaussiano (DFT 2D).

Testado na versão anterior do projeto (BSD68/Set12). Imagens em float64, escala 0-255,
em tons de cinza (H, W). Também aceita (H, W, 3), filtrando canal por canal.
"""
import numpy as np
from scipy import ndimage


def filtro_media(y: np.ndarray, k: int) -> np.ndarray:
    """Convolução 2D com kernel k x k de valores iguais."""
    tam = (k, k) if y.ndim == 2 else (k, k, 1)
    return ndimage.uniform_filter(y, size=tam, mode='reflect')


def filtro_mediana(y: np.ndarray, k: int) -> np.ndarray:
    """Mediana da vizinhança k x k (filtro não linear)."""
    tam = (k, k) if y.ndim == 2 else (k, k, 1)
    return ndimage.median_filter(y, size=tam, mode='reflect')


def grade_frequencias(M: int, N: int) -> tuple[np.ndarray, np.ndarray]:
    """Frequências em ciclos/pixel no layout da np.fft.fft2 (sem fftshift)."""
    fy = np.fft.fftfreq(M)[:, None]
    fx = np.fft.fftfreq(N)[None, :]
    return fy, fx


def aplicar_na_frequencia(y: np.ndarray, H: np.ndarray) -> np.ndarray:
    """Multiplica a DFT 2D por H e volta ao espaço; em cor, canal por canal."""
    if y.ndim == 3:
        return np.stack([aplicar_na_frequencia(y[..., c], H) for c in range(y.shape[2])], axis=-1)
    return np.real(np.fft.ifft2(np.fft.fft2(y) * H))


def passa_baixa_gaussiano(y: np.ndarray, d0: float) -> np.ndarray:
    """Passa-baixa gaussiano na DFT 2D; d0 = desvio da gaussiana em ciclos/pixel."""
    fy, fx = grade_frequencias(*y.shape[:2])
    H = np.exp(-(fx**2 + fy**2) / (2 * d0**2))
    return aplicar_na_frequencia(y, H)


if __name__ == '__main__':
    # Autoteste sem depender do dataset: imagem 'camera' do scikit-image + ruído gaussiano
    from skimage import data
    from skimage.metrics import peak_signal_noise_ratio as psnr

    x = data.camera().astype(np.float64)
    y = x + np.random.default_rng(42).normal(0, 25, x.shape)
    print(f'ruidosa            {psnr(x, np.clip(y, 0, 255), data_range=255):6.2f} dB')
    for nome, s in [('media k=3', filtro_media(y, 3)),
                    ('mediana k=3', filtro_mediana(y, 3)),
                    ('passa-baixa 0.16', passa_baixa_gaussiano(y, 0.16))]:
        print(f'{nome:<18} {psnr(x, np.clip(s, 0, 255), data_range=255):6.2f} dB')
    # sanidade: passa-baixa muito largo devolve a própria imagem
    assert np.max(np.abs(passa_baixa_gaussiano(x, 1e6) - x)) < 1e-6
    print('autoteste ok')

"""DnCNN compatível com os pesos do repositório KAIR (github.com/cszn/KAIR).

Testado na versão anterior do projeto: os pesos carregam com strict=True.
Versões cegas (dncnn_gray_blind, dncnn_color_blind): 20 camadas.
Versões de sigma fixo (dncnn_15, dncnn_25, dncnn_50): 17 camadas.
"""
import numpy as np
import torch
import torch.nn as nn


class DnCNN(nn.Module):
    """Convoluções 3x3 com ReLU, sem batch norm (fundido nos pesos do KAIR)."""

    def __init__(self, canais: int = 1, camadas: int = 20):
        super().__init__()
        c = [nn.Conv2d(canais, 64, 3, padding=1), nn.ReLU(inplace=True)]
        for _ in range(camadas - 2):
            c += [nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(inplace=True)]
        c += [nn.Conv2d(64, canais, 3, padding=1)]
        self.model = nn.Sequential(*c)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x - self.model(x)  # aprendizado residual: estima o ruído e subtrai


def carregar_dncnn(arquivo: str, canais: int = 1, camadas: int = 20, dispositivo: str = 'cpu') -> DnCNN:
    """Cria a rede e carrega os pesos (strict=True: falha se a arquitetura não bater)."""
    rede = DnCNN(canais, camadas)
    rede.load_state_dict(torch.load(arquivo, map_location=dispositivo), strict=True)
    return rede.to(dispositivo).eval()


@torch.no_grad()
def aplicar_dncnn(rede: DnCNN, y: np.ndarray) -> np.ndarray:
    """y em float 0-255, (H, W) ou (H, W, 3). Devolve float 0-255 no mesmo formato."""
    dispositivo = next(rede.parameters()).device
    t = torch.from_numpy(y / 255.0).float()
    t = t[None, None] if y.ndim == 2 else t.permute(2, 0, 1)[None]   # -> (1, C, H, W)
    s = rede(t.to(dispositivo))[0].cpu()
    s = s[0] if y.ndim == 2 else s.permute(1, 2, 0)
    return s.numpy().astype(np.float64) * 255.0


if __name__ == '__main__':
    # Autoteste: precisa de pesos/dncnn_gray_blind.pth (ver README)
    from skimage import data
    from skimage.metrics import peak_signal_noise_ratio as psnr

    rede = carregar_dncnn('pesos/dncnn_gray_blind.pth', canais=1, camadas=20)
    x = data.camera().astype(np.float64)
    y = x + np.random.default_rng(42).normal(0, 25, x.shape)
    s = np.clip(aplicar_dncnn(rede, y), 0, 255)
    print(f'ruidosa {psnr(x, np.clip(y, 0, 255), data_range=255):.2f} dB -> DnCNN {psnr(x, s, data_range=255):.2f} dB')
    print('autoteste ok')

"""Filtro "Tay" v2: calibrado com as medidas de 52 fotos dos carrosséis da Tay.

Alvos (média das fotos dela):
  saturação 0,36 · calor (R-B) 25 · preto (p2) 16 · branco (p98) 213 · contraste (desvio-padrão da luz) 55 · grão 14

Em vez de valores fixos, o filtro mede cada foto e leva-a até aos alvos,
por isso fotos muito laranja (as do ChatGPT) e fotos frias ficam com o mesmo ar.

Uso: python3 filtro_v2.py entrada.png saida.jpg
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

ALVO = dict(sat=0.36, calor=25.0, preto=16.0, branco=213.0, grao=14.0)
LUMA = np.array([0.299, 0.587, 0.114])


def medir(a):
    L = a @ LUMA
    mx, mn = a.max(2), a.min(2)
    sat = ((mx - mn) / np.maximum(mx, 1)).mean()
    return L, sat, (a[..., 0] - a[..., 2]).mean()


def filtrar(im):
    a = np.asarray(im.convert("RGB")).astype(np.float32)

    # 1) calor: aproxima o R-B do alvo (tira o laranja das fotos geradas)
    _, _, calor = medir(a)
    d = (ALVO["calor"] - 8 - calor) / 2  # -8: as sombras castanhas do passo 5 devolvem calor
    a[..., 0] += d
    a[..., 2] -= d

    # 2) níveis: preto e branco nos pontos dela
    L, _, _ = medir(a)
    p2, p98 = np.percentile(L, 2), np.percentile(L, 98)
    a = (a - p2) / max(p98 - p2, 1) * (ALVO["branco"] - ALVO["preto"]) + ALVO["preto"]

    # 3) curva em S suave (mais contraste nos meios-tons, pontas protegidas)
    x = np.clip(a / 255, 0, 1)
    x = x + 0.10 * np.sin(2 * np.pi * x) * -0.5 * (1 - np.abs(2 * x - 1))
    a = x * 255

    # 4) saturação até ao alvo
    _, sat, _ = medir(np.clip(a, 0, 255))
    g = (a @ LUMA)[..., None]
    a = g + (a - g) * np.clip(ALVO["sat"] / max(sat, 1e-3), 0.4, 1.4)

    # 5) sombras ligeiramente castanhas (assinatura dela), luzes neutras
    lum = np.clip((a @ LUMA) / 255, 0, 1)[..., None]
    a = a + np.array([6, 3, -2]) * (1 - lum) ** 2

    # 6) vinheta leve
    h, w = a.shape[:2]
    y, xg = np.ogrid[:h, :w]
    dist = np.sqrt(((xg - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    a = a * (1 - 0.25 * np.clip(dist - 0.5, 0, 1))[..., None]

    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))

    # 7) grão de filme (monocromático)
    rng = np.random.default_rng(7)
    b = np.asarray(out).astype(np.float32) + rng.normal(0, ALVO["grao"] * 1.35, (h, w, 1))  # o desfoque do passo 6 come parte do grão
    return Image.fromarray(np.clip(b, 0, 255).astype(np.uint8))


if __name__ == "__main__":
    filtrar(Image.open(sys.argv[1])).save(sys.argv[2], quality=92)
    print("ok", sys.argv[2])

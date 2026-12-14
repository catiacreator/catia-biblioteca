"""Filtro "Tay": filme de 35 mm, tons quentes, pretos lavados, grão.
Uso: python3 filtro.py entrada.png saida.jpg"""
import sys
import numpy as np
from PIL import Image, ImageFilter

im = Image.open(sys.argv[1]).convert("RGB")
a = np.asarray(im).astype(np.float32) / 255

# 1) menos saturação
g = a.mean(axis=2, keepdims=True)
a = g + (a - g) * 0.72
# 2) curva suave: pretos lavados, altas luzes contidas
a = np.power(a, 1.18)          # mais escuro nos meios-tons
a = 0.055 + a * 0.86            # pretos lavados, brancos contidos
a = a + 0.06 * np.sin(np.pi * a) * (a - 0.5)
# 3) tom quente: sombras castanhas, luzes âmbar
lum = a.mean(axis=2, keepdims=True)
sombra = np.array([0.05, 0.025, -0.01]) * (1 - lum)
luz = np.array([0.05, 0.02, -0.06]) * lum
a = a + sombra + luz
# 4) vinheta leve
h, w = a.shape[:2]
y, x = np.ogrid[:h, :w]
d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
a = a * (1 - 0.32 * np.clip(d - 0.45, 0, 1))[..., None]
a = np.clip(a, 0, 1)

out = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
# 5) grão
rng = np.random.default_rng(7)
grao = rng.normal(0, 11, (h, w, 1))
b = np.clip(np.asarray(out).astype(np.float32) + grao, 0, 255).astype(np.uint8)
Image.fromarray(b).save(sys.argv[2], quality=92)
print("ok", sys.argv[2])

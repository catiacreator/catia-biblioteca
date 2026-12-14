# Algoritmo 2027 · estilo da Tay (@tay.ldantas)

## Versão final: estilo Tay

Foto em ecrã inteiro com pouco texto em Poppins (destaque a negrito em amarelo manteiga, resto em branco fino), alternada com slides de fundo sólido (castanho, vermelho escuro, rosa claro). Sem barra de progresso nem setas, como nos posts dela.

- Pré-visualização: [grid-tay.png](grid-tay.png) · abrir: [tay.html](tay.html)
- Filtro de filme: `python3 filtro.py foto.png fotos/foto.jpg` (já aplicado em `fotos/`)
- Gerar: `python3 tay.py fotos/fato.jpg fotos/tweed.jpg fotos/selfie.jpg [computador.jpg] [bastidor.jpg]`
- PNG finais 1080×1350: pasta [tay/](tay/)
- Exportar de novo: `node exportar.js export tay`
- Gerar: `python3 tay.py fotos/fato.jpg fotos/tweed.jpg fotos/selfie.jpg fotos/geradas/01-computador.jpg fotos/geradas/02-bastidor.jpg`
- Banco de fotos geradas (GPT Image 2.6 via Higgsfield, já com filtro): [fotos/geradas/](fotos/geradas/) · [grid-fotos-geradas.png](grid-fotos-geradas.png). Prompts em [prompts-fotos.md](prompts-fotos.md).

## Primeiras explorações

Texto: [roteiro do algoritmo 2027](../../roteiros/carrossel-algoritmo-2027-exposto.md). 10 slides, 1080×1350.

Paleta — fundos: castanho `#4A2C20`, vermelho escuro `#5E1420`, rosa claro `#F2D6D3`.
Letra: castanho, amarelo manteiga `#F5E3A1`, rosa claro, branco, preto.

| Versão | Pré-visualização | Abrir (desliza no navegador) |
|---|---|---|
| Editorial com foto (Playfair Display + DM Sans) | [grid-editorial.png](grid-editorial.png) | [editorial.html](editorial.html) |
| Só texto, letra grande (Instrument Serif + Inter) | [grid-so-texto.png](grid-so-texto.png) | [so-texto.html](so-texto.html) |
| Colagem / scrapbook (Caveat + DM Serif Display + Special Elite) | [grid-colagem.png](grid-colagem.png) | [colagem.html](colagem.html) |

## Regenerar / exportar

```bash
python3 gerar.py fato.png tweed.png selfie.png   # cria os 3 HTML
node exportar.js export                    # PNG 1080×1350 em editorial/, so-texto/, colagem/
```

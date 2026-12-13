# Carrossel · Não publiques mais nada sem mexer nestas 7 definições

Modelado a partir do Reel da Lu (DcPIWzOgUGZ): o conteúdo e a estrutura são os mesmos, mas está escrito por outras palavras.

**Estilo:** pontilhado vermelho, versão 2.
- Fundo dos slides: `#551A20`, com pontos manteiga.
- Fontes da capa:
  - Inter 900 em maiúsculas, creme `#EDE5C0`;
  - Playfair Display itálico, a branco;
  - nota escrita à mão em Caveat («guarda este post»), com seta.
- Caixas manteiga `#F7E9A8`, iPhone com aro manteiga e @catiacreator em baixo.
- Os ecrãs do Instagram são recriações desenhadas em código, não prints verdadeiros.

## Como gerar

```
python3 build.py
node exportar.js
```

- `build.py` gera `index.html`.
- `exportar.js` exporta os slides para `slides/01-09.png`, em 1080×1350.
- As fontes ficam em `fonts/`.

# Estúdio de carrosséis (estilo Tay)

Página publicada como artefacto no claude.ai ("Estúdio de carrosséis"). Esta pasta é a fonte.

- `index.html`: o estúdio. Tem 4 separadores:
  - **Do roteiro:** colas o roteiro todo (com "SLIDE 1, 2…", com `---` ou texto corrido) e o estúdio divide-o pelos slides. Escolhe o layout de cada slide (capa, lista, citação, prova, fundo liso, foto + frase, palavra-chave) e as fotos da biblioteca. A secção "## Legenda" vai para a legenda. "Abrir no editor" passa tudo para "Criar carrossel".
  - **Criar carrossel:** 10 layouts tirados do levantamento, pré-visualização 4:5, verificação do "ritmo Tay" e exportação em ZIP com PNG 1080×1350.
  - **Biblioteca de fotos:** etiquetas de tipo e luz, mistura comparada com a da Tay e envio de fotos novas.
  - **Guia de estilo.**
- `fotos/`: as fotos originais, sem filtro, a 1080×1350 (47 fotos: inclui 7 novas da Cátia e 17 do dia a dia sem rosto, com luz fria, preto e branco e ambientes). O filtro Tay v2 (o mesmo de `../filtro_v2.py`) é aplicado no navegador e pode ser desligado.
- Os carrosséis, as etiquetas e as fotos novas ficam guardados no próprio artefacto.

Para republicar depois de mudar `index.html`, publica outra vez os ficheiros desta pasta no mesmo artefacto.

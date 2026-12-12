# Levantamento de estilo: carrosséis da Tay

Este levantamento cobre 10 carrosséis de @tay.ldantas e @taynavinci (83 slides) e classifica cada slide por layout. As cores foram medidas nos próprios slides.

| Prancha | O que mostra |
|---|---|
| `1-sistema.png` | números gerais, que tipos de slide ela usa, paleta com hex e letras |
| `2-layouts.png` | os 10 layouts, do mais usado para o menos usado, com um exemplo real e as regras de cada um |
| `3-sequencias.png` | a ordem dos layouts em cada carrossel |
| `4-capas.png` | as 10 capas ordenadas por comentários e o que têm em comum |

## Resumo

- **Foto em diálogo (33 %)**: foto de filme com um bloco de texto em cima e outro em baixo, em lados opostos. É o slide mais usado.
- **Liso branco (18 %)**: texto castanho #3A2414 pequeno, alinhado à esquerda, com a 2.ª frase em rosa #E77FA8.
- **Prova (11 %)**: famosos, prints de clientes e painéis de resultados, sobre fundo liso.
- **Capa (10 %)**: a cara dela com o título a Bold amarelo #F7E59B ou branco.
- Formatos fixos de um carrossel inteiro: **revista** (serifada + rosa, CTA "Comente PALAVRA", 461 comentários) e **legenda de cinema** (itálico amarelo #FFF399).
- 58 % dos slides são foto a toda a página. Não há barra de progresso; ela usa "→".

## Diferenças para o teu estilo atual (`tay.py`)

| Tay | O teu `tay.py` | Sugestão |
|---|---|---|
| O fundo liso mais usado é o **branco** | castanho, vermelho, rosa claro | acrescentar o branco como 4.º fundo, com texto castanho |
| Texto em **2 blocos** na foto (diálogo) | 1 bloco por foto | criar o layout "diálogo" |
| Slides de **prova** (prints, números) | não tem | criar o layout "prova" para prints de clientes |
| Seta "→" a puxar o swipe | não tem | pôr "→" nos slides de viragem |
| Rosa **forte** #E77FA8 como destaque | rosa claro | usar o rosa forte só em 1–2 palavras |

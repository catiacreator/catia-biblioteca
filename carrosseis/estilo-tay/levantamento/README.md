# Levantamento de estilo: carrosséis da Tay

Este levantamento cobre 10 carrosséis de @tay.ldantas e @taynavinci (83 slides) e classifica cada slide por layout. As cores foram medidas nos próprios slides.

| Prancha | O que mostra |
|---|---|
| `1-sistema.png` | números gerais, que tipos de slide ela usa, paleta com hex e letras |
| `2-layouts.png` | os 10 layouts, do mais usado para o menos usado, com um exemplo real e as regras de cada um |
| `3-sequencias.png` | a ordem dos layouts em cada carrossel |
| `4-capas.png` | as 10 capas ordenadas por comentários e o que têm em comum |
| `5-imagens.png` | as 52 fotos dela: tipos, luz, tratamento de cor medido (dela vs. teu), antes e depois com o filtro v2, enquadramento, cenários e roupa |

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

## Imagens

- **Tipos:** retrato dela 27 %, ela em ação 31 %, ambiente sem cara 37 %, memória e outras pessoas 6 %.
- **Luz:** escuro quente com candeeiro 46 %, dourado 37 %, frio 12 %, preto e branco 5 %.
- **Tratamento medido:** as fotos dela têm saturação 0,36, calor 25, preto 16, branco 213, contraste 55 e grão 14. As tuas, com o filtro atual, estão mais laranja (47), mais baças (contraste 37, branco 162) e têm metade do grão.
- **`../filtro_v2.py`** mede cada foto e leva-a até às medidas da Tay: `python3 filtro_v2.py entrada.png saida.jpg`.

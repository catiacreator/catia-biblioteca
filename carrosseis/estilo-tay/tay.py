"""Carrossel "O algoritmo de 2027 acabou de ser exposto" no estilo da @tay.ldantas:
foto em ecrã inteiro com pouco texto em Poppins, alternada com slides de fundo sólido.

Fundos sólidos: castanho, vermelho escuro, rosa claro.
Letra: castanho, amarelo manteiga, rosa claro, branco, preto.

Uso:  python3 tay.py fato.png tweed.png selfie.png [computador.png] [bastidor.png]
      (sem as fotos 4 e 5 usa recortes das primeiras)
Saída: tay.html  ·  exportar:  node exportar.js export tay
"""
import base64
import io
import json
import sys
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).parent

CASTANHO = "#3B2418"
VERMELHO = "#5E1420"
ROSA = "#F2D6D3"
MANTEIGA = "#F7E59B"
BRANCO = "#FFFFFF"
PRETO = "#150F0D"
TXT_CASTANHO = "#4A2C20"
HANDLE = "catiacreator"


def uri(p):
    img = Image.open(p).convert("RGB")
    img.thumbnail((1200, 1500))
    b = io.BytesIO()
    img.save(b, "JPEG", quality=85, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def foto(k, pos, zoom=1.0, sombra="top"):
    grad = {
        "top": "linear-gradient(180deg,rgba(20,12,8,.55) 0%,rgba(20,12,8,.05) 40%,rgba(20,12,8,.05) 55%,rgba(20,12,8,.6) 100%)",
        "bottom": "linear-gradient(180deg,rgba(20,12,8,0) 35%,rgba(20,12,8,.65) 100%)",
        "all": "rgba(20,12,8,.35)",
    }[sombra]
    return (f'<img class="foto" data-k="{k}" alt="" style="position:absolute;inset:0;width:100%;height:100%;'
            f'object-fit:cover;object-position:{pos};transform:scale({zoom});transform-origin:{pos}">'
            f'<div style="position:absolute;inset:0;background:{grad}"></div>')


def solido(cor):
    return f'<div style="position:absolute;inset:0;background:{cor}"></div>'


def bloco(html, css):
    return f'<div class="t" style="{css}">{html}</div>'


B = lambda t, c, s=15.5: f'<p class="b" style="color:{c};font-size:{s}px">{t}</p>'
R = lambda t, c, s=14: f'<p class="r" style="color:{c};font-size:{s}px">{t}</p>'
GAP = '<div style="height:12px"></div>'

SLIDES = [
    # 1 capa — foto de fato
    foto(0, "50% 20%", sombra="bottom")
    + bloco(B("O algoritmo de 2027<br>acabou de ser exposto.", MANTEIGA, 27), "left:0;right:0;top:62%;text-align:center"),

    # 2 sólido castanho
    solido(CASTANHO)
    + bloco(B("Em 2026, o Instagram mudou as regras sem fazer barulho.", MANTEIGA)
            + GAP + R("Para 2027, a direção já está escrita.<br>E quem a escreveu foi o próprio Mosseri.", ROSA),
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),

    # 3 foto 4 (computador) — fallback: fato aproximada
    foto(3, "50% 30%", zoom=1.0)
    + bloco(B("Isto vai mudar três coisas:", MANTEIGA), "left:44px;right:120px;top:52px")
    + bloco(R("quem te descobre,<br>quem confia em ti<br>e quem carrega em “seguir”.", BRANCO), "left:44px;right:44px;bottom:54px"),

    # 4 sólido rosa — mitos
    solido(ROSA)
    + bloco(B("O que morre em 2027:", TXT_CASTANHO)
            + GAP + R("<s>Um feed perfeito é o que vende.</s><br><s>Repostar virais dá alcance.</s><br>"
                      "<s>As hashtags trazem descoberta.</s><br><s>Ninguém repara se for IA.</s><br><s>Likes medem o sucesso.</s>", PRETO)
            + GAP + B("Estes mitos vão deixar muitos criadores para trás.", TXT_CASTANHO, 14),
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),

    # 5 foto tweed — sinais
    foto(1, "50% 15%")
    + bloco(B("O Instagram já não<br>te mede em likes.", MANTEIGA), "left:40px;right:40px;top:44px")
    + bloco(R("Mede originalidade, envios em DM,<br>tempo de visualização, credibilidade<br>e palavras-chave na legenda.", BRANCO, 13)
            + '<div style="height:8px"></div>' + B("Este é o jogo de 2027.", MANTEIGA, 14.5),
            "left:40px;right:40px;bottom:46px"),

    # 6 sólido vermelho — citação
    solido(VERMELHO)
    + bloco(B("“A autenticidade tornou-se<br>infinitamente reproduzível.”", BRANCO, 16)
            + f'<p class="r" style="color:{ROSA};font-size:10px;font-style:italic;text-align:right;margin-top:6px">–Adam Mosseri</p>',
            "left:0;right:0;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:center;text-align:center"),

    # 7 selfie
    foto(2, "50% 40%")
    + bloco(R("Com a IA a copiar tudo,<br>o imperfeito deixa de ser estética.", BRANCO, 13.5), "left:40px;right:40px;top:40px")
    + bloco(B("Passa a ser prova<br>de que és real.", ROSA, 21), "left:40px;right:40px;bottom:50px"),

    # 8 sólido castanho — o teu algoritmo
    solido(CASTANHO)
    + bloco(B("Pela primeira vez, o teu seguidor também escolhe o algoritmo.", MANTEIGA)
            + GAP + R("No “O teu algoritmo”, as pessoas veem e editam os temas que lhes aparecem. "
                      "Se ninguém percebe sobre o que falas, sais da lista delas.", ROSA, 13)
            + GAP + B("Clareza de nicho é a nova moeda.", BRANCO, 14.5),
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),

    # 9 foto 5 (bastidor) — fallback: tweed aproximada
    foto(4, "50% 30%", zoom=1.0)
    + bloco(B("Se queres crescer em 2027:", MANTEIGA), "left:40px;right:40px;top:44px")
    + bloco('<ul class="r" style="color:#fff;font-size:12px">'
            "<li>cria original (ou usa collab e remix)</li><li>legendas com o que o teu cliente pesquisa</li>"
            "<li>faz conteúdo que dê vontade de enviar</li><li>aparece: cara, voz, bastidores</li>"
            "<li>diz quando usas IA</li><li>testa ideias com Reels de teste</li></ul>",
            "left:40px;right:40px;bottom:46px"),

    # 10 sólido rosa — CTA
    solido(ROSA)
    + bloco(B("Guarda para mais tarde.", TXT_CASTANHO, 17)
            + GAP + R("E envia a quem ainda acha<br>que o segredo são as hashtags.", PRETO)
            + '<div style="height:22px"></div>' + B(f"@{HANDLE}", VERMELHO, 12),
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),
]

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#EDE6E1;display:flex;justify-content:center;padding:32px 12px;font-family:'Poppins',sans-serif}}
.ig-frame{{width:420px;background:#fff;border-radius:14px;box-shadow:0 10px 40px rgba(46,26,18,.18);overflow:hidden}}
.ig-header{{display:flex;align-items:center;gap:10px;padding:12px 14px}}
.ig-av{{width:34px;height:34px;border-radius:50%;overflow:hidden}} .ig-av img{{width:100%;height:100%;object-fit:cover;object-position:50% 30%}}
.ig-header b{{font-size:13px}}
.carousel-viewport{{width:420px;height:525px;overflow:hidden;position:relative;cursor:grab;touch-action:pan-y}}
.carousel-track{{display:flex;height:100%;transition:transform .35s ease}}
.slide{{width:420px;min-width:420px;height:525px;position:relative;overflow:hidden}}
.t{{position:absolute;z-index:2}}
.b{{font-weight:700;line-height:1.18;letter-spacing:-.2px}}
.r{{font-weight:300;line-height:1.38}}
.t ul{{list-style:none}} .t li{{padding:1px 0}} .t li:before{{content:'•  ';color:{MANTEIGA};font-weight:700}}
.t s{{text-decoration-thickness:1px}}
.ig-dots{{display:flex;justify-content:center;gap:4px;padding:10px 0 14px}}
.dot{{width:6px;height:6px;border-radius:50%;background:#d6d0cc}} .dot.on{{background:#3897f0}}
"""


def main():
    fotos = [uri(Path(a)) for a in sys.argv[1:6]]
    # fallbacks para as fotos que ainda não foram geradas
    while len(fotos) < 5:
        fotos.append(fotos[len(fotos) - 3])
    slides = "".join(f'<div class="slide">{s}</div>' for s in SLIDES)
    dots = "".join(f'<span class="dot{" on" if i == 0 else ""}"></span>' for i in range(len(SLIDES)))
    html = f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Algoritmo 2027 · estilo Tay</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,600;0,700;1,300&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="ig-frame">
<div class="ig-header"><div class="ig-av"><img class="foto" data-k="2" alt=""></div><b>{HANDLE}</b></div>
<div class="carousel-viewport"><div class="carousel-track">{slides}</div></div>
<div class="ig-dots">{dots}</div>
</div>
<script>
const FOTOS = {json.dumps(fotos)};
document.querySelectorAll('img.foto').forEach(i => i.src = FOTOS[+i.dataset.k]);
const N = {len(SLIDES)}, track = document.querySelector('.carousel-track'), vp = document.querySelector('.carousel-viewport');
const dots = [...document.querySelectorAll('.dot')]; let idx = 0, x0 = null, dx = 0;
function go(n){{ idx = Math.max(0, Math.min(N-1, n)); track.style.transition='transform .35s ease';
  track.style.transform='translateX(' + (-idx*420) + 'px)'; dots.forEach((d,k)=>d.classList.toggle('on',k===idx)); }}
vp.addEventListener('pointerdown', e => {{ x0 = e.clientX; dx = 0; vp.setPointerCapture(e.pointerId); track.style.transition='none'; }});
vp.addEventListener('pointermove', e => {{ if (x0===null) return; dx = e.clientX - x0; track.style.transform='translateX(' + (-idx*420+dx) + 'px)'; }});
vp.addEventListener('pointerup', () => {{ if (x0===null) return; x0=null; go(Math.abs(dx)>50 ? idx-Math.sign(dx) : idx); }});
document.addEventListener('keydown', e => {{ if(e.key==='ArrowRight') go(idx+1); if(e.key==='ArrowLeft') go(idx-1); }});
</script></body></html>"""
    (AQUI / "tay.html").write_text(html, encoding="utf-8")
    print("ok tay.html", len(SLIDES), "slides")


if __name__ == "__main__":
    main()

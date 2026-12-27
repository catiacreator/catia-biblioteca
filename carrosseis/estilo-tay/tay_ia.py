"""Carrossel "Os jovens não estão deslumbrados com a IA. Estão desconfiados." no estilo da @tay.ldantas:
foto em ecrã inteiro com pouco texto em Poppins, alternada com slides de fundo sólido.

Fundos sólidos: castanho, vermelho escuro, rosa claro.
Letra: castanho, amarelo manteiga, rosa claro, branco, preto.

Uso:  python3 tay_ia.py ia/fotos/genz-banco.jpg ia/fotos/genz-quarto.jpg ia/fotos/genz-sala-aula.jpg ia/fotos/rua-hora-azul.jpg ia/fotos/retrato-noite.jpg
      (sem as fotos 4 e 5 usa recortes das primeiras)
Saída: ia.html  ·  exportar:  node exportar.js export ia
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
    # 1 capa — jovens no banco
    foto(0, "50% 40%", sombra="bottom")
    + bloco(B("Os jovens não estão<br>deslumbrados com a IA.", BRANCO, 22)
            + '<div style="height:6px"></div>' + B("Estão desconfiados.", MANTEIGA, 27),
            "left:0;right:0;top:66%;text-align:center"),

    # 2 sólido castanho
    solido(CASTANHO)
    + bloco(R("A ideia que temos é esta:", ROSA)
            + GAP + B("os mais novos adoram a IA.<br>Os mais velhos têm medo dela.", MANTEIGA)
            + GAP + R("Um inquérito do Pew Research Center, publicado este mês, diz o contrário.", ROSA)
            + GAP + R("5.273 adultos nos EUA · outubro de 2026", ROSA, 11),
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),

    # 3 foto quarto
    foto(1, "40% 40%")
    + bloco(R("Nos próximos 20 anos, a IA vai fazer<br>bem ou mal à sociedade?", BRANCO, 13.5), "left:40px;right:40px;top:44px")
    + bloco(B("54% dos jovens (18–29)<br>acha que vai fazer mal.", MANTEIGA, 19)
            + '<div style="height:8px"></div>' + R("Com 65 ou mais: 39%.<br>Quem é mais novo é mais pessimista.", BRANCO, 13),
            "left:40px;right:40px;bottom:50px"),

    # 4 sólido rosa — números
    solido(ROSA)
    + bloco(B("E isto mudou em dois anos.", TXT_CASTANHO)
            + GAP + R("Menores de 30 que acham que a IA<br>vai fazer mal…", PRETO, 13)
            + GAP + R("ao ambiente: 27% → <b style='font-weight:700'>74%</b><br>à escola: 35% → <b style='font-weight:700'>64%</b><br>às relações: 48% → <b style='font-weight:700'>65%</b>", PRETO, 15)
            + GAP + B("No ambiente, quase o triplo.", TXT_CASTANHO, 14),
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),

    # 5 foto sala de aula — adolescentes
    foto(2, "50% 50%")
    + bloco(B("Nos adolescentes, o mesmo.", MANTEIGA), "left:40px;right:40px;top:44px")
    + bloco(R("77% já usa IA nos tempos livres.<br>Só 11% diz gostar muito.<br>Das redes sociais: 47%.", BRANCO, 13.5)
            + '<div style="height:8px"></div>' + B("Usar não é gostar.", ROSA, 19),
            "left:40px;right:40px;bottom:50px"),

    # 6 sólido vermelho — a nuance
    solido(VERMELHO)
    + bloco(B("O que a manchete não te conta:", BRANCO)
            + GAP + '<ul class="r" style="color:#F2D6D3;font-size:13px">'
            "<li>são opiniões sobre o futuro, não medições do que a IA faz</li>"
            "<li>são dados dos EUA, não de Portugal</li>"
            "<li>o Pew não pergunta porquê</li>"
            "<li>o estudo dos adolescentes é outro: os números não se somam</li></ul>",
            "left:62px;right:62px;top:50%;transform:translateY(-50%)"),

    # 7 foto rua — o resto do país
    foto(3, "50% 50%")
    + bloco(B("E o resto do país?", MANTEIGA), "left:40px;right:40px;top:44px")
    + bloco(R("45% acha que a IA vai fazer mal à sociedade.<br>Só 16% acha que vai fazer bem.<br>Em fevereiro eram 40% contra 16%.", BRANCO, 13)
            + '<div style="height:8px"></div>' + B("Os jovens não são a exceção.<br>Vão à frente.", ROSA, 17),
            "left:40px;right:40px;bottom:50px"),

    # 8 retrato — o que eu tiro daqui
    foto(4, "50% 70%")
    + bloco(R("Talvez não seja medo da tecnologia.", BRANCO, 14)
            + '<div style="height:8px"></div>' + B("Talvez seja conhecê-la<br>bem demais.", MANTEIGA, 21)
            + '<div style="height:8px"></div>' + R("Quem cresceu com o algoritmo sabe o que é<br>uma ferramenta feita para nos prender.", BRANCO, 12.5),
            "left:40px;right:40px;top:44px"),

    # 9 sólido rosa — CTA
    solido(ROSA)
    + bloco(B("Guarda para mais tarde.", TXT_CASTANHO, 17)
            + GAP + R("E conta-me: estás mais entusiasmada<br>ou mais desconfiada do que há um ano?", PRETO)
            + '<div style="height:22px"></div>' + B(f"Segue @{HANDLE}", VERMELHO, 12),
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
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Jovens desconfiam da IA · estilo Tay</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,600;0,700;1,300&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="ig-frame">
<div class="ig-header"><div class="ig-av"><img class="foto" data-k="4" alt=""></div><b>{HANDLE}</b></div>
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
    (AQUI / "ia.html").write_text(html, encoding="utf-8")
    print("ok ia.html", len(SLIDES), "slides")


if __name__ == "__main__":
    main()

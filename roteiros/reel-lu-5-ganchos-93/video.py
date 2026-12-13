"""Reel 9:16 '5 ganchos que funcionam 93% das vezes' (modelado do Reel da Lu DbuAYoog0oz).

Sem som: a Cátia narra por cima depois (texto em narracao.md).
Cores da Cátia (vermelho pontilhado #551A20, manteiga, creme) e o David de Miguel Ângelo
(domínio público, foto Wikimedia Commons) como imagem de marca do vídeo.
Gera video.html (360x640, exportado a 1080x1920 por exportar-video.js).
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
R, RD, BU, CR, WH = "#551A20", "#3A0F14", "#F7E9A8", "#EDE5C0", "#FFFFFF"
G, S, H = "'Inter',system-ui,sans-serif", "'Playfair Display',Georgia,serif", "'Caveat',cursive"
dots = f"background-color:{R};background-image:radial-gradient(rgba(247,233,168,.16) 1.3px,transparent 1.4px);background-size:12px 12px;"


def pill(t):
    return f'<span style="background:{BU};color:{R};padding:0 6px;border-radius:6px;">{t}</span>'


GANCHOS = [
    ("Em menos de 1 minuto, explico-te porque é que {X} desaba sempre que estás quase a conseguir {Y}.",
     "Em menos de 1 minuto, explico-te porque é que a tua motivação desaba sempre que estás quase a fechar o teu primeiro cliente."),
    ("Se {X} te apareceu hoje, é sinal de que chegou o momento de {Y}.",
     "Se este vídeo te apareceu hoje, é sinal de que chegou o momento de lançares o teu negócio."),
    ("O que me parece estranho em {X} desde que passei a fazer {Y}.",
     "O que me parece estranho em Lisboa desde que passei a viver no campo."),
    ("Vou explicar-te porque é que ficas obcecada, viciada mesmo, em {X}.",
     "Vou explicar-te porque é que ficas viciada em ver stories antes de dormir."),
    ("Regras de {X} que aposto que não conhecias. Sim, estou a dizer que não conhecias.",
     "Regras do Instagram que aposto que não conhecias. Sim, estou a dizer que não conhecias."),
]

DUR = [4.2] + [6.4] * 5 + [6.0, 4.6]

scenes = []
# 0 — gancho
scenes.append(f"""<div class="sc">
  <img src="estatua.jpg" data-a="zoom" style="position:absolute;left:-10px;top:-10px;width:380px;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,.15) 0%,rgba(58,15,20,.25) 40%,{RD} 70%);"></div>
  <div style="position:absolute;left:0;right:0;top:372px;text-align:center;padding:0 20px;">
    <div data-a="up" data-i=".1" style="text-align:left;padding-left:20px;font-family:{H};font-size:24px;color:{CR};transform:rotate(-6deg);">📌 guarda este post</div>
    <div data-a="up" data-i=".3" style="margin-top:6px;font-family:{G};font-weight:900;font-size:33px;line-height:.98;letter-spacing:-1.2px;color:{CR};text-transform:uppercase;">5 ganchos que funcionam</div>
    <div data-a="pop" data-i=".7" style="font-family:{S};font-style:italic;font-size:50px;line-height:1.08;color:{WH};white-space:nowrap;">93% das vezes</div>
    <div data-a="up" data-i="1.1" style="font-family:{G};font-weight:500;font-size:14px;color:{CR};">segundo a ciência</div>
  </div></div>""")

# 1..5 — um gancho por cena: vermelho pontilhado e branco quadriculado, alternados
grid = "background-color:#FFFFFF;background-image:linear-gradient(rgba(85,26,32,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(85,26,32,.09) 1px,transparent 1px);background-size:20px 20px;"


def words(text, t0, step, color_pill_bg, color_pill_fg):
    """Texto palavra a palavra (cada palavra entra a seguir à anterior); X e Y viram caixinhas com pop."""
    out, t = [], t0
    for w in text.split():
        core = w.strip(".,")
        if core in ("{X}", "{Y}"):
            lab = core[1]
            tail = w[len(w.rstrip(".,")):]
            out.append(f'<span data-a="pop" data-i="{t:.2f}" style="display:inline-block;background:{color_pill_bg};color:{color_pill_fg};padding:0 7px;border-radius:7px;">{lab}</span>{tail}')
        else:
            out.append(f'<span data-a="w" data-i="{t:.2f}" style="display:inline-block;">{w}</span>')
        t += step
    return " ".join(out), t


for n, (molde, ex) in enumerate(GANCHOS, 1):
    red = n % 2 == 1
    bg = dots if red else grid
    ink = CR if red else R            # cor do molde
    exc = WH if red else "#2A1416"    # cor do exemplo
    pbg, pfg = (BU, R) if red else (R, BU)
    m, t_end = words(molde, .45, .07, pbg, pfg)
    e, _ = words("«" + ex + "»", max(2.3, t_end + .35), .045, pbg, pfg)
    scenes.append(f"""<div class="sc" data-white="{0 if red else 1}" style="{bg}">
  <div data-a="pop" data-i="0" style="position:absolute;left:50%;top:40px;margin-left:-60px;width:120px;height:146px;border-radius:60px 60px 14px 14px;overflow:hidden;box-shadow:0 0 0 3px {BU if red else R},0 10px 30px rgba(0,0,0,.3);">
    <img src="estatua-rosto.jpg" data-a="zoom" style="width:100%;height:100%;object-fit:cover;"></div>
  <div style="position:absolute;left:0;right:0;top:204px;text-align:center;padding:0 22px;">
    <div data-a="pop" data-i=".2" style="display:inline-block;background:{pbg};color:{pfg};font-family:{G};font-weight:900;font-size:13px;padding:4px 10px;border-radius:8px;">GANCHO {n:02d}</div>
    <div style="margin-top:12px;font-family:{G};font-weight:900;font-size:{19 if len(molde) > 70 else 21}px;line-height:1.16;letter-spacing:-.4px;color:{ink};text-transform:uppercase;">{m}</div>
    <div data-a="up" data-i="{max(2.0, t_end + .1):.2f}" style="margin-top:16px;font-family:{H};font-size:21px;color:{BU if red else R};transform:rotate(-3deg);">por exemplo:</div>
    <div style="margin:6px auto 0;max-width:300px;font-family:{G};font-weight:600;font-size:{17 if len(ex) > 90 else 19}px;line-height:1.4;color:{exc};">{e}</div>
  </div></div>""")

# 6 — palavras com peso
scenes.append(f"""<div class="sc" style="{dots}">
  <div style="position:absolute;left:0;right:0;top:120px;text-align:center;padding:0 24px;">
    <div data-a="up" data-i=".1" style="font-family:{G};font-weight:900;font-size:22px;line-height:1.05;color:{CR};text-transform:uppercase;letter-spacing:-.5px;">E por último: palavras com peso prendem</div>
    <div data-a="pop" data-i=".6" style="margin-top:6px;font-family:{S};font-style:italic;font-size:76px;line-height:1.1;color:{WH};">«ciência»</div>
    <div data-a="up" data-i="1.4" style="margin-top:10px;font-family:{G};font-weight:500;font-size:16px;line-height:1.35;color:{CR};">Prendem tanto que chegaste até aqui.</div>
    <div data-a="pop" data-i="2.6" style="margin-top:26px;display:inline-block;background:{BU};color:{R};font-family:{G};font-weight:900;font-size:15px;padding:8px 14px;border-radius:12px;text-transform:uppercase;">Volta ao início ↺</div>
    <div data-a="up" data-i="3.2" style="margin-top:12px;font-family:{H};font-size:23px;color:{CR};transform:rotate(-4deg);">e vê exatamente como o fiz</div>
  </div></div>""")

# 7 — CTA
scenes.append(f"""<div class="sc">
  <img src="estatua.jpg" data-a="zoom" style="position:absolute;left:-10px;top:-10px;width:380px;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,.2) 0%,rgba(58,15,20,.35) 35%,{RD} 66%);"></div>
  <div style="position:absolute;left:0;right:0;top:380px;text-align:center;padding:0 22px;">
    <div data-a="up" data-i=".1" style="font-family:{G};font-weight:900;font-size:24px;line-height:1;letter-spacing:-.8px;color:{CR};text-transform:uppercase;">Aprende a criar conteúdo</div>
    <div data-a="up" data-i=".3" style="font-family:{S};font-style:italic;font-size:40px;color:{WH};">da forma certa</div>
    <div data-a="pop" data-i=".7" style="margin-top:12px;display:flex;justify-content:center;gap:10px;">
      <span style="font-family:{G};font-weight:900;font-size:17px;background:{BU};color:{R};padding:7px 16px;border-radius:10px;">GUARDA</span>
      <span style="font-family:{G};font-weight:900;font-size:17px;border:2px solid {BU};color:{BU};padding:5px 16px;border-radius:10px;">PARTILHA</span></div>
    <div data-a="up" data-i="1" style="margin-top:12px;font-family:{G};font-weight:700;font-size:16px;color:{BU};">segue @catiacreator</div>
  </div></div>""")

html = f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>Reel 5 ganchos 93%</title>
<link href="fonts/fonts.css" rel="stylesheet"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:360px;height:640px;overflow:hidden;background:{R};font-family:{G}}}
.sc{{position:absolute;inset:0;overflow:hidden;background:{R};visibility:hidden}}
#hd{{position:absolute;bottom:16px;left:0;right:0;text-align:center;color:{BU};opacity:.8;font-size:11px;font-weight:500;z-index:9}}
</style></head><body>
{''.join(scenes)}<div id="hd">@catiacreator</div>
<script>{{
const DUR={json.dumps(DUR)};
const sc=[...document.querySelectorAll('.sc')];
const st=[];let acc=0;for(const d of DUR){{st.push(acc);acc+=d;}}
window.TOTAL=acc;
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
const back=x=>{{x=Math.min(Math.max(x,0),1);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);}};
window.setT=t=>{{
  let k=st.findLastIndex(s=>t>=s);if(k<0)k=0;
  sc.forEach((s,i)=>s.style.visibility=i===k?'visible':'hidden');
  const lt=t-st[k];
  // entrada com "punch": a cena nova chega com um zoom rápido e um flash
  document.getElementById('hd').style.color=sc[k].dataset.white==='1'?'{R}':'{BU}';const pq=ease(lt/.35);sc[k].style.transform=`scale(${{1.12-.12*pq}})`;sc[k].style.filter=`brightness(${{1.6-.6*pq}})`;
  for(const e of sc[k].querySelectorAll('[data-a]')){{
    const p=(lt-parseFloat(e.dataset.i||0))/.45, a=e.dataset.a, base=e.dataset.base??(e.dataset.base=e.style.transform||'');
    if(a==='up'){{e.style.opacity=ease(p);e.style.transform=base+` translateY(${{(1-ease(p))*22}}px)`;}}
    else if(a==='pop'){{e.style.opacity=Math.min(1,Math.max(0,p*2));e.style.transform=base+` scale(${{.6+.4*back(p)}})`;}}
    else if(a==='w'){{const q=(lt-parseFloat(e.dataset.i))/.22;e.style.opacity=ease(q);e.style.transform=`translateY(${{(1-ease(q))*10}}px)`;e.style.filter=`blur(${{(1-ease(q))*3}}px)`;}}
    else if(a==='zoom'){{e.style.transform=`scale(${{1.03+lt*.018}})`;e.style.transformOrigin='center 30%';}}
  }}
}};
setT(0);
}}</script></body></html>"""
(HERE / "video.html").write_text(html, encoding="utf-8")
print("cenas", len(DUR), "duração", round(sum(DUR), 1), "s")

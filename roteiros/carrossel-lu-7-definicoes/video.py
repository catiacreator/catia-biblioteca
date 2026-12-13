"""Reel 9:16 do carrossel '7 definições' (cores da Cátia: vermelho pontilhado, manteiga, creme).

Gera video.html: um ecrã 360x640 (exportado a 1080x1920) animado por window.setT(segundos).
Os tempos de cada cena vêm de NARRACAO (estimados a ~2,7 palavras/s). Quando houver voz gravada,
trocar DUR pelos tempos reais e juntar o áudio no ffmpeg (ver exportar-video.js).
"""
import json
import build as B  # reaproveita ecrãs, cores e fontes do carrossel

NARRACAO = [
    "Não publiques mais nada no Instagram sem mexer nestas sete definições.",
    "Primeiro, vai a Estado da conta e confirma que estas quatro opções têm o visto verde.",
    "Desliga o Sinalizar para análise. Podes estar a perder seguidores sem saberes.",
    "Em Privacidade da conta, deixa as tuas fotos e vídeos aparecerem no Google.",
    "Liga a Partilha e reutilização, para te poderem partilhar.",
    "Ativa as Publicações cruzadas e publicas no Instagram e no Facebook de uma vez.",
    "Em Qualidade multimédia, liga o Carregar em alta qualidade.",
    "E este é no computador: em Editar perfil, liga o Mostrar sugestões de contas.",
    "Manda isto a quem também cria conteúdo e segue a @catiacreator.",
]
DUR = [round(len(t.split()) / 3.2 + 0.7, 2) for t in NARRACAO]
FPS = 30


def chunks(text, n=4):
    w = text.split()
    return [" ".join(w[i:i + n]) for i in range(0, len(w), n)]


R, RD, BU, CR, WH = B.RED, B.RED_DEEP, B.BUTTER, B.CREAM, B.WHITE
G, S, H = B.GROT, B.SERIF, B.HAND
dots = f"background-color:{R};background-image:radial-gradient(rgba(247,233,168,.16) 1.3px,transparent 1.4px);background-size:12px 12px;"

scenes = []
# 0 — gancho
scenes.append(f"""<div class="sc">
  <img src="fotos/selfie3.jpg" style="position:absolute;left:0;top:-40px;width:100%;" data-a="zoom" data-i="0">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,0) 0%,rgba(58,15,20,.2) 35%,{RD} 66%);"></div>
  <div style="position:absolute;left:0;right:0;top:300px;text-align:center;padding:0 20px;">
    <div data-a="up" data-i=".1" style="text-align:left;padding-left:22px;font-family:{H};font-size:24px;color:{CR};transform:rotate(-6deg);">📌 guarda este post</div>
    <div data-a="up" data-i=".25" style="margin-top:8px;font-family:{G};font-weight:900;font-size:30px;line-height:.98;letter-spacing:-1.1px;color:{CR};text-transform:uppercase;">Não publiques mais nada sem mexer nestas</div>
    <div data-a="pop" data-i=".6" style="font-family:{S};font-style:italic;font-size:60px;line-height:1.05;color:{WH};">7 definições</div>
  </div></div>""")

# 1..7 — passos
for n, (a, b, how, path, device) in enumerate(B.STEPS, 1):
    laptop = "instagram.com/accounts" in device
    dev = device
    scale = "1.25" if laptop else ".9"
    scenes.append(f"""<div class="sc" style="{dots}">
  <div style="position:absolute;left:0;right:0;top:64px;text-align:center;padding:0 22px;">
    <div data-a="pop" data-i="0" style="display:inline-block;background:{BU};color:{R};font-family:{G};font-weight:900;font-size:13px;padding:4px 10px;border-radius:8px;">{n:02d} / 07</div>
    <div data-a="up" data-i=".1" style="margin-top:10px;font-family:{G};font-weight:900;font-size:21px;line-height:1;letter-spacing:-.6px;color:{CR};text-transform:uppercase;">{a}</div>
    <div data-a="up" data-i=".25" style="font-family:{S};font-style:italic;font-size:31px;line-height:1.02;color:{WH};">{b}</div>
  </div>
  <div data-a="rise" data-i=".35" style="position:absolute;left:0;right:0;top:{236 if laptop else 196}px;display:flex;justify-content:center;"><div style="transform:scale({scale});transform-origin:top center;">{dev}</div></div>
  {'<div data-a="up" data-i="1.6" style="position:absolute;left:0;right:0;top:478px;text-align:center;font-family:'+H+';font-size:22px;color:'+CR+';transform:rotate(-3deg);">atenção: só no computador!</div>' if laptop else ''}
</div>""")

# 8 — CTA
scenes.append(f"""<div class="sc">
  <img src="fotos/carro2.jpg" style="position:absolute;left:0;top:0;width:100%;" data-a="zoom" data-i="0">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,0) 25%,{RD} 70%);"></div>
  <div style="position:absolute;left:0;right:0;top:350px;text-align:center;padding:0 22px;">
    <div data-a="up" data-i=".1" style="font-family:{G};font-weight:900;font-size:24px;line-height:1;letter-spacing:-.8px;color:{CR};text-transform:uppercase;">Conheces alguém que cria conteúdo?</div>
    <div data-a="up" data-i=".3" style="font-family:{S};font-style:italic;font-size:40px;color:{WH};">manda-lhe isto</div>
    <div data-a="pop" data-i=".7" style="margin-top:12px;display:flex;justify-content:center;gap:10px;">
      <span style="font-family:{G};font-weight:900;font-size:17px;background:{BU};color:{R};padding:7px 16px;border-radius:10px;">GUARDA</span>
      <span style="font-family:{G};font-weight:900;font-size:17px;border:2px solid {BU};color:{BU};padding:5px 16px;border-radius:10px;">PARTILHA</span></div>
    <div data-a="up" data-i="1" style="margin-top:12px;font-family:{G};font-weight:700;font-size:15px;color:{BU};">@catiacreator</div>
  </div></div>""")

caps = [chunks(t) for t in NARRACAO]
html = f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>Reel 7 definições</title>
<link href="fonts/fonts.css" rel="stylesheet"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:360px;height:640px;overflow:hidden;background:{R};font-family:{G}}}
.sc{{position:absolute;inset:0;overflow:hidden;background:{R};visibility:hidden}}
.hi{{transition:none}}
#cap{{position:absolute;left:16px;right:16px;bottom:40px;text-align:center;z-index:9}}
#cap span{{display:inline-block;background:{BU};color:{R};font-family:{G};font-weight:900;font-size:19px;line-height:1.15;padding:6px 12px;border-radius:12px;text-transform:uppercase;letter-spacing:-.3px;box-shadow:0 6px 18px rgba(0,0,0,.35)}}
#hd{{position:absolute;bottom:14px;left:0;right:0;text-align:center;color:{BU};opacity:.8;font-size:11px;font-weight:500;z-index:9}}
</style></head><body>
{''.join(scenes)}
<div id="cap"><span></span></div><div id="hd">@catiacreator</div>
<script>{{
const DUR={json.dumps(DUR)}, CAPS={json.dumps(caps, ensure_ascii=False)};
const sc=[...document.querySelectorAll('.sc')], cap=document.querySelector('#cap span');
const st=[];let acc=0;for(const d of DUR){{st.push(acc);acc+=d;}}
window.TOTAL=acc;
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
const back=x=>{{x=Math.min(Math.max(x,0),1);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);}};
window.setT=t=>{{
  let k=st.findLastIndex(s=>t>=s);if(k<0)k=0;
  sc.forEach((s,i)=>s.style.visibility=i===k?'visible':'hidden');
  const lt=t-st[k], s=sc[k];
  for(const e of s.querySelectorAll('[data-a]')){{
    const p=(lt-parseFloat(e.dataset.i))/.45, a=e.dataset.a, base=e.dataset.base??(e.dataset.base=e.style.transform||'');
    if(a==='up'){{e.style.opacity=ease(p);e.style.transform=base+` translateY(${{(1-ease(p))*24}}px)`;}}
    else if(a==='pop'){{e.style.opacity=Math.min(1,Math.max(0,p*2));e.style.transform=base+` scale(${{.6+.4*back(p)}})`;}}
    else if(a==='rise'){{const q=(lt-parseFloat(e.dataset.i))/.7;e.style.opacity=ease(q);e.style.transform=`translateY(${{(1-ease(q))*260}}px)`;}}
    else if(a==='zoom'){{e.style.transform=`scale(${{1.04+lt*.02}})`;e.style.transformOrigin='center 30%';}}
  }}
  // destaque da opção certa: acende depois do telemóvel entrar, com um pulso
  s.querySelectorAll('.hi').forEach((h,j)=>{{const q=lt-1.3-j*.25;const on=q>0?1:0;const pulse=q>0&&q<.6?1+Math.sin(q/.6*Math.PI)*.06:1;
    h.style.boxShadow=on?'0 0 0 2px {BU}':'none';h.style.background=on?'rgba(247,233,168,.10)':'transparent';h.style.transform=`scale(${{pulse}})`;}});
  // legendas: blocos de 4 palavras repartidos pela cena
  const c=CAPS[k], ci=Math.min(c.length-1,Math.floor(lt/DUR[k]*c.length));
  cap.textContent=c[ci];
}};
setT(0);
}}</script></body></html>"""
(B.HERE / "video.html").write_text(html, encoding="utf-8")
print("cenas", len(DUR), "duração", round(sum(DUR), 1), "s")

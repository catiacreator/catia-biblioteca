"""Gera o carrossel 'Amanhã, publica esta sequência de stories' (6 slides, 420x525 -> 1080x1350)."""
from pathlib import Path

HERE = Path(__file__).parent
CDN = "https://d8j0ntlcm91z4.cloudfront.net/user_2yULu454DMQyBpyugCISFVtgdQ1/"
FOTO_CARRO = CDN + "hf_20261207_081911_4717e2ce-68cc-4ecf-9514-be85fa7566d1.png"
FOTO_CAFE = CDN + "hf_20261207_081915_a38e975d-a04e-4878-b6fb-a3a18ffc4082.png"
FOTO_QUARTO = CDN + "hf_20261207_081919_290f28e8-d849-46e2-9554-7159aff3b6da.png"

RED = "#5E0B15"      # vermelho escuro
RED_DEEP = "#3F060D"
BUTTER = "#F7E9A8"   # amarelo manteiga
WHITE = "#FFFFFF"
HANDLE = "@catiacreator"

# Títulos: Advercase. Texto: fonte da Gio. Enquanto não houver os ficheiros, cai em Instrument Serif.
TITLE = "'Advercase','Instrument Serif',serif"
BODY = "'GioFont','Instrument Serif',serif"


def photo_bg(url, pos="center"):
    return f"""
    <img src="{url}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};z-index:0;">
    <div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(63,6,13,.35) 0%,rgba(63,6,13,.55) 55%,rgba(63,6,13,.7) 100%);"></div>"""


def dots_bg():
    return f"""<div style="position:absolute;inset:0;z-index:0;background-color:{RED};
      background-image:radial-gradient(rgba(247,233,168,.16) 1.3px,transparent 1.4px);background-size:14px 14px;"></div>"""


def handle(color=BUTTER, opacity=.85):
    return f'<div class="body" style="position:absolute;bottom:14px;left:0;right:0;text-align:center;font-size:17px;color:{color};opacity:{opacity};z-index:3;">{HANDLE}</div>'


def iphone(url, w=150):
    h = int(w * 2.05)
    return f"""<div style="width:{w}px;height:{h}px;border-radius:26px;background:#111;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.45),0 0 0 2px {BUTTER};flex-shrink:0;position:relative;">
      <div style="width:100%;height:100%;border-radius:21px;overflow:hidden;position:relative;background:{RED_DEEP};">
        <img src="{url}" style="width:100%;height:100%;object-fit:cover;">
        <div style="position:absolute;top:6px;left:8px;right:8px;display:flex;gap:3px;">
          <div style="flex:1;height:2px;background:rgba(255,255,255,.95);border-radius:2px;"></div>
          <div style="flex:1;height:2px;background:rgba(255,255,255,.45);border-radius:2px;"></div>
          <div style="flex:1;height:2px;background:rgba(255,255,255,.45);border-radius:2px;"></div>
        </div>
      </div>
      <div style="position:absolute;top:10px;left:50%;transform:translateX(-50%);width:42px;height:12px;border-radius:8px;background:#111;"></div>
    </div>"""


slides = []

# 1 — Capa
slides.append(f"""<div class="slide">{photo_bg(FOTO_CARRO)}
  <div style="position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 26px 40px;text-align:center;">
    <h1 class="title" style="font-size:52px;line-height:.92;color:{BUTTER};text-transform:uppercase;letter-spacing:-1px;margin:0;">Amanhã,<br>publica esta<br>sequência de<br>stories<br>e…</h1>
    <div class="body" style="margin-top:22px;background:{BUTTER};color:{RED};font-size:26px;line-height:1.05;padding:12px 20px;border-radius:12px;">vais ver quanta gente te escreve</div>
  </div>{handle()}</div>""")

# 2 — Story 1 (fundo vermelho pontilhado)
slides.append(f"""<div class="slide">{dots_bg()}
  <div style="position:relative;z-index:2;height:100%;padding:26px 24px 20px;display:flex;flex-direction:column;align-items:center;">
    <div style="display:flex;gap:16px;align-items:center;width:100%;">
      <h2 class="title" style="flex:1;font-size:34px;line-height:.98;color:{BUTTER};margin:0;text-align:center;">Story 1:<br><span class="body" style="font-size:30px;">Tira uma foto enquanto preparas o teu café</span></h2>
      {iphone(FOTO_CAFE, 108)}
    </div>
    <div class="body" style="margin-top:14px;background:{BUTTER};color:{RED};font-size:21px;line-height:1.05;padding:11px 16px;border-radius:12px;text-align:center;">“Hoje não vou esperar ter vontade. Vou começar, e a vontade que chegue depois.”</div>
    <div class="body" style="margin-top:12px;font-size:24px;color:{BUTTER};">Em baixo, põe uma sondagem 👇</div>
    <div style="margin-top:8px;width:200px;border-radius:16px;overflow:hidden;background:{WHITE};box-shadow:0 6px 20px rgba(0,0,0,.3);">
      <div style="background:{RED_DEEP};color:{BUTTER};font-family:'Inter',sans-serif;font-weight:700;font-size:12px;text-align:center;padding:9px;letter-spacing:.3px;">O QUE TE CUSTA MAIS?</div>
      <div style="padding:8px;display:flex;flex-direction:column;gap:6px;font-family:'Inter',sans-serif;font-size:12px;font-weight:600;color:#222;">
        <div style="background:#EFEFF2;border-radius:10px;padding:9px 12px;">Começar</div>
        <div style="background:#EFEFF2;border-radius:10px;padding:9px 12px;">Terminar</div>
      </div>
    </div>
  </div></div>""")

# 3 — Story 2 (foto)
slides.append(f"""<div class="slide">{photo_bg(FOTO_CARRO)}
  <div style="position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 22px 44px;text-align:center;">
    <h2 class="title" style="font-size:40px;color:{BUTTER};margin:0;">Story 2:</h2>
    <div class="body" style="margin-top:8px;font-size:27px;line-height:1;color:{BUTTER};">Foto de um momento qualquer a meio do dia: a almoçar, no carro, a trabalhar</div>
    <div class="body" style="margin-top:16px;background:{BUTTER};color:{RED};font-size:21px;line-height:1.05;padding:11px 16px;border-radius:12px;">“Uma coisa que estou a aprender: não preciso de ter tudo resolvido para continuar a avançar.”</div>
    <div class="body" style="margin-top:14px;font-size:27px;color:{BUTTER};">Pergunta: também te acontece?</div>
    <div style="margin-top:10px;display:flex;align-items:center;gap:12px;">
      <div class="body" style="background:{BUTTER};color:{RED};font-size:22px;padding:8px 14px;border-radius:10px;">Sticker:</div>
      <div style="width:62px;height:62px;border-radius:50%;background:{WHITE};display:flex;align-items:center;justify-content:center;font-size:32px;box-shadow:0 4px 14px rgba(0,0,0,.3);">🙋‍♀️</div>
    </div>
  </div>{handle()}</div>""")

# 4 — Porque funciona (foto)
slides.append(f"""<div class="slide">{photo_bg(FOTO_CARRO)}
  <div style="position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 22px 44px;text-align:center;">
    <div class="body" style="background:{BUTTER};color:{RED};font-size:20px;line-height:1.05;padding:9px 14px;border-radius:12px;">Antes de te explicar porque é que funciona, toca duas vezes no ecrã ❤️</div>
    <h2 class="title" style="margin:18px 0 0;font-size:40px;color:{BUTTER};">Porque é que funciona?</h2>
    <div class="body" style="margin-top:10px;font-size:22px;line-height:1.08;color:{BUTTER};">Porque não pedes ao teu público que te escreva logo à primeira. Primeiro pedes um toque, depois que deslize e, no fim, que te responda. Quando chega à última story, já interagiu duas vezes, e escrever&#8209;te custa&#8209;lhe muito pouco.</div>
    <div class="body" style="margin-top:16px;background:{BUTTER};color:{RED};font-size:20px;padding:8px 16px;border-radius:10px;">Guarda, vais precisar disto</div>
  </div>{handle()}</div>""")

# 5 — Story 3 (fundo vermelho pontilhado)
qbox = lambda q, ph: f"""<div style="width:168px;background:{WHITE};border-radius:12px;padding:16px 10px 9px;position:relative;box-shadow:0 6px 18px rgba(0,0,0,.3);font-family:'Inter',sans-serif;text-align:center;">
      <div style="position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:24px;height:24px;border-radius:50%;background:{RED};border:2px solid {WHITE};overflow:hidden;"><img src="{FOTO_CARRO}" style="width:100%;height:100%;object-fit:cover;"></div>
      <div style="font-size:10.5px;color:#222;line-height:1.3;">{q}</div>
      <div style="margin-top:7px;background:#ECECEC;border-radius:6px;padding:6px;font-size:8.5px;color:#777;">{ph}</div></div>"""
opt = lambda t: f'<div class="body" style="background:{BUTTER};color:{RED};font-size:22px;padding:6px 14px;border-radius:10px;width:96px;text-align:center;">{t}</div>'
slides.append(f"""<div class="slide">{dots_bg()}
  <div style="position:relative;z-index:2;height:100%;padding:18px 24px 12px;display:flex;flex-direction:column;align-items:center;">
    <div style="display:flex;gap:16px;align-items:center;width:100%;">
      <h2 class="title" style="flex:1;font-size:32px;line-height:.98;color:{BUTTER};margin:0;text-align:center;">Story 3:<br><span class="body" style="font-size:28px;">Foto a fechar o dia: a cama, uma chávena, a luz a apagar&#8209;se</span></h2>
      {iphone(FOTO_QUARTO, 84)}
    </div>
    <div class="body" style="margin-top:12px;background:{BUTTER};color:{RED};font-size:21px;line-height:1.05;padding:10px 16px;border-radius:12px;text-align:center;">“Hoje não fiz tudo o que queria. Mas fiz mais do que ontem, e isso também conta.”</div>
    <div class="body" style="margin-top:6px;font-size:24px;color:{BUTTER};">Sticker: caixa de perguntas</div>
    <div style="margin-top:10px;display:flex;flex-direction:column;gap:14px;">
      <div style="display:flex;align-items:center;gap:22px;">{opt('Opção A:')}{qbox('Conta&#8209;me uma coisa que conseguiste hoje, por mais pequena que seja', 'As pessoas vão responder aqui')}</div>
      <div style="display:flex;align-items:center;gap:22px;">{opt('Opção B:')}{qbox('O que fizeste hoje que conta mesmo?', 'Escreve alguma coisa…')}</div>
    </div>
  </div></div>""")

# 6 — CTA (foto)
slides.append(f"""<div class="slide">{photo_bg(FOTO_CARRO)}
  <div style="position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 22px 44px;text-align:center;">
    <div class="body" style="font-size:32px;line-height:1;color:{BUTTER};">Queres mais 3 sequências como esta para o resto da semana?</div>
    <div style="margin-top:20px;display:flex;align-items:center;gap:12px;">
      <span class="title" style="font-size:42px;color:{BUTTER};text-transform:uppercase;">Comenta:</span>
      <span class="title" style="font-size:38px;background:{BUTTER};color:{RED};padding:6px 16px;border-radius:12px;text-transform:uppercase;">Story</span>
    </div>
    <div class="body" style="margin-top:18px;font-size:32px;color:{BUTTER};">e envio&#8209;tas por DM</div>
  </div>{handle()}</div>""")

N = len(slides)
track = "\n".join(slides)

html = f"""<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8">
<title>Carrossel: Amanhã, publica esta sequência de stories</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  /* Quando houver os ficheiros: Advercase.otf e GioFont.otf na pasta fonts/ */
  @font-face{{font-family:'Advercase';src:url('fonts/Advercase.otf');}}
  @font-face{{font-family:'GioFont';src:url('fonts/GioFont.otf');}}
  *{{box-sizing:border-box;margin:0;padding:0;}}
  body{{background:#1b1b1b;display:flex;justify-content:center;padding:30px 0;font-family:'Inter',sans-serif;}}
  .ig-frame{{width:420px;background:#000;border-radius:14px;overflow:hidden;}}
  .ig-header{{display:flex;align-items:center;gap:10px;padding:10px 12px;color:#fff;font-size:13px;font-weight:600;}}
  .ig-avatar{{width:32px;height:32px;border-radius:50%;background:{RED};border:2px solid {BUTTER};}}
  .carousel-viewport{{width:420px;height:525px;overflow:hidden;position:relative;cursor:grab;}}
  .carousel-track{{display:flex;transition:transform .35s ease;}}
  .slide{{width:420px;height:525px;flex-shrink:0;position:relative;overflow:hidden;background:{RED};}}
  .title{{font-family:{TITLE};font-weight:400;letter-spacing:-.5px;}}
  .body{{font-family:{BODY};font-weight:400;letter-spacing:-.3px;}}
  .ig-dots{{display:flex;justify-content:center;gap:5px;padding:10px;}}
  .ig-dots span{{width:6px;height:6px;border-radius:50%;background:#555;}}
  .ig-dots span.on{{background:#3897f0;}}
  .ig-caption{{color:#fff;font-size:13px;padding:0 12px 14px;line-height:1.4;}}
</style></head><body>
<div class="ig-frame">
  <div class="ig-header"><div class="ig-avatar"></div>catiacreator</div>
  <div class="carousel-viewport"><div class="carousel-track">{track}</div></div>
  <div class="ig-dots">{''.join('<span></span>' for _ in range(N))}</div>
  <div class="ig-caption"><b>catiacreator</b> Se as tuas stories têm visualizações mas ninguém te escreve, o problema não é o público. É a ordem do que lhes pedes.</div>
</div>
<script>
const track=document.querySelector('.carousel-track'),dots=[...document.querySelectorAll('.ig-dots span')];let i=0,x0=null;
function go(n){{i=Math.max(0,Math.min({N-1},n));track.style.transform=`translateX(${{-i*420}}px)`;dots.forEach((d,k)=>d.classList.toggle('on',k===i));}}
const vp=document.querySelector('.carousel-viewport');
vp.addEventListener('pointerdown',e=>x0=e.clientX);
vp.addEventListener('pointerup',e=>{{if(x0===null)return;const dx=e.clientX-x0;if(dx<-30)go(i+1);else if(dx>30)go(i-1);x0=null;}});
document.addEventListener('keydown',e=>{{if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1);}});
go(0);
</script></body></html>"""

(HERE / "index.html").write_text(html, encoding="utf-8")
print("ok", N)

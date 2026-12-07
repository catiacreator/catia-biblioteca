"""Carrossel 'Cria o hábito de dar bom dia assim nos stories' (9 slides, 420x525 -> 1080x1350)."""
from pathlib import Path

HERE = Path(__file__).parent
RED, RED_DEEP, BUTTER, WHITE = "#5E0B15", "#3F060D", "#F7E9A8", "#FFFFFF"
HANDLE = "@catiacreator"
TITLE = "'Advercase','Instrument Serif',serif"
BODY = "'GioFont','Instrument Serif',serif"
NB = "&#8209;"  # hífen que não parte


def dots_bg():
    return f"""<div style="position:absolute;inset:0;z-index:0;background-color:{RED};
      background-image:radial-gradient(rgba(247,233,168,.16) 1.3px,transparent 1.4px);background-size:14px 14px;"></div>"""


def handle():
    return f'<div class="body" style="position:absolute;bottom:12px;left:0;right:0;text-align:center;font-size:16px;color:{BUTTER};opacity:.8;z-index:3;">{HANDLE}</div>'


def story_screen(kind, val, overlay, sticker):
    """Conteúdo do ecrã de uma story: foto ou cor, texto por cima e um sticker."""
    if kind == "photo":
        bg = f'<img src="fotos/{val}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;">' \
             '<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.35));"></div>'
    else:
        bg = f'<div style="position:absolute;inset:0;background:{val};"></div>'
    return f"""{bg}
      <div style="position:absolute;top:30px;left:8px;right:8px;text-align:center;font-family:'Inter',sans-serif;font-weight:700;font-size:11px;line-height:1.25;color:{WHITE};text-shadow:0 1px 4px rgba(0,0,0,.5);">{overlay}</div>
      <div style="position:absolute;bottom:22px;left:8px;right:8px;display:flex;justify-content:center;">{sticker}</div>"""


def iphone(screen, w=150):
    h = int(w * 2.05)
    return f"""<div style="width:{w}px;height:{h}px;border-radius:26px;background:#111;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.45),0 0 0 2px {BUTTER};flex-shrink:0;position:relative;">
      <div style="width:100%;height:100%;border-radius:21px;overflow:hidden;position:relative;background:{RED_DEEP};">{screen}
        <div style="position:absolute;top:6px;left:8px;right:8px;display:flex;gap:3px;">
          <div style="flex:1;height:2px;background:rgba(255,255,255,.95);border-radius:2px;"></div>
          <div style="flex:1;height:2px;background:rgba(255,255,255,.45);border-radius:2px;"></div>
        </div>
      </div>
      <div style="position:absolute;top:10px;left:50%;transform:translateX(-50%);width:40px;height:11px;border-radius:8px;background:#111;"></div>
    </div>"""


# stickers (versões em miniatura dos do Instagram)
def poll(q, a, b):
    return f"""<div style="width:112px;border-radius:10px;overflow:hidden;background:{WHITE};font-family:'Inter',sans-serif;box-shadow:0 3px 10px rgba(0,0,0,.3);">
      <div style="background:{RED_DEEP};color:{BUTTER};font-weight:700;font-size:7.5px;text-align:center;padding:5px;">{q}</div>
      <div style="padding:4px;display:flex;flex-direction:column;gap:3px;font-size:7.5px;font-weight:600;color:#222;">
        <div style="background:#EFEFF2;border-radius:6px;padding:5px 7px;">{a}</div><div style="background:#EFEFF2;border-radius:6px;padding:5px 7px;">{b}</div></div></div>"""


def qbox(q):
    return f"""<div style="width:112px;background:{WHITE};border-radius:9px;padding:8px 6px 5px;font-family:'Inter',sans-serif;text-align:center;box-shadow:0 3px 10px rgba(0,0,0,.3);">
      <div style="font-size:7.5px;color:#222;line-height:1.3;">{q}</div>
      <div style="margin-top:4px;background:#ECECEC;border-radius:4px;padding:3px;font-size:6px;color:#777;">Escreve aqui…</div></div>"""


def slider(q, emoji):
    return f"""<div style="width:112px;background:{WHITE};border-radius:9px;padding:7px 8px;font-family:'Inter',sans-serif;text-align:center;box-shadow:0 3px 10px rgba(0,0,0,.3);">
      <div style="font-size:7.5px;font-weight:700;color:#222;">{q}</div>
      <div style="margin-top:6px;height:4px;border-radius:3px;background:linear-gradient(90deg,{RED},#F2A0B0);position:relative;">
        <span style="position:absolute;left:62%;top:-8px;font-size:14px;">{emoji}</span></div></div>"""


def music(t):
    return f"""<div style="background:{WHITE};border-radius:8px;padding:5px 8px;font-family:'Inter',sans-serif;font-size:7.5px;font-weight:600;color:#222;box-shadow:0 3px 10px rgba(0,0,0,.3);">🎵 {t}</div>"""


DAYS = [
    ("Segunda", "Bom dia com intenção",
     "Mostra o teu café e diz o que queres fazer esta semana. Depois devolve a pergunta.",
     ("photo", "cafe.jpg"), "Bom dia ☀️<br>Esta semana quero acabar aquilo que adio há meses.",
     qbox("E tu, o que queres fazer esta semana?")),
    ("Terça", "Bom dia com bastidores",
     "Mostra onde estás e deixa um pouco de mistério sobre o que estás a preparar.",
     ("photo", "carro.jpg"), "Bom dia 🚗<br>A caminho de gravar uma coisa que vais adorar.",
     poll("Adivinhas o que é?", "Um Reel novo", "Uma surpresa")),
    ("Quarta", "Bom dia com uma dica",
     "Uma dica do teu tema numa só frase. Pequena o suficiente para caber numa manhã.",
     ("color", RED), "Bom dia ✨<br>Dica de quarta: grava 3 vídeos de uma vez e ganhas a semana.",
     slider("Útil?", "🔥")),
    ("Quinta", "Bom dia com uma pergunta leve",
     "Uma escolha simples entre duas coisas. Responder custa um toque.",
     ("photo", "selfie3.jpg"), "Bom dia de Paris 🇫🇷<br>Pergunta séria para começar o dia:",
     poll("Croissant ou pastel de nata?", "Croissant", "Pastel de nata")),
    ("Sexta", "Bom dia com uma conquista",
     "Partilha uma coisa boa da semana, por mais pequena que seja, e pede a deles.",
     ("photo", "carro2.jpg"), "Bom dia 🙌<br>A melhor coisa desta semana: voltei a gravar sem medo.",
     qbox("Conta-me uma coisa boa da tua semana")),
    ("Sábado", "Bom dia sem pressa",
     "Nada de trabalho. Uma foto do teu sábado e uma música. A tua presença também conta.",
     ("photo", "selfie2.jpg"), "Bom dia, sábado 🤍",
     music("A música da tua manhã")),
    ("Domingo", "Bom dia com uma palavra",
     "Fecha a semana a pedir uma só palavra para a semana que vem. É fácil e muita gente responde.",
     ("color", BUTTER), f'<span style="color:{RED};text-shadow:none;">Bom dia, domingo ☕<br>Uma palavra para a semana que vem?</span>',
     qbox("A minha palavra é…")),
]

slides = []

# 1 — Capa
slides.append(f"""<div class="slide">
  <img src="fotos/selfie2.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 30%;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(63,6,13,.75) 0%,rgba(63,6,13,.35) 45%,rgba(63,6,13,.15) 65%,rgba(63,6,13,.6) 100%);"></div>
  <div style="position:relative;z-index:2;padding:28px 26px 0;text-align:center;">
    <h1 class="title" style="font-size:42px;line-height:.94;color:{BUTTER};text-transform:uppercase;letter-spacing:-1px;">Cria o hábito<br>de dar bom dia<br>assim nos stories</h1>
  </div>
  <div style="position:absolute;left:0;right:0;bottom:44px;z-index:2;text-align:center;">
    <div class="body" style="display:inline-block;background:{BUTTER};color:{RED};font-size:22px;padding:8px 16px;border-radius:12px;">uma ideia para cada dia da semana</div>
  </div>{handle()}</div>""")

# 2 — Porquê
slides.append(f"""<div class="slide">{dots_bg()}
  <div style="position:relative;z-index:2;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:0 30px 30px;text-align:center;">
    <h2 class="title" style="font-size:40px;color:{BUTTER};line-height:1;">Porque é que o bom dia funciona?</h2>
    <div class="body" style="margin-top:16px;font-size:23px;line-height:1.1;color:{BUTTER};">Quem te vê todas as manhãs começa a contar contigo. Como o café da mesma pastelaria: não é o melhor da cidade, é o que já faz parte do dia.</div>
    <div class="body" style="margin-top:18px;background:{BUTTER};color:{RED};font-size:22px;line-height:1.05;padding:10px 16px;border-radius:12px;">Não é sobre publicar mais. É sobre aparecer sempre à mesma hora.</div>
  </div>{handle()}</div>""")

# 3 a 9 — dias
for day, name, how, (kind, val), overlay, sticker in DAYS:
    slides.append(f"""<div class="slide">{dots_bg()}
  <div style="position:relative;z-index:2;height:100%;display:flex;align-items:center;gap:18px;padding:0 24px 30px;">
    <div style="flex:1;">
      <div class="body" style="display:inline-block;background:{BUTTER};color:{RED};font-size:18px;padding:4px 12px;border-radius:8px;">{day}</div>
      <h2 class="title" style="margin-top:12px;font-size:36px;line-height:.98;color:{BUTTER};">{name}</h2>
      <div class="body" style="margin-top:12px;font-size:20px;line-height:1.1;color:{BUTTER};opacity:.92;">{how}</div>
    </div>
    {iphone(story_screen(kind, val, overlay, sticker), 168)}
  </div>{handle()}</div>""")

# 10 — CTA
slides.append(f"""<div class="slide">
  <img src="fotos/selfie3.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 35%;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(63,6,13,.2) 0%,rgba(63,6,13,.45) 45%,rgba(63,6,13,.85) 100%);"></div>
  <div style="position:absolute;left:0;right:0;bottom:18px;z-index:2;padding:0 26px;text-align:center;">
    <div class="body" style="font-size:26px;line-height:1;color:{BUTTER};">Começa amanhã de manhã. Uma story chega.</div>
    <div style="margin-top:10px;display:flex;justify-content:center;gap:10px;">
      <span class="title" style="font-size:28px;background:{BUTTER};color:{RED};padding:5px 14px;border-radius:10px;">Guarda</span>
      <span class="title" style="font-size:28px;border:2px solid {BUTTER};color:{BUTTER};padding:3px 14px;border-radius:10px;">Partilha</span>
    </div>
    <div class="body" style="margin-top:8px;font-size:20px;color:{BUTTER};">e segue {HANDLE} para mais ideias</div>
  </div></div>""")

N = len(slides)
html = f"""<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8">
<title>Carrossel: Cria o hábito de dar bom dia assim nos stories</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="../fonts/fonts.css" rel="stylesheet">
<style>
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
  <div class="carousel-viewport"><div class="carousel-track">{''.join(slides)}</div></div>
  <div class="ig-dots">{''.join('<span></span>' for _ in range(N))}</div>
  <div class="ig-caption"><b>catiacreator</b> Um bom dia nos stories, todos os dias, à mesma hora. Guarda e começa amanhã.</div>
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

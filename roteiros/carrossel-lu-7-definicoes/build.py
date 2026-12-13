"""Carrossel 'Não publiques mais nada sem mexer nestas 7 definições' (modelado do Reel da Lu, 9 slides).

Estilo pontilhado vermelho, versão 2:
- fundo dos slides #551A20 com pontos manteiga;
- fontes da capa: grotesca pesada em maiúsculas (Inter 900, creme) + serifa itálica (Playfair Display, branco)
  + nota manuscrita (Caveat) com seta;
- o resto igual ao estilo pontilhado (caixas manteiga, iPhone com aro manteiga, @catiacreator em baixo).
Os ecrãs do Instagram são recriações desenhadas em código (servem de 'print' da funcionalidade).
"""
from pathlib import Path

HERE = Path(__file__).parent
RED, RED_DEEP, BUTTER, CREAM, WHITE = "#551A20", "#3A0F14", "#F7E9A8", "#EDE5C0", "#FFFFFF"
GREEN = "#34C759"
HANDLE = "@catiacreator"
GROT = "'Inter',system-ui,sans-serif"
SERIF = "'Playfair Display',Georgia,serif"
HAND = "'Caveat',cursive"


def dots_bg():
    return f"""<div style="position:absolute;inset:0;z-index:0;background-color:{RED};
      background-image:radial-gradient(rgba(247,233,168,.16) 1.3px,transparent 1.4px);background-size:14px 14px;"></div>"""


def handle(color=BUTTER):
    return f'<div style="position:absolute;bottom:12px;left:0;right:0;text-align:center;font-family:{GROT};font-weight:500;font-size:12px;letter-spacing:.3px;color:{color};opacity:.8;z-index:3;">{HANDLE}</div>'


def arrow(w=46, h=40, rot=0):
    """Seta desenhada à mão (curva + ponta)."""
    return f"""<svg width="{w}" height="{h}" viewBox="0 0 46 40" style="transform:rotate({rot}deg);overflow:visible">
      <path d="M6 3 C 4 18, 14 30, 38 33" fill="none" stroke="{CREAM}" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M31 27 L 39 33 L 31 38" fill="none" stroke="{CREAM}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


# ---------- ecrãs do Instagram (recriados) ----------
def toggle(on=True):
    bg = GREEN if on else "#3A3A3C"
    pos = "right:2px" if on else "left:2px"
    return f'<span style="flex:none;width:26px;height:15px;border-radius:9px;background:{bg};position:relative;display:inline-block;"><span style="position:absolute;top:2px;{pos};width:11px;height:11px;border-radius:50%;background:#fff;"></span></span>'


def check():
    return f'<span style="flex:none;width:14px;height:14px;border-radius:50%;background:{GREEN};color:#fff;font-size:9px;font-weight:900;display:inline-flex;align-items:center;justify-content:center;">✓</span>'


def row(label, right="", hi=False, sub=""):
    ring = f"box-shadow:0 0 0 2px {BUTTER};background:rgba(247,233,168,.10);" if hi else ""
    s = f'<div style="font-size:6.5px;color:#9a9a9f;margin-top:2px;line-height:1.25;">{sub}</div>' if sub else ""
    cls = ' class="hi"' if hi else ""
    return f"""<div{cls} style="display:flex;align-items:center;gap:6px;padding:7px 7px;border-radius:7px;{ring}">
      <div style="flex:1;font-size:8.5px;color:#f2f2f2;line-height:1.2;">{label}{s}</div>{right}</div>"""


def filler():
    """Linhas esbatidas por baixo, para o ecrã parecer um print real."""
    bars = "".join(f'<div style="display:flex;align-items:center;gap:6px;padding:7px;"><div style="height:6px;width:{w}%;background:#1c1c1e;border-radius:3px;"></div></div>' for w in (62, 48, 70, 40, 56, 66, 44))
    return f'<div style="margin-top:10px;border-top:1px solid #1a1a1a;padding:4px;opacity:.9;">{bars}</div>'


def screen(title, rows, note=""):
    n = f'<div style="margin:8px 8px 0;font-size:6.5px;color:#9a9a9f;line-height:1.35;">{note}</div>' if note else ""
    return f"""<div style="position:absolute;inset:0;background:#000;font-family:{GROT};padding-top:26px;">
      <div style="display:flex;align-items:center;gap:6px;padding:0 8px 8px;border-bottom:1px solid #222;">
        <span style="color:#fff;font-size:12px;">‹</span>
        <span style="flex:1;text-align:center;color:#fff;font-weight:700;font-size:9.5px;margin-right:10px;">{title}</span></div>
      <div style="padding:6px 4px;display:flex;flex-direction:column;gap:2px;">{''.join(rows)}</div>{n}{filler()}</div>"""


def iphone(scr, w=170):
    h = int(w * 2.05)
    return f"""<div style="width:{w}px;height:{h}px;border-radius:26px;background:#111;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.45),0 0 0 2px {BUTTER};flex-shrink:0;position:relative;">
      <div style="width:100%;height:100%;border-radius:21px;overflow:hidden;position:relative;background:#000;">{scr}</div>
      <div style="position:absolute;top:10px;left:50%;transform:translateX(-50%);width:42px;height:11px;border-radius:8px;background:#111;"></div>
    </div>"""


def laptop(w=230):
    """Ecrã de computador para a definição que só existe na versão web."""
    return f"""<div style="width:{w}px;flex-shrink:0;">
      <div style="background:#111;border-radius:10px 10px 0 0;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.45),0 0 0 2px {BUTTER};">
        <div style="background:#000;border-radius:5px;height:{int(w*.62)}px;font-family:{GROT};padding:8px;overflow:hidden;">
          <div style="display:flex;gap:3px;margin-bottom:7px;"><i style="width:5px;height:5px;border-radius:50%;background:#ff5f57"></i><i style="width:5px;height:5px;border-radius:50%;background:#febc2e"></i><i style="width:5px;height:5px;border-radius:50%;background:#28c840"></i>
            <span style="flex:1;margin-left:6px;height:7px;border-radius:4px;background:#1c1c1e;font-size:5px;color:#888;line-height:7px;padding-left:4px;">instagram.com/accounts/edit</span></div>
          <div style="color:#fff;font-weight:700;font-size:9px;margin-bottom:6px;">Editar perfil</div>
          <div style="height:7px;width:70%;background:#1c1c1e;border-radius:3px;margin-bottom:4px;"></div>
          <div style="height:7px;width:55%;background:#1c1c1e;border-radius:3px;margin-bottom:8px;"></div>
          <div class="hi" style="display:flex;align-items:center;gap:6px;padding:6px;border-radius:6px;box-shadow:0 0 0 2px {BUTTER};background:rgba(247,233,168,.10);">
            <div style="flex:1;color:#f2f2f2;font-size:7.5px;line-height:1.25;">Mostrar sugestões de contas nos perfis<div style="font-size:5.5px;color:#9a9a9f;margin-top:2px;">Escolhe se as pessoas podem ver sugestões de contas semelhantes no teu perfil.</div></div>{toggle(True)}</div>
        </div></div>
      <div style="height:9px;background:#2a2a2a;border-radius:0 0 12px 12px;margin:0 -10px;box-shadow:0 0 0 2px {BUTTER};"></div>
    </div>"""


# ---------- conteúdo (modelado: mesma ideia, outras palavras) ----------
STEPS = [
    ("Confirma se o&nbsp;teu", "alcance está travado",
     "Se alguma destas opções não tiver o visto verde, o Instagram está a mostrar-te a menos gente.",
     "Definições › Estado da conta",
     iphone(screen("Estado da conta", [
         row("Conteúdo removido", check(), True), row("O que pode ser recomendado", check(), True),
         row("Funcionalidades que não podes usar", check(), True), row("Conta em risco de ser desativada", check(), True)],
         "Tudo em verde: a tua conta pode aparecer a quem ainda não te segue."))),
    ("Desliga o", "Sinalizar para análise",
     "Com esta opção ligada, podes estar a perder seguidores novos sem dares por isso.",
     "Definições e atividade › Seguir e convidar amigos",
     iphone(screen("Seguir e convidar amigos", [
         row("Seguir e convidar amigos", '<span style="color:#666;font-size:9px">›</span>'),
         row("Sinalizar para análise", toggle(False), True, "Contas suspeitas que te seguem ficam pendentes."),
         row("Convidar amigos por SMS", '<span style="color:#666;font-size:9px">›</span>')]))),
    ("Deixa-te encontrar", "no Google",
     "As tuas fotos e vídeos passam a aparecer nas pesquisas. Mais uma porta de entrada para o teu perfil.",
     "Definições › Privacidade da conta",
     iphone(screen("Privacidade da conta", [
         row("Conta privada", toggle(False)),
         row("Fotos e vídeos públicos nos resultados de pesquisa", toggle(True), True, "Permite que apareçam em motores de pesquisa como o Google.")]))),
    ("Liga a", "Partilha e reutilização",
     "Deixa que os outros partilhem e reaproveitem o teu conteúdo. Cada partilha leva-te a gente nova.",
     "Definições › Partilha e reutilização",
     iphone(screen("Partilha e reutilização", [
         row("Publicações e Reels nas stories", toggle(True), True),
         row("Remixes de publicações e Reels", toggle(True), True),
         row("Partilha por mensagem", toggle(True))]))),
    ("Ativa as", "Publicações cruzadas",
     "Publicas uma vez e o teu conteúdo sai no Instagram e no Facebook ao mesmo tempo.",
     "Definições › Publicações cruzadas",
     iphone(screen("Publicações cruzadas", [
         row("Publicações", toggle(True), True, "Partilhar no Facebook"),
         row("Reels", toggle(True), True, "Partilhar no Facebook"),
         row("Stories", toggle(True), True, "Partilhar no Facebook")]))),
    ("Publica sempre&nbsp;em", "alta qualidade",
     "Sem isto, os teus Reels podem perder nitidez quando os carregas.",
     "Definições › Qualidade multimédia",
     iphone(screen("Qualidade multimédia", [
         row("Usar menos dados móveis", toggle(False)),
         row("Carregar em alta qualidade", toggle(True), True, "Carrega sempre na melhor qualidade, mesmo que demore mais.")]))),
    ("Faz com que&nbsp;te", "recomendem",
     "Com esta opção, o teu perfil aparece como sugestão a quem segue contas parecidas com a tua.",
     "No computador › Editar perfil",
     laptop()),
]

slides = []

# 1 — Capa (combinação de fontes: grotesca creme + itálico branco + nota à mão)
slides.append(f"""<div class="slide">
  <div style="position:absolute;inset:0;background:{RED_DEEP};"></div>
  <img src="fotos/selfie3.jpg" style="position:absolute;left:0;top:-95px;width:100%;height:auto;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,.1) 0%,rgba(58,15,20,.15) 30%,rgba(58,15,20,.75) 55%,rgba(58,15,20,.97) 72%,#3A0F14 100%);"></div>
  <div style="position:absolute;left:0;right:0;bottom:30px;z-index:2;text-align:center;padding:0 22px;">
    <div style="position:relative;text-align:left;padding-left:34px;margin-bottom:-4px;">
      <span style="font-family:{HAND};font-size:24px;color:{CREAM};display:inline-block;transform:rotate(-6deg);">📌 guarda este post</span>
      <div style="margin:-2px 0 0 54px;">{arrow()}</div></div>
    <div style="font-family:{GROT};font-weight:900;font-size:33px;line-height:.98;letter-spacing:-1.2px;color:{CREAM};text-transform:uppercase;">Não publiques mais nada sem mexer nestas</div>
    <div style="font-family:{SERIF};font-style:italic;font-weight:400;font-size:58px;line-height:1.02;color:{WHITE};letter-spacing:-1px;margin-top:2px;">7 definições</div>
    <div style="font-family:{GROT};font-weight:500;font-size:13.5px;color:{CREAM};margin-top:8px;opacity:.95;">e vê o teu alcance a mudar…</div>
  </div></div>""")

def text_block(n, a, b, how, path, center=False):
    al = "center" if center else "left"
    return f"""<div style="text-align:{al};">
      <div style="display:inline-block;background:{BUTTER};color:{RED};font-family:{GROT};font-weight:900;font-size:13px;padding:4px 10px;border-radius:8px;letter-spacing:.5px;">{n:02d} / 07</div>
      <div style="margin-top:12px;font-family:{GROT};font-weight:900;font-size:{20 if center else 21}px;line-height:1;letter-spacing:-.6px;color:{CREAM};text-transform:uppercase;">{a}</div>
      <div style="font-family:{SERIF};font-style:italic;font-weight:400;font-size:{32 if center else 31}px;line-height:1.02;color:{WHITE};letter-spacing:-.5px;">{b}</div>
      <div style="margin-top:10px;font-family:{GROT};font-weight:500;font-size:13px;line-height:1.35;color:{CREAM};opacity:.95;">{how}</div>
      <div style="margin-top:12px;display:inline-block;background:{BUTTER};color:{RED};font-family:{GROT};font-weight:700;font-size:11.5px;line-height:1.25;padding:7px 10px;border-radius:10px;">{path}</div>
    </div>"""


# 2 a 8 — uma definição por slide
for n, (a, b, how, path, device) in enumerate(STEPS, 1):
    if "instagram.com/accounts" in device:  # versão computador
        layout = f"""<div style="position:relative;z-index:2;height:100%;display:flex;flex-direction:column;align-items:center;padding:26px 26px 34px;">
      {text_block(n, a, b, how, path, center=True)}
      <div style="margin-top:auto;">{device}</div>
      <div style="margin-top:8px;font-family:{HAND};font-size:20px;color:{CREAM};transform:rotate(-3deg);">atenção: esta só aparece no computador!</div></div>"""
    else:
        layout = f"""<div style="position:relative;z-index:2;height:100%;display:flex;align-items:center;gap:16px;padding:0 22px 30px 24px;">
      <div style="flex:1;min-width:0;">{text_block(n, a, b, how, path)}</div>{device}</div>"""
    slides.append(f'<div class="slide">{dots_bg()}{layout}{handle()}</div>')

# 9 — CTA
slides.append(f"""<div class="slide">
  <img src="fotos/carro2.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 30%;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,.15) 0%,rgba(58,15,20,.45) 45%,rgba(58,15,20,.9) 100%);"></div>
  <div style="position:absolute;left:0;right:0;bottom:22px;z-index:2;padding:0 26px;text-align:center;">
    <div style="font-family:{GROT};font-weight:900;font-size:24px;line-height:1;letter-spacing:-.8px;color:{CREAM};text-transform:uppercase;">Conheces alguém que cria conteúdo?</div>
    <div style="font-family:{SERIF};font-style:italic;font-size:36px;line-height:1.05;color:{WHITE};">manda-lhe isto</div>
    <div style="margin-top:12px;display:flex;justify-content:center;gap:10px;">
      <span style="font-family:{GROT};font-weight:900;font-size:17px;background:{BUTTER};color:{RED};padding:7px 16px;border-radius:10px;text-transform:uppercase;">Guarda</span>
      <span style="font-family:{GROT};font-weight:900;font-size:17px;border:2px solid {BUTTER};color:{BUTTER};padding:5px 16px;border-radius:10px;text-transform:uppercase;">Partilha</span>
    </div>
    <div style="margin-top:10px;font-family:{GROT};font-weight:500;font-size:13px;color:{CREAM};">e segue {HANDLE} para aprenderes a criar conteúdo na prática</div>
  </div></div>""")

N = len(slides)
html = f"""<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8">
<title>Carrossel: Não publiques mais nada sem mexer nestas 7 definições</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="fonts/fonts.css" rel="stylesheet">
<style>
  *{{box-sizing:border-box;margin:0;padding:0;}}
  body{{background:#1b1b1b;display:flex;justify-content:center;padding:30px 0;font-family:{GROT};}}
  .ig-frame{{width:420px;background:#000;border-radius:14px;overflow:hidden;}}
  .ig-header{{display:flex;align-items:center;gap:10px;padding:10px 12px;color:#fff;font-size:13px;font-weight:600;}}
  .ig-avatar{{width:32px;height:32px;border-radius:50%;background:{RED};border:2px solid {BUTTER};}}
  .carousel-viewport{{width:420px;height:525px;overflow:hidden;position:relative;cursor:grab;}}
  .carousel-track{{display:flex;transition:transform .35s ease;}}
  .slide{{width:420px;height:525px;flex-shrink:0;position:relative;overflow:hidden;background:{RED};}}
  .ig-dots{{display:flex;justify-content:center;gap:5px;padding:10px;}}
  .ig-dots span{{width:6px;height:6px;border-radius:50%;background:#555;}}
  .ig-dots span.on{{background:#3897f0;}}
  .ig-caption{{color:#fff;font-size:13px;padding:0 12px 14px;line-height:1.4;}}
</style></head><body>
<div class="ig-frame">
  <div class="ig-header"><div class="ig-avatar"></div>catiacreator</div>
  <div class="carousel-viewport"><div class="carousel-track">{''.join(slides)}</div></div>
  <div class="ig-dots">{''.join('<span></span>' for _ in range(N))}</div>
  <div class="ig-caption"><b>catiacreator</b> Sete definições que mudam quem te vê. Guarda e faz hoje, demora 5 minutos.</div>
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

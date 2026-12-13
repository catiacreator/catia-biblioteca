"""Reel 9:16 'Texto com cara de IA' (modelado do Reel da Lu Dc88kJ7gHEl).

Estilo «papel e caneta vermelha», diferente do pontilhado: folha de caderno creme, marcador vermelho a riscar,
post-its manteiga, ecrãs do ChatGPT desenhados e fotos da Cátia. Sem som (narração em narracao.md).
Todo o conteúdo fica dentro das zonas seguras do Reels (verificar com node medir.js).
Gera video.html (360x640 -> 1080x1920 com exportar-video.js).
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
R, RD, BU, CR, WH, INK = "#551A20", "#3A0F14", "#F7E9A8", "#EDE5C0", "#FFFFFF", "#2A1416"
PEN = "#C2162F"  # caneta vermelha
G, S, H = "'Inter',system-ui,sans-serif", "'Playfair Display',Georgia,serif", "'Caveat',cursive"
PAPER = ("background-color:#F8F2E6;background-image:linear-gradient(90deg,transparent 46px,rgba(194,22,47,.35) 46px,rgba(194,22,47,.35) 47px,transparent 47px),"
         "repeating-linear-gradient(180deg,transparent 0 25px,rgba(85,26,32,.10) 25px 26px);")

DUR = [5.0, 5.0, 6.0, 8.0, 8.0, 7.0, 6.0, 6.0, 7.0]


def W(text, t0, step=.06):
    out, t = [], t0
    for w in text.split():
        out.append(f'<span data-a="w" data-i="{t:.2f}" style="display:inline-block;">{w}</span>')
        t += step
    return " ".join(out)


def risco(t0, color=PEN, h=4, rot=-2):
    """Risco de marcador por cima do texto (cresce da esquerda para a direita)."""
    return f'<span class="strike" data-i="{t0}" style="position:absolute;left:-4px;right:-4px;top:50%;height:{h}px;margin-top:-{h//2}px;background:{color};border-radius:3px;transform:rotate({rot}deg) scaleX(0);transform-origin:left center;"></span>'


def marca(t0, color="rgba(247,233,168,.95)"):
    """Marcador amarelo por trás do texto."""
    return f'<span class="mark" data-i="{t0}" style="position:absolute;left:-3px;right:-3px;top:18%;bottom:6%;background:{color};border-radius:3px;z-index:-1;transform:scaleX(0);transform-origin:left center;"></span>'


def foto(src, pos="center", dim=.35):
    return f'''<img data-bg src="{src}" data-a="kb" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};">
  <div data-bg style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(42,20,22,{dim * .5}) 0%,rgba(42,20,22,{dim}) 45%,rgba(42,20,22,.88) 100%);"></div>'''


# 0 — gancho: foto, balão do ChatGPT e o chavão riscado
S0 = f"""<div class="sc" style="background:{RD}">{foto("01-computador.jpg", "50% 30%", .3)}
  <div class="fg">
    <div style="position:absolute;left:30px;right:30px;top:150px;">
      <div data-a="up" data-i=".1" style="font-family:{G};font-weight:900;font-size:30px;line-height:1.02;letter-spacing:-1px;color:#fff;text-transform:uppercase;text-shadow:0 3px 18px rgba(0,0,0,.5);">Percebes logo quando um texto foi escrito por IA?</div>
      <div data-box data-a="pop" data-i="1.2" style="margin-top:18px;display:flex;gap:8px;align-items:flex-start;">
        <div style="flex:none;width:26px;height:26px;border-radius:50%;background:#10A37F;color:#fff;font-family:{G};font-weight:900;font-size:12px;display:flex;align-items:center;justify-content:center;">AI</div>
        <div style="background:#fff;border-radius:4px 16px 16px 16px;padding:10px 12px;font-family:{G};font-size:15px;font-weight:600;color:#222;line-height:1.35;box-shadow:0 8px 24px rgba(0,0,0,.35);">
          <span style="position:relative;display:inline-block;"><span id="typ0"></span>{risco(3.0, PEN, 4)}</span></div></div>
      <div data-a="stamp" data-i="3.4" style="margin:12px 0 0 120px;display:inline-block;font-family:{H};font-size:30px;color:{BU};transform:rotate(-6deg);text-shadow:0 2px 10px rgba(0,0,0,.5);">cara de IA 🚩</div>
    </div></div></div>"""

# 1 — promessa: interruptores robô / natural
def interruptor(label, idn):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:14px;padding:12px 14px;margin-top:10px;box-shadow:0 4px 14px rgba(85,26,32,.12);">
      <span style="font-family:{G};font-weight:800;font-size:16px;color:{INK};">{label}</span>
      <span id="{idn}" style="width:46px;height:26px;border-radius:14px;position:relative;display:inline-block;"><i style="position:absolute;top:3px;width:20px;height:20px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.3);"></i></span></div>'''


S1 = f"""<div class="sc" style="{PAPER}"><div class="fg">
  <div style="position:absolute;left:58px;right:44px;top:140px;">
    <div data-a="up" data-i=".1" style="font-family:{H};font-size:34px;color:{PEN};line-height:1;transform:rotate(-3deg);">uma configuração</div>
    <div style="margin-top:8px;font-family:{G};font-weight:900;font-size:24px;line-height:1.08;color:{R};text-transform:uppercase;letter-spacing:-.6px;">{W("para o teu ChatGPT escrever como gente", .4, .07)}</div>
    <div data-box data-a="pop" data-i="1.4" style="margin-top:22px;">{interruptor("🤖 Modo robô", "sw1")}{interruptor("💬 Modo natural", "sw2")}</div>
  </div></div></div>"""

# 2 — onde fica: telemóvel com as definições do ChatGPT
def linha(txt, idn, sub=""):
    s = f'<div style="font-size:8px;color:#8a8a8a;margin-top:2px;">{sub}</div>' if sub else ""
    return f'<div id="{idn}" style="padding:9px 10px;border-radius:9px;font-family:{G};font-size:11px;font-weight:600;color:#222;display:flex;justify-content:space-between;align-items:center;"><div>{txt}{s}</div><span style="color:#aaa;">›</span></div>'


S2 = f"""<div class="sc" style="background:{R}">
  <div data-bg style="position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,rgba(247,233,168,.18),transparent 60%);"></div>
  <div class="fg">
    <div style="position:absolute;left:0;right:0;top:110px;text-align:center;">
      <div style="font-family:{G};font-weight:900;font-size:20px;color:{CR};text-transform:uppercase;letter-spacing:-.4px;">{W("Abre as definições do ChatGPT", .1, .07)}</div></div>
    <div data-box data-a="rise" data-i=".3" style="position:absolute;left:50%;top:150px;margin-left:-86px;width:172px;height:330px;border-radius:26px;background:#111;padding:6px;box-shadow:0 0 0 2px {BU},0 14px 30px rgba(0,0,0,.45);">
      <div style="position:relative;width:100%;height:100%;border-radius:21px;overflow:hidden;background:#F7F7F8;padding:30px 8px 8px;">
        <div id="crumb" style="font-family:{G};font-weight:800;font-size:12px;color:#111;margin:0 4px 10px;">Definições</div>
        <div id="pane1">{linha("Geral", "l1")}{linha("Personalização", "l2", "Instruções personalizadas, memória")}{linha("Dados", "l3")}{linha("Segurança", "l4")}</div>
        <div id="pane2" style="position:absolute;left:8px;right:8px;top:62px;opacity:0;">{linha("Memória", "m1")}{linha("Instruções personalizadas", "m2", "Como queres que o ChatGPT responda?")}</div>
        <div id="tap" style="position:absolute;width:30px;height:30px;border-radius:50%;background:rgba(194,22,47,.35);box-shadow:0 0 0 2px {PEN};opacity:0;"></div>
      </div></div>
  </div></div>"""

# 3 — o texto a colar (escrito à máquina, com marcador)
INSTR = "Escreve em português de forma natural, clara e próxima, como uma pessoa inteligente a explicar algo de forma simples."
S3 = f"""<div class="sc" style="{PAPER}"><div class="fg">
  <div style="position:absolute;left:30px;right:30px;top:110px;">
    <div data-a="up" data-i=".1" style="font-family:{H};font-size:30px;color:{PEN};transform:rotate(-2deg);">cola isto ↓</div>
    <div data-box data-a="pop" data-i=".4" style="margin-top:10px;background:#fff;border-radius:14px;border:1.5px solid #D9D9E3;padding:12px 14px 14px;box-shadow:0 10px 26px rgba(85,26,32,.15);">
      <div style="font-family:{G};font-weight:700;font-size:10px;color:#8a8a8a;letter-spacing:.4px;margin-bottom:6px;">INSTRUÇÕES PERSONALIZADAS</div>
      <div style="font-family:{G};font-weight:500;font-size:15.5px;line-height:1.45;color:#222;min-height:150px;"><span id="typ3"></span><span id="caret3" style="display:inline-block;width:2px;height:17px;background:#222;vertical-align:-3px;margin-left:1px;"></span></div>
    </div>
    <div style="margin-top:16px;font-family:{G};font-weight:900;font-size:20px;color:{R};text-transform:uppercase;letter-spacing:-.4px;line-height:1.1;">
      {W("Nada de texto", 5.0, .07)} <span style="position:relative;display:inline-block;">{W("publicitário.", 5.2, .07)}{risco(5.9, PEN, 4, -3)}</span></div>
  </div></div></div>"""

# 4 — chavões em post-its, riscados um a um
def postit(txt, cor, rot, t_in, t_risco, left, top):
    return f'''<div data-box data-a="pop" data-i="{t_in}" style="position:absolute;left:{left}px;top:{top}px;width:178px;background:{cor};padding:12px 12px 14px;transform:rotate({rot}deg);box-shadow:0 8px 18px rgba(85,26,32,.22);">
      <span style="position:relative;display:inline-block;font-family:{H};font-size:23px;line-height:1.05;color:{INK};">{txt}{risco(t_risco, PEN, 4, -4)}</span></div>'''


S4 = f"""<div class="sc" style="{PAPER}"><div class="fg">
  <div style="position:absolute;left:30px;right:30px;top:96px;font-family:{G};font-weight:900;font-size:24px;color:{R};text-transform:uppercase;letter-spacing:-.6px;line-height:1.05;">{W("Foge dos chavões", .1, .08)} <span style="white-space:nowrap;">{W("de IA", .3, .08)}</span></div>
  {postit("«não é sobre X, é sobre Y»", BU, -4, .9, 2.0, 34, 160)}
  {postit("«isto muda tudo»", "#F6D3D6", 3, 2.4, 3.4, 128, 262)}
  {postit("«é aqui que a maioria falha»", "#FFFFFF", -2, 3.8, 4.8, 40, 352)}
  <div data-a="stamp" data-i="5.6" style="position:absolute;left:170px;top:440px;font-family:{H};font-size:28px;color:{PEN};transform:rotate(-8deg);">proibido! ✗</div>
</div></div>"""

# 5 — palavras caras → simples (cartões que viram)
def flip(cara, simples, t):
    return f'''<div data-box style="position:relative;height:54px;margin-top:12px;perspective:600px;">
      <div class="flip" data-i="{t}" style="position:absolute;inset:0;transform-style:preserve-3d;">
        <div style="position:absolute;inset:0;backface-visibility:hidden;background:{RD};color:{CR};border:2px dashed rgba(247,233,168,.6);border-radius:12px;display:flex;align-items:center;justify-content:center;font-family:{S};font-style:italic;font-size:24px;">{cara}</div>
        <div style="position:absolute;inset:0;backface-visibility:hidden;transform:rotateX(180deg);background:{BU};color:{R};border-radius:12px;display:flex;align-items:center;justify-content:center;font-family:{G};font-weight:900;font-size:22px;">{simples} ✓</div>
      </div></div>'''


S5 = f"""<div class="sc" style="background:{R}">
  <div data-bg style="position:absolute;inset:0;background-image:repeating-linear-gradient(180deg,transparent 0 25px,rgba(247,233,168,.07) 25px 26px);"></div>
  <div class="fg"><div style="position:absolute;left:44px;right:58px;top:110px;">
    <div style="font-family:{G};font-weight:900;font-size:21px;color:{CR};text-transform:uppercase;letter-spacing:-.5px;line-height:1.08;">{W("Palavra cara? Usa a simples.", .1, .08)}</div>
    {flip("alavancar", "usar", 1.6)}{flip("potencializar", "aumentar", 2.6)}{flip("disruptivo", "novo", 3.6)}
    <div data-a="up" data-i="4.6" style="margin-top:16px;font-family:{H};font-size:24px;color:{BU};transform:rotate(-2deg);">nada de jargão nem de adjetivos grandiosos</div>
  </div></div></div>"""

# 6 — ritmo das frases e travessões apagados
BARS = [88, 88, 88, 88]
BARS2 = [92, 40, 70, 25]
S6 = f"""<div class="sc" style="{PAPER}"><div class="fg">
  <div style="position:absolute;left:58px;right:44px;top:100px;">
    <div style="font-family:{G};font-weight:900;font-size:22px;color:{R};text-transform:uppercase;letter-spacing:-.5px;line-height:1.08;">{W("Muda o ritmo das frases", .1, .08)}</div>
    <div data-box data-a="pop" data-i=".6" style="margin-top:14px;background:#fff;border-radius:12px;padding:12px;box-shadow:0 6px 18px rgba(85,26,32,.12);">
      {''.join(f'<div class="bar" data-a0="{a}" data-a1="{b}" style="height:12px;border-radius:6px;background:{R};margin:7px 0;width:{a}%;"></div>' for a, b in zip(BARS, BARS2))}
      <div id="rlabel" style="font-family:{H};font-size:20px;color:{PEN};">igual, igual, igual…</div></div>
    <div data-box style="position:relative;margin-top:22px;height:96px;">
      <div id="dash" style="position:absolute;left:0;right:0;top:0;text-align:center;font-family:{G};font-weight:900;font-size:120px;line-height:.75;color:{PEN};">—</div>
      <div id="eraser" style="position:absolute;top:30px;left:-60px;width:56px;height:30px;border-radius:6px;background:linear-gradient(90deg,#F6B7C1 60%,#3B6FB6 60%);box-shadow:0 4px 10px rgba(0,0,0,.25);transform:rotate(-12deg);opacity:0;"></div></div>
    <div data-a="stamp" data-i="4.4" style="text-align:center;font-family:{H};font-size:30px;color:{PEN};transform:rotate(-4deg);">sem travessões!</div>
  </div></div></div>"""

# 7 — não inventar histórias: polaroid da Cátia
S7 = f"""<div class="sc" style="background:{RD}">
  <div data-bg style="position:absolute;inset:0;{PAPER}opacity:.08;"></div>
  <div class="fg">
    <div data-box data-a="pop" data-i=".1" style="position:absolute;left:62px;top:100px;width:196px;background:#fff;padding:9px 9px 34px;transform:rotate(-4deg);box-shadow:0 14px 30px rgba(0,0,0,.45);">
      <img src="12-espelho.jpg" style="width:100%;height:200px;object-fit:cover;object-position:50% 30%;display:block;">
      <div style="position:absolute;left:0;right:0;bottom:7px;text-align:center;font-family:{H};font-size:19px;color:{INK};">a minha história verdadeira</div></div>
    <div data-box data-a="pop" data-i="1.6" style="position:absolute;left:44px;right:60px;top:372px;background:#fff;border-radius:16px 16px 16px 4px;padding:10px 12px;font-family:{G};font-weight:600;font-size:14px;color:#222;">
      <span style="position:relative;display:inline-block;">«Aos 5 anos, sonhei que…»{risco(2.6, PEN, 4)}</span></div>
    <div data-a="stamp" data-i="3.2" style="position:absolute;left:84px;top:300px;border:4px solid {PEN};color:{PEN};background:rgba(255,255,255,.85);font-family:{G};font-weight:900;font-size:22px;padding:5px 12px;border-radius:9px;transform:rotate(-10deg);white-space:nowrap;">NUNCA INVENTES</div>
  </div></div>"""

# 8 — CTA: comentário NATURAL, mensagem e cartão seguir com a foto de perfil
S8 = f"""<div class="sc" style="background:{RD}">{foto("02-bastidor.jpg", "50% 35%", .45)}
  <div class="fg">
    <div style="position:absolute;left:28px;right:48px;top:150px;">
      <div data-a="up" data-i=".1" style="font-family:{G};font-weight:900;font-size:22px;line-height:1.05;color:#fff;text-transform:uppercase;letter-spacing:-.5px;text-shadow:0 2px 14px rgba(0,0,0,.5);">Queres a lista de palavras que proibi o meu ChatGPT de usar?</div>
      <div data-box data-a="pop" data-i="1.2" style="margin-top:16px;display:flex;align-items:center;gap:8px;background:#fff;border-radius:22px;padding:6px 6px 6px 12px;">
        <span style="flex:1;font-family:{G};font-size:14px;color:#222;font-weight:700;"><span id="typ8"></span><span id="caret8" style="display:inline-block;width:2px;height:15px;background:#222;vertical-align:-2px;"></span></span>
        <span id="send" style="font-family:{G};font-weight:800;font-size:12px;color:#fff;background:#0095F6;border-radius:16px;padding:6px 12px;">Publicar</span></div>
      <div id="dm" data-box style="margin-top:10px;display:flex;align-items:center;gap:8px;background:rgba(255,255,255,.95);border-radius:14px;padding:8px 10px;opacity:0;">
        <img src="avatar.jpg" style="width:28px;height:28px;border-radius:50%;object-fit:cover;">
        <div style="font-family:{G};font-size:11px;color:#222;line-height:1.3;"><b>catiacreator</b> enviou-te uma mensagem<br>«Aqui está a tua lista 💌»</div></div>
      <div data-box data-a="pop" data-i="4.4" style="margin-top:14px;display:flex;align-items:center;gap:10px;background:#fff;border-radius:14px;padding:8px 10px 8px 8px;">
        <img src="avatar.jpg" style="width:36px;height:36px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px {BU};">
        <div style="flex:1;font-family:{G};"><div style="font-weight:800;font-size:13px;color:#111;">catiacreator</div><div style="font-size:10px;color:#666;">criação de conteúdo na prática</div></div>
        <div id="follow" style="font-family:{G};font-weight:800;font-size:12px;padding:7px 12px;border-radius:9px;background:#0095F6;color:#fff;">Seguir</div></div>
    </div></div></div>"""

FX = """
const typed=(el,txt,t0,cps,lt)=>{const n=Math.max(0,Math.min(txt.length,Math.floor((lt-t0)*cps)));el.textContent=txt.slice(0,n);return n>=txt.length;};
const sw=(el,on)=>{el.style.background=on?'#34C759':'#C9C9CE';el.firstElementChild.style.left=on?'23px':'3px';};
const FX=[
 (lt,s)=>{ typed(s.querySelector('#typ0'),'Não é sobre isto, é sobre aquilo.',1.4,26,lt); },
 (lt,s)=>{ const flipT=2.4; sw(s.querySelector('#sw1'),lt<flipT); sw(s.querySelector('#sw2'),lt>=flipT+.3); },
 (lt,s)=>{
   const tap=s.querySelector('#tap'), p1=s.querySelector('#pane1'), p2=s.querySelector('#pane2'), cr=s.querySelector('#crumb');
   const hl=(id,on)=>{const e=s.querySelector(id);e.style.background=on?'rgba(194,22,47,.10)':'transparent';e.style.boxShadow=on?'inset 0 0 0 2px #C2162F':'none';};
   const at=(id)=>{const e=s.querySelector(id), b=e.getBoundingClientRect(), pb=tap.parentElement.getBoundingClientRect(), sc_=pb.width/tap.parentElement.offsetWidth; return [(b.left-pb.left)/sc_+e.offsetWidth-34,(b.top-pb.top)/sc_+e.offsetHeight/2-15];};
   if(lt<2.4){p1.style.opacity=1;p2.style.opacity=0;cr.textContent='Definições';const [x,y]=at('#l2');tap.style.left=x+'px';tap.style.top=y+'px';tap.style.opacity=lt>1.2?1:0;tap.style.transform=`scale(${lt>1.6&&lt<1.9?.7:1})`;hl('#l2',lt>1.6);}
   else{p1.style.opacity=0;p2.style.opacity=1;cr.textContent='‹ Personalização';hl('#l2',false);const [x,y]=at('#m2');tap.style.left=x+'px';tap.style.top=y+'px';tap.style.opacity=lt>3.0?1:0;tap.style.transform=`scale(${lt>3.5&&lt<3.8?.7:1})`;hl('#m2',lt>3.5);}
 },
 (lt,s)=>{ const done=typed(s.querySelector('#typ3'),%INSTR%,.9,30,lt); s.querySelector('#caret3').style.opacity=(Math.floor(lt*2.5)%2||!done)?1:0; },
 (lt,s)=>{},
 (lt,s)=>{ s.querySelectorAll('.flip').forEach(f=>{const q=ease((lt-parseFloat(f.dataset.i))/.5);f.style.transform=`rotateX(${q*180}deg)`;}); },
 (lt,s)=>{
   const q=ease((lt-1.6)/.6); s.querySelectorAll('.bar').forEach(b=>{const a=+b.dataset.a0,c=+b.dataset.a1;b.style.width=(a+(c-a)*q)+'%';});
   s.querySelector('#rlabel').textContent=lt<1.8?'igual, igual, igual…':'curta. longa. média. curta!';
   const er=s.querySelector('#eraser'), e=ease((lt-2.8)/1.1); er.style.opacity=lt>2.7&&lt<4.2?1:0; er.style.left=(-10+e*230)+'px';
   s.querySelector('#dash').style.clipPath=`inset(0 0 0 ${Math.min(100,e*100)}%)`;
 },
 (lt,s)=>{},
 (lt,s)=>{
   const done=typed(s.querySelector('#typ8'),'NATURAL',1.6,8,lt); s.querySelector('#caret8').style.opacity=lt>2.7?0:1;
   const sent=lt>2.8, snd=s.querySelector('#send'); snd.textContent=sent?'✓':'Publicar'; snd.style.background=sent?'#34C759':'#0095F6';
   const dm=s.querySelector('#dm'); dm.style.opacity=ease((lt-3.2)/.3);
   const f=s.querySelector('#follow'), on=lt>5.6; f.textContent=on?'A seguir ✓':'Seguir'; f.style.background=on?'#EFEFEF':'#0095F6'; f.style.color=on?'#111':'#fff';
 },
];
""".replace("%INSTR%", json.dumps(INSTR, ensure_ascii=False))

scenes = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
html = f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>Reel texto com cara de IA</title>
<link href="fonts/fonts.css" rel="stylesheet"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:360px;height:640px;overflow:hidden;background:{R};font-family:{G}}}
.sc{{position:absolute;inset:0;overflow:hidden;visibility:hidden}}
.fg{{position:absolute;inset:0}}
</style></head><body>
{''.join(scenes)}
<script>{{
const DUR={json.dumps(DUR)};
const sc=[...document.querySelectorAll('.sc')];
const st=[];let acc=0;for(const d of DUR){{st.push(acc);acc+=d;}}
window.TOTAL=acc;window.DURS=DUR;
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
{FX}
window.setT=t=>{{
  let k=st.findLastIndex(s=>t>=s);if(k<0)k=0;
  sc.forEach((s,i)=>s.style.visibility=i===k?'visible':'hidden');
  const lt=t-st[k], s=sc[k];
  // transição: a cena nova entra a deslizar da direita, como uma página (o conteúdo fica sempre dentro)
  const pq=ease(lt/.35); s.style.clipPath=k?`inset(0 0 0 ${{(1-pq)*100}}%)`:'none';
  if(k>0){{const prev=sc[k-1];prev.style.visibility=pq<1?'visible':'hidden';}}
  for(const e of s.querySelectorAll('[data-a]')){{
    const i0=parseFloat(e.dataset.i||0), p=(lt-i0)/.45, a=e.dataset.a, base=e.dataset.base??(e.dataset.base=e.style.transform||'');
    if(a==='up'){{e.style.opacity=ease(p);e.style.transform=base+` scale(${{.92+.08*ease(p)}})`;e.style.filter=`blur(${{(1-ease(p))*4}}px)`;}}
    else if(a==='pop'){{e.style.opacity=Math.min(1,Math.max(0,p*2));e.style.transform=base+` scale(${{.55+.45*ease(p*1.4)}})`;}}
    else if(a==='w'){{const q=(lt-i0)/.22;e.style.opacity=ease(q);e.style.transform=`scale(${{.8+.2*ease(q)}})`;e.style.filter=`blur(${{(1-ease(q))*3}}px)`;}}
    else if(a==='rise'){{const q=(lt-i0)/.5;e.style.opacity=ease(q);e.style.transform=base+` scale(${{.75+.25*ease(q)}})`;}}
    else if(a==='stamp'){{const q=(lt-i0)/.16;e.style.opacity=q>0?1:0;e.style.transform=base+` scale(${{q>0?.4+.6*ease(q):.4}})`;}}
    else if(a==='kb'){{e.style.transform=`scale(${{1.06+lt*.015}}) translateY(${{-lt*1.2}}px)`;}}
  }}
  s.querySelectorAll('.strike').forEach(e=>{{const q=ease((lt-parseFloat(e.dataset.i))/.35);e.style.transform=e.style.transform.replace(/scaleX\\([^)]*\\)/,'')+` scaleX(${{q}})`;}});
  s.querySelectorAll('.mark').forEach(e=>{{const q=ease((lt-parseFloat(e.dataset.i))/.4);e.style.transform=`scaleX(${{q}})`;}});
  FX[k](lt,s);
}};
// Encaixa o conteúdo (.fg) de cada cena na zona segura do Reels, com 6 px de folga.
const SAFE={{l:20+6,t:220/3+6,r:360-40-6,b:640-140-6}};
function caixa(root){{
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;
  const add=r=>{{if(!r.width&&!r.height)return;x0=Math.min(x0,r.left);y0=Math.min(y0,r.top);x1=Math.max(x1,r.right);y1=Math.max(y1,r.bottom);}};
  const vis=e=>{{for(let o=e;o&&o!==root.parentElement;o=o.parentElement){{if(+getComputedStyle(o).opacity<.05)return false;}}return true;}};
  root.querySelectorAll('[data-box]').forEach(b=>{{if(!b.closest('[data-bg]')&&vis(b))add(b.getBoundingClientRect());}});
  const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;
  while(n=w.nextNode()){{const e=n.parentElement;if(!n.textContent.trim()||e.closest('[data-bg]')||e.closest('[data-box]')||!vis(e))continue;
    const rg=document.createRange();rg.selectNodeContents(n);[...rg.getClientRects()].forEach(add);}}
  return {{x0,y0,x1,y1}};
}}
sc.forEach((s,k)=>{{
  setT(st[k]+DUR[k]-.05);
  s.querySelectorAll('.fg').forEach(f=>{{
    f.style.transform='none';
    const b=caixa(f);if(b.x0>b.x1)return;
    const w=b.x1-b.x0,h=b.y1-b.y0,W=SAFE.r-SAFE.l,Hh=SAFE.b-SAFE.t,sc_=Math.min(1,W/w,Hh/h);
    const tx=SAFE.l+(W-w*sc_)/2-b.x0*sc_, ty=SAFE.t+(Hh-h*sc_)/2-b.y0*sc_;
    f.style.transformOrigin='0 0';f.style.transform=`translate(${{tx}}px,${{ty}}px) scale(${{sc_}})`;
  }});
}});
setT(0);
}}</script></body></html>"""
(HERE / "video.html").write_text(html, encoding="utf-8")
print("cenas", len(DUR), "duração", round(sum(DUR), 1), "s")

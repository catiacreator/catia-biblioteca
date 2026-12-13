"""Reel 9:16 '5 ganchos que funcionam 93% das vezes' (modelado do Reel da Lu DbuAYoog0oz). Versão 3.

Edição com cada cena diferente:
- abertura: grande plano do olho do David, contador 0→93%, as palavras caem com impacto;
- gancho 1: cronómetro em contagem decrescente + barra de motivação que enche e desaba;
- gancho 2: telemóvel com feed a deslizar que para num vídeo e notificação «é sinal»;
- gancho 3: ecrã dividido Lisboa / campo, com faixas a entrar;
- gancho 4: «viciada» em loop no fundo, barras das stories a correr e relógio a passar da meia-noite;
- gancho 5: caderno de regras desfocadas e carimbo «NÃO CONHECIAS»;
- ciência: a palavra cai com peso, depois rebobinar (timecode para trás, linhas de VHS);
- CTA: o David recebe uns óculos escuros e o botão Seguir é carregado.
Cores da Cátia: vermelho #551A20 (pontilhado), branco quadriculado, manteiga, creme.
Sem som: a narração é gravada por cima (narracao.md). Exporta com exportar-video.js.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
R, RD, BU, CR, WH, INK = "#551A20", "#3A0F14", "#F7E9A8", "#EDE5C0", "#FFFFFF", "#2A1416"
G, S, H = "'Inter',system-ui,sans-serif", "'Playfair Display',Georgia,serif", "'Caveat',cursive"
DOTS = f"background-color:{R};background-image:radial-gradient(rgba(247,233,168,.16) 1.3px,transparent 1.4px);background-size:12px 12px;"
GRID = "background-color:#FFFFFF;background-image:linear-gradient(rgba(85,26,32,.09) 1px,transparent 1px),linear-gradient(90deg,rgba(85,26,32,.09) 1px,transparent 1px);background-size:20px 20px;"

DUR = [4.2, 6.4, 6.4, 6.4, 6.4, 6.4, 6.0, 4.6]


def W(text, t0, step=.07, pill=(BU, R)):
    """Palavra a palavra; {X} e {Y} viram caixinhas que saltam."""
    out, t = [], t0
    for w in text.split():
        core = w.strip(".,")
        if core in ("{X}", "{Y}"):
            tail = w[len(w.rstrip(".,")):]
            out.append(f'<span style="white-space:nowrap;"><span data-a="pop" data-i="{t:.2f}" style="display:inline-block;background:{pill[0]};color:{pill[1]};padding:0 7px;border-radius:7px;">{core[1]}</span>{tail}</span>')
        else:
            out.append(f'<span data-a="w" data-i="{t:.2f}" style="display:inline-block;">{w}</span>')
        t += step
    return " ".join(out)


def molde(text, t0, color, size=19, pill=(BU, R)):
    return f'<div style="font-family:{G};font-weight:900;font-size:{size}px;line-height:1.16;letter-spacing:-.4px;color:{color};text-transform:uppercase;">{W(text, t0, .07, pill)}</div>'


def exemplo(text, t0, color, size=17, pill=(BU, R)):
    return f'<div style="font-family:{G};font-weight:600;font-size:{size}px;line-height:1.4;color:{color};">{W("«" + text + "»", t0, .045, pill)}</div>'


def tag(n, bg, fg, t0=0):
    return f'<div data-a="pop" data-i="{t0}" style="display:inline-block;background:{bg};color:{fg};font-family:{G};font-weight:900;font-size:12px;padding:4px 9px;border-radius:8px;letter-spacing:.5px;">GANCHO {n:02d}</div>'


S0 = f"""<div class="sc" style="background:{RD}">
  <img id="olho" data-bg src="olho.jpg" style="position:absolute;left:50%;top:50%;width:900px;margin:-270px 0 0 -450px;filter:grayscale(.3) contrast(1.15);">
  <div id="pct" style="position:absolute;left:0;right:0;top:230px;text-align:center;font-family:{G};font-weight:900;font-size:104px;letter-spacing:-6px;color:{BU};text-shadow:0 6px 30px rgba(0,0,0,.7);">0%</div>
  <div id="t0" style="position:absolute;inset:0;{DOTS}opacity:0;">
    <img data-bg src="cabeca.jpg" style="position:absolute;right:-60px;bottom:-20px;width:300px;opacity:.35;filter:grayscale(1) contrast(1.2);mix-blend-mode:luminosity;">
    <div class="fg"><div style="position:absolute;left:24px;right:24px;top:110px;font-family:{G};font-weight:900;text-transform:uppercase;color:{CR};letter-spacing:-3px;line-height:.86;">
      <div data-a="slam" data-i="1.55" style="font-size:118px;">5</div>
      <div data-a="slam" data-i="1.75" style="font-size:64px;">ganchos</div>
      <div data-a="slam" data-i="1.95" style="font-size:40px;letter-spacing:-1.5px;">que funcionam</div>
      <div data-a="slam" data-i="2.15" style="font-size:96px;color:{BU};">93%</div>
      <div data-a="slam" data-i="2.35" style="font-size:40px;letter-spacing:-1.5px;">das vezes</div>
    </div>
    <div data-a="stamp" data-i="2.9" style="position:absolute;left:120px;top:470px;transform:rotate(-8deg);border:3px solid {BU};color:{BU};font-family:{G};font-weight:900;font-size:17px;padding:6px 12px;border-radius:8px;letter-spacing:1px;white-space:nowrap;">SEGUNDO A CIÊNCIA</div>
    <div data-a="up" data-i="3.2" style="position:absolute;left:30px;top:540px;font-family:{H};font-size:24px;color:{CR};transform:rotate(-5deg);">📌 guarda este post</div>
  </div></div></div>"""

S1 = f"""<div class="sc" style="{GRID}"><div class="fg">
  <div style="position:absolute;left:0;right:0;top:40px;text-align:center;">{tag(1, R, BU)}
    <div id="timer" data-a="pop" data-i=".1" style="margin-top:6px;font-family:{G};font-weight:900;font-size:84px;letter-spacing:-4px;color:{R};font-variant-numeric:tabular-nums;">0:59</div></div>
  <div style="position:absolute;left:22px;right:22px;top:178px;text-align:center;">{molde("Em menos de 1 minuto, explico-te porque é que {X} desaba sempre que estás quase a conseguir {Y}.", .5, R, 18, (R, BU))}</div>
  <div style="position:absolute;left:34px;right:34px;top:330px;">
    <div style="display:flex;justify-content:space-between;font-family:{G};font-weight:800;font-size:11px;color:{R};letter-spacing:.6px;"><span>MOTIVAÇÃO</span><span id="mpct">0%</span></div>
    <div style="margin-top:5px;height:22px;border-radius:12px;background:#F1E6E6;box-shadow:inset 0 0 0 2px {R};overflow:hidden;"><div id="mbar" style="height:100%;width:0;background:{R};border-radius:12px;"></div></div>
    <div style="position:relative;height:18px;"><span style="position:absolute;right:0;top:3px;font-family:{G};font-weight:700;font-size:11px;color:{R};">🏁 1.º cliente</span></div>
    <div id="desaba" style="text-align:center;font-family:{G};font-weight:900;font-size:30px;color:{R};opacity:0;letter-spacing:-1px;">DESABA!</div>
  </div>
  <div style="position:absolute;left:24px;right:24px;top:452px;text-align:center;">{exemplo("…a tua motivação desaba sempre que estás quase a fechar o teu primeiro cliente.", 2.9, INK, 17, (R, BU))}</div>
</div></div>"""

FEED = "".join(f'<div style="height:96px;margin:6px;border-radius:10px;background:{c};"></div>' for c in ["#3b3b3d", "#4a3a3c", "#2f3a44", "#463f33", "#3d2f44", "#33443a", "#4a3a3c", "#2f3a44"])
S2 = f"""<div class="sc" style="{DOTS}"><div class="fg">
  <div style="position:absolute;left:0;right:0;top:34px;text-align:center;padding:0 22px;">{tag(2, BU, R)}
    <div style="margin-top:10px;">{molde("Se {X} te apareceu hoje, é sinal de que chegou o momento de {Y}.", .3, CR, 20)}</div></div>
  <div data-box data-a="rise" data-i=".2" style="position:absolute;left:50%;top:186px;margin-left:-82px;width:164px;height:330px;border-radius:24px;background:#111;padding:5px;box-shadow:0 0 0 2px {BU},0 12px 30px rgba(0,0,0,.45);">
    <div style="position:relative;width:100%;height:100%;border-radius:19px;overflow:hidden;background:#000;">
      <div id="feed" style="position:absolute;left:0;right:0;top:0;">{FEED}
        <div style="position:relative;height:300px;margin:6px;border-radius:10px;overflow:hidden;"><img src="cabeca.jpg" style="width:100%;height:100%;object-fit:cover;">
          <div style="position:absolute;left:6px;right:6px;bottom:8px;font-family:{G};font-weight:800;font-size:10px;color:#fff;text-shadow:0 1px 4px #000;">Este vídeo apareceu-te hoje…</div></div>{FEED}</div>
      <div id="notif" style="position:absolute;left:6px;right:6px;top:-60px;background:rgba(255,255,255,.95);border-radius:12px;padding:7px 8px;font-family:{G};font-size:9px;color:#111;line-height:1.3;box-shadow:0 4px 14px rgba(0,0,0,.4);"><b>Instagram</b><br>É sinal: chegou o momento 👀</div>
    </div></div>
  <div style="position:absolute;left:24px;right:24px;top:530px;text-align:center;">{exemplo("…chegou o momento de lançares o teu negócio.", 3.6, WH, 17)}</div>
</div></div>"""

S3 = f"""<div class="sc" style="background:{R}">
  <div id="cityA" style="position:absolute;left:0;right:0;top:0;height:300px;{DOTS}">
    <div style="position:absolute;left:0;right:0;top:170px;text-align:center;font-size:44px;">🏙️</div>
    <div style="position:absolute;left:0;right:0;top:218px;text-align:center;font-family:{G};font-weight:900;font-size:52px;letter-spacing:-3px;color:{CR};margin-left:-20px;">LISBOA</div></div>
  <div id="cityB" style="position:absolute;left:0;right:0;top:300px;height:340px;{GRID}">
    <div style="position:absolute;left:0;right:0;top:30px;text-align:center;font-family:{G};font-weight:900;font-size:52px;letter-spacing:-3px;color:{R};margin-left:-20px;">CAMPO</div>
    <div style="position:absolute;left:0;right:0;top:84px;text-align:center;font-size:40px;margin-left:-20px;">🌾</div></div>
  <div id="vs" style="position:absolute;left:50%;top:274px;margin-left:-36px;width:52px;height:52px;border-radius:50%;background:{BU};color:{R};font-family:{S};font-style:italic;font-size:26px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.35);z-index:3;">vs</div>
  <div id="band" style="position:absolute;left:-10px;right:-10px;top:0;padding:80px 56px 12px 36px;background:{BU};z-index:2;clip-path:inset(0 0 100% 0);text-align:center;">{tag(3, R, BU)}<div style="margin-top:6px;">{molde("O que me parece estranho em {X} desde que passei a fazer {Y}.", .5, R, 17, (R, BU))}</div></div>
  <div id="band2" style="position:absolute;left:-10px;right:-10px;bottom:0;padding:12px 56px 146px 36px;background:{R};z-index:2;clip-path:inset(100% 0 0 0);text-align:center;">{exemplo("O que me parece estranho em Lisboa desde que passei a viver no campo.", 3.4, WH, 15)}</div>
</div>"""

LOOP = " · ".join(["VICIADA", "OBCECADA"] * 6)
MQ = "".join(f'<div class="mq" data-bg data-dir="{1 if i % 2 else -1}" style="position:absolute;left:-400px;top:{i * 58 - 10}px;white-space:nowrap;font-family:{G};font-weight:900;font-size:50px;letter-spacing:-2px;color:rgba(247,233,168,{.14 if i % 3 == 0 else .08});">{LOOP} · {LOOP}</div>' for i in range(12))
SB = "".join(f'<div style="flex:1;height:4px;border-radius:3px;background:rgba(247,233,168,.25);overflow:hidden;"><div class="sb" style="height:100%;width:0;background:{BU};"></div></div>' for _ in range(10))
S4 = f"""<div class="sc" style="background:{RD}">{MQ}<div class="fg">
  <div style="position:absolute;left:0;right:0;top:40px;text-align:center;">{tag(4, BU, R)}</div>
  <div id="clock" data-a="pop" data-i=".1" style="position:absolute;left:0;right:0;top:66px;text-align:center;font-family:{G};font-weight:900;font-size:64px;letter-spacing:-3px;color:{CR};font-variant-numeric:tabular-nums;">23:58</div>
  <div style="position:absolute;left:0;right:0;top:140px;text-align:center;font-size:26px;" data-a="up" data-i=".3">🌙</div>
  <div style="position:absolute;left:30px;right:30px;top:182px;display:flex;gap:4px;">{SB}</div>
  <div style="position:absolute;left:22px;right:22px;top:212px;text-align:center;">{molde("Vou explicar-te porque é que ficas obcecada, viciada mesmo, em {X}.", .5, CR, 21)}</div>
  <div data-box data-a="rise" data-i="2.6" style="position:absolute;left:26px;right:26px;top:400px;background:{BU};border-radius:18px;padding:16px;text-align:center;box-shadow:0 10px 30px rgba(0,0,0,.4);">
    <div style="font-family:{H};font-size:20px;color:{R};transform:rotate(-3deg);margin-bottom:4px;">por exemplo:</div>
    {exemplo("…viciada em ver stories antes de dormir.", 3.0, R, 18, (R, BU))}</div>
</div></div>"""

LINES = "".join(f'<div style="display:flex;gap:8px;align-items:center;margin-top:10px;"><span style="font-family:{G};font-weight:900;font-size:13px;color:{R};">{i}.</span><span style="flex:1;height:10px;border-radius:5px;background:rgba(85,26,32,.22);filter:blur(1.5px);"></span></div>' for i in range(1, 6))
S5 = f"""<div class="sc" style="{GRID}"><div class="fg">
  <div style="position:absolute;left:0;right:0;top:40px;text-align:center;padding:0 24px;">{tag(5, R, BU)}
    <div style="margin-top:10px;">{molde("Regras de {X} que aposto que não conhecias.", .3, R, 22, (R, BU))}</div></div>
  <div data-box data-a="rise" data-i=".6" style="position:absolute;left:34px;right:34px;top:184px;background:#FFFCF2;border-radius:6px;box-shadow:0 10px 30px rgba(85,26,32,.25);padding:16px 16px 18px 26px;border-left:3px solid {R};">
    <div style="font-family:{H};font-size:24px;color:{R};">Regras do Instagram</div>{LINES}
  </div>
  <div data-a="stamp" data-i="2.2" style="position:absolute;left:56px;top:250px;transform:rotate(-12deg);border:4px solid {R};color:{R};background:rgba(255,255,255,.75);font-family:{G};font-weight:900;font-size:30px;padding:6px 14px;border-radius:10px;letter-spacing:-.5px;">NÃO CONHECIAS</div>
  <div style="position:absolute;left:24px;right:100px;top:440px;">
    <div data-a="up" data-i="3.4" style="background:{R};color:{BU};font-family:{G};font-weight:800;font-size:16px;line-height:1.3;padding:12px 14px;border-radius:16px 16px 4px 16px;">Sim, estou a dizer que não conhecias.</div></div>
  <div data-box data-a="pop" data-i="3.2" style="position:absolute;right:18px;top:456px;width:74px;height:74px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 3px {R};"><img src="cabeca.jpg" style="width:100%;height:100%;object-fit:cover;object-position:60% 40%;"></div>
</div></div>"""

S6 = f"""<div class="sc" style="{DOTS}">
  <div id="sci" style="position:absolute;inset:0;"><div class="fg">
    <div style="position:absolute;left:0;right:0;top:120px;text-align:center;padding:0 26px;">
      <div data-a="up" data-i=".1" style="font-family:{G};font-weight:900;font-size:21px;line-height:1.05;color:{CR};text-transform:uppercase;letter-spacing:-.5px;">E por último: palavras com peso</div>
      <div id="peso" style="margin-top:16px;font-family:{S};font-style:italic;font-size:78px;line-height:1.1;color:{WH};">ciência</div>
      <div id="chao" style="margin:0 auto;width:220px;height:3px;background:{BU};border-radius:2px;"></div>
      <div data-a="up" data-i="1.3" style="margin-top:18px;font-family:{G};font-weight:700;font-size:17px;color:{CR};">Prendem tanto que chegaste até aqui.</div>
    </div></div></div>
  <div id="rew" style="position:absolute;inset:0;opacity:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 2px,transparent 2px 5px);">
    <div style="position:absolute;left:28px;top:84px;font-family:{G};font-weight:900;font-size:20px;color:#fff;letter-spacing:1px;">◀◀ REW</div>
    <div id="tc" style="position:absolute;right:48px;top:86px;font-family:monospace;font-size:18px;color:#fff;">00:36</div>
    <div style="position:absolute;left:0;right:0;top:396px;text-align:center;font-family:{G};font-weight:900;font-size:32px;color:{BU};text-transform:uppercase;letter-spacing:-1px;line-height:1;margin-left:-20px;">Volta ao início</div>
    <div style="position:absolute;left:0;right:0;top:438px;text-align:center;font-family:{H};font-size:24px;color:{CR};transform:rotate(-3deg);margin-left:-20px;">e vê exatamente como o fiz</div></div>
</div>"""

S7 = f"""<div class="sc" style="background:{RD}">
  <div data-bg data-a="zoom" style="position:absolute;left:-10px;top:-10px;width:380px;">
    <img src="estatua.jpg" style="width:100%;display:block;">
    <div id="shades" style="position:absolute;left:168px;top:98px;width:92px;height:26px;">
      <div style="position:absolute;left:0;top:0;width:40px;height:20px;background:#0b0b0b;border-radius:4px 4px 14px 14px;"></div>
      <div style="position:absolute;left:50px;top:0;width:40px;height:20px;background:#0b0b0b;border-radius:4px 4px 14px 14px;"></div>
      <div style="position:absolute;left:36px;top:4px;width:18px;height:4px;background:#0b0b0b;"></div></div></div>
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(58,15,20,0) 0%,rgba(58,15,20,.15) 30%,rgba(58,15,20,.92) 50%,{RD} 60%);"></div>
  <div class="fg"><div style="position:absolute;left:0;right:0;top:396px;text-align:center;padding:0 22px;">
    <div data-a="up" data-i=".6" style="font-family:{G};font-weight:900;font-size:22px;line-height:1.05;letter-spacing:-.6px;color:{CR};text-transform:uppercase;">Aprende a criar conteúdo da forma certa</div>
    <div data-box data-a="pop" data-i="1.1" style="margin:16px auto 0;display:inline-flex;align-items:center;gap:10px;background:#fff;border-radius:14px;padding:8px 10px 8px 8px;position:relative;">
      <img src="avatar.jpg" style="width:34px;height:34px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px {BU};">
      <div style="text-align:left;font-family:{G};"><div style="font-weight:800;font-size:13px;color:#111;">catiacreator</div><div style="font-size:10px;color:#666;">criação de conteúdo</div></div>
      <div id="follow" style="margin-left:8px;font-family:{G};font-weight:800;font-size:12px;padding:7px 12px;border-radius:9px;background:#0095F6;color:#fff;">Seguir</div>
      <div id="cursor" style="position:absolute;right:-4px;top:22px;font-size:26px;opacity:0;">👆</div></div></div>
  </div></div>"""

FX = """
const FX=[
 (lt,s)=>{ // abertura: olho + contador, flash, palavras a cair
   const o=s.querySelector('#olho'), p=s.querySelector('#pct'), t0=s.querySelector('#t0');
   o.style.transform=`scale(${1+lt*.12})`;
   p.textContent=Math.round(93*ease(Math.min(lt/1.25,1)))+'%';
   t0.style.opacity=lt>=1.4?1:0; p.style.opacity=lt<1.4?1:0; o.style.opacity=lt<1.4?1:0;
   s.style.filter=lt>1.35&&lt<1.5?'brightness(2.2)':'none';
   const hit=[1.55,1.75,1.95,2.15,2.35,2.9].some(h=>lt>h&&lt<h+.12); t0.style.transform=hit?`translate(${Math.sin(lt*130)*3}px,${Math.cos(lt*110)*3}px)`:'none';
 },
 (lt,s)=>{ // cronómetro + barra de motivação que desaba
   const sec=Math.max(0,59-Math.floor(lt*9)); s.querySelector('#timer').textContent='0:'+String(sec).padStart(2,'0');
   const fill=lt<2.2?ease(lt/2.2)*.94:(lt<2.6?.94:Math.max(.06,.94-ease((lt-2.6)/.35)*.88));
   s.querySelector('#mbar').style.width=(fill*100)+'%'; s.querySelector('#mpct').textContent=Math.round(fill*100)+'%';
   const d=s.querySelector('#desaba'), q=(lt-2.65)/.3; d.style.opacity=q>0?1:0; d.style.transform=`scale(${q>0?.6+.4*back(q):.6}) rotate(${q>0?-4:0}deg)`;
   const sh=lt>2.6&&lt<3.0?Math.sin(lt*90)*4:0; s.style.transform+=` translateX(${sh}px)`;
 },
 (lt,s)=>{ // feed a deslizar e notificação
   s.querySelector('#feed').style.transform=`translateY(${-8*108*ease(Math.min(lt/2.2,1))}px)`;
   s.querySelector('#notif').style.transform=`translateY(${ease((lt-2.5)/.4)*72}px)`;
 },
 (lt,s)=>{ // Lisboa vs campo
   s.querySelector('#cityA').style.clipPath=`inset(0 ${(1-ease(lt/.5))*100}% 0 0)`;
   s.querySelector('#cityB').style.clipPath=`inset(0 0 0 ${(1-ease((lt-.15)/.5))*100}%)`;
   s.querySelector('#vs').style.transform=`scale(${back((lt-.5)/.4)}) rotate(${lt*40}deg)`;
   s.querySelector('#band').style.clipPath=`inset(0 0 ${(1-ease((lt-.35)/.45))*100}% 0)`;
   s.querySelector('#band2').style.clipPath=`inset(${(1-ease((lt-3.2)/.45))*100}% 0 0 0)`;
 },
 (lt,s)=>{ // viciada em loop + stories + relógio
   s.querySelectorAll('.mq').forEach(m=>m.style.transform=`translateX(${m.dataset.dir*lt*60}px)`);
   s.querySelectorAll('.sb').forEach((b,i)=>b.style.width=Math.min(100,Math.max(0,(lt*1.7-i*.45)*100))+'%');
   const tot=23*60+58+Math.floor(lt*18), h=Math.floor(tot/60)%24, m=tot%60;
   s.querySelector('#clock').textContent=String(h).padStart(2,'0')+':'+String(m).padStart(2,'0');
 },
 (lt,s)=>{ // carimbo com tremor
   const sh=lt>2.2&&lt<2.45?Math.sin(lt*120)*5:0; s.style.transform+=` translate(${sh}px,${-sh}px)`;
 },
 (lt,s)=>{ // ciência cai com peso, depois rebobina
   const p=s.querySelector('#peso'), q=(lt-.5)/.45, cq=Math.min(Math.max(q,0),1);
   const y=q<1?-36*(1-cq*cq):0, sq=q>=1&&q<1.35?1-.25*Math.sin((q-1)/.35*Math.PI):1;
   p.style.transformOrigin='bottom center'; p.style.transform=`translateY(${y}px) scaleY(${sq}) scaleX(${2-sq})`; p.style.opacity=q>0?1:0;
   s.querySelector('#chao').style.transform=`scaleX(${q>=1?1:0})`;
   const rw=lt>=3.0, sci=s.querySelector('#sci');
   s.querySelector('#rew').style.opacity=rw?1:0;
   sci.style.filter=rw?`blur(2px) hue-rotate(${Math.sin(lt*30)*20}deg)`:'none';
   sci.style.transform=rw?`translateY(${Math.sin(lt*40)*3}px) skewX(${Math.sin(lt*23)*3}deg)`:'none';
   if(rw){const v=Math.max(0,36-Math.floor((lt-3)*14)); s.querySelector('#tc').textContent='00:'+String(v).padStart(2,'0');}
 },
 (lt,s)=>{ // óculos escuros e botão seguir
   s.querySelector('#shades').style.transform=`translateY(${-140*(1-ease((lt-.3)/.7))}px) rotate(-4deg)`;
   const c=s.querySelector('#cursor'), cq=ease((lt-2.0)/.5);
   c.style.opacity=lt>1.9&&lt<3.6?1:0; c.style.transform=`translate(${40*(1-cq)}px,${60*(1-cq)}px) scale(${lt>2.55&&lt<2.75?.85:1})`;
   const f=s.querySelector('#follow'), on=lt>2.65;
   f.textContent=on?'A seguir ✓':'Seguir'; f.style.background=on?'#EFEFEF':'#0095F6'; f.style.color=on?'#111':'#fff';
 },
];
"""

scenes = [S0, S1, S2, S3, S4, S5, S6, S7]
html = f"""<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>Reel 5 ganchos 93%</title>
<link href="fonts/fonts.css" rel="stylesheet"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:360px;height:640px;overflow:hidden;background:{R};font-family:{G}}}
.sc{{position:absolute;inset:0;overflow:hidden;visibility:hidden}}
.fg{{position:absolute;inset:0}}
#hd{{position:absolute;bottom:14px;left:0;right:0;text-align:center;opacity:.85;font-size:11px;font-weight:500;z-index:9;font-family:{G}}}
</style></head><body>
{''.join(scenes)}
<script>{{
const DUR={json.dumps(DUR)};
const sc=[...document.querySelectorAll('.sc')];
const st=[];let acc=0;for(const d of DUR){{st.push(acc);acc+=d;}}
window.TOTAL=acc;window.DURS=DUR;
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
const back=x=>{{x=Math.min(Math.max(x,0),1);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2);}};
{FX}
const WHITE=[1,5];
window.setT=t=>{{
  let k=st.findLastIndex(s=>t>=s);if(k<0)k=0;
  sc.forEach((s,i)=>s.style.visibility=i===k?'visible':'hidden');
  const lt=t-st[k], s=sc[k];
  const pq=ease(lt/.3); s.style.transform=k?`scale(${{.92+.08*pq}})`:'none'; s.style.filter='none';
  
  for(const e of s.querySelectorAll('[data-a]')){{
    const i0=parseFloat(e.dataset.i||0), p=(lt-i0)/.45, a=e.dataset.a, base=e.dataset.base??(e.dataset.base=e.style.transform||'');
    if(a==='up'){{e.style.opacity=ease(p);e.style.transform=base+` scale(${{.9+.1*ease(p)}})`;e.style.filter=`blur(${{(1-ease(p))*4}}px)`;}}
    else if(a==='pop'){{e.style.opacity=Math.min(1,Math.max(0,p*2));e.style.transform=base+` scale(${{.5+.5*ease(p*1.4)}})`;}}
    else if(a==='w'){{const q=(lt-i0)/.22;e.style.opacity=ease(q);e.style.transform=`scale(${{.8+.2*ease(q)}})`;e.style.filter=`blur(${{(1-ease(q))*3}}px)`;}}
    else if(a==='rise'){{const q=(lt-i0)/.5;e.style.opacity=ease(q);e.style.transform=base+` scale(${{.75+.25*ease(q)}})`;}}
    else if(a==='slam'){{const q=(lt-i0)/.14;e.style.opacity=q>0?1:0;e.style.transformOrigin='left center';e.style.transform=`scale(${{q>0?.35+.65*ease(q):.35}})`;e.style.filter=`blur(${{q>0?(1-ease(q))*6:6}}px)`;}}
    else if(a==='stamp'){{const q=(lt-i0)/.16;e.style.opacity=q>0?1:0;e.style.transform=base+` scale(${{q>0?.4+.6*ease(q):.4}})`;}}
    else if(a==='zoom'){{e.style.transformOrigin='center 30%';e.style.transform=`scale(${{1.03+lt*.018}})`;}}
  }}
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
  while(n=w.nextNode()){{const e=n.parentElement;if(!n.textContent.trim()||e.closest('[data-bg]')||e.closest('[data-box]'))continue;if(!vis(e))continue;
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

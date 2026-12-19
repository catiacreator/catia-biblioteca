# Gera index.html: post estilo tweet, ancoragem (rosas da Virginia), 432x540 por slide
ROSES = '<div class="vis roses"><div class="grid">'+'🌹'*84+'</div><div class="tag"><b>1 000</b> rosas vermelhas</div></div>'
CARD = '<div class="vis cardbg"><div class="note"><div class="l">Para:</div><div class="v">Virginia 🌹</div><div class="l">De:</div><div class="v q">?</div></div></div>'
def foto(f,pos="50% 30%",h=230): return f'<div class="vis"><img class="ph" src="fotos/{f}" style="height:{h}px;object-position:{pos}"></div>'
STORY = '<div class="vis iph"><div class="phone"><div class="sbgr"></div><div class="qb"><div class="qt">Quem achas que foi? 🌹</div><div class="qa">Escreve aqui…</div></div></div></div>'
SEARCH = '<div class="vis sbg"><div class="sbar">🔍 quem mandou as rosas à virginia<span class="cur">|</span></div><div class="sug">quem mandou as rosas à virginia <b>no dubai</b></div><div class="sug">quem mandou <b>mil rosas</b> à virginia</div><div class="sug">virginia <b>rosas cartão</b></div></div>'
CONT = '<div class="vis cont"><div class="bars"><i class="on"></i><i class="on"></i><i></i></div><div class="ct">Continua…</div><div class="cs">o fim conto à noite 🌙</div></div>'
NEWS = '<div class="vis news"><img src="fotos/virginia-terra.jpg"><div class="nb"><div class="src">terra.com.br · Gente</div><div class="hl">Virginia Fonseca recebe caixa gigante com mil rosas vermelhas e fica surpresa com presente misterioso</div></div></div>'
FOTO2 = '<div class="vis"><img class="ph" src="fotos/virginia-terra.jpg" style="height:200px;object-position:50% 8%"><div class="cred">Foto: reprodução / Terra</div></div>'
TRIO = '<div class="vis trio"><div class="st"><div class="sb"><i class="on"></i><i></i><i></i></div><b>O resultado</b><span>hoje</span></div><div class="st"><div class="sb"><i class="on"></i><i class="on"></i><i></i></div><b>O «como»</b><span>amanhã</span></div><div class="st q"><div class="sb"><i class="on"></i><i class="on"></i><i class="on"></i></div><b>?</b><span>no próximo reel</span></div></div>'
ROSAS = '<div class="vis"><img class="ph" src="fotos/virginia-terra.jpg" style="height:220px;object-position:50% 100%"><div class="cred">Foto: reprodução / Terra</div></div>'
S = [
 ("🌹 Mandaram mil rosas vermelhas à Virginia.<br><br>Ela leu o cartão, riu-se… e não disse quem foi.<br><br>Agora o Brasil inteiro quer saber. E há aqui uma lição para o teu conteúdo 👇", False, NEWS),
 ("Ontem, no Dubai, a Virginia Fonseca recebeu um ramo gigante: <b>mil rosas vermelhas</b>, cerca de R$ 15 mil.<br><br>Leu o cartão. Riu-se. E disse só isto:<br><br>«Tem alguém brincando com a minha cara e eu vou descobrir quem é.»", False, CARD),
 ("Não mostrou o nome.<br><br>E foi <b>exatamente por isso</b> que virou notícia em vários sites, com toda a gente a tentar adivinhar quem mandou as rosas.", False, SEARCH),
 ("O cérebro não aguenta uma história sem fim.<br><br>Uma pergunta em aberto prende mais do que qualquer resposta. 🧠", False, CONT),
 ("No teu conteúdo é igual:<br><br>Mostras o resultado e guardas o «como» para amanhã.<br><br>Contas o problema e deixas a solução para o story seguinte.<br><br>Fazes a pergunta e só respondes no próximo reel.", False, TRIO),
 ("Experimenta hoje nos stories:<br><br>1️⃣ Mostra a surpresa: uma caixa, uma mensagem, um resultado<br>2️⃣ Diz que contas tudo à noite<br>3️⃣ Põe uma caixinha: «Quem achas que foi?»<br>4️⃣ À noite, conta o fim", False, STORY),
 ("Não contes tudo no primeiro story.<br><br>Quem fica à espera do fim, volta. 🤍", False, ROSAS),
 ("Envia isto à amiga que conta tudo no primeiro story 🌹<br><br>E segue a Cátia Creator 👉 @catiacreator", True, ""),
]
BADGE='<svg viewBox="0 0 22 22" width="15" height="15"><path fill="#1d9bf0" d="M20.4 11c0-1.3-.8-2.5-2-3 .4-1.3.1-2.7-.8-3.6-.9-.9-2.3-1.2-3.6-.8-.5-1.2-1.7-2-3-2s-2.5.8-3 2c-1.3-.4-2.7-.1-3.6.8-.9.9-1.2 2.3-.8 3.6-1.2.5-2 1.7-2 3s.8 2.5 2 3c-.4 1.3-.1 2.7.8 3.6.9.9 2.3 1.2 3.6.8.5 1.2 1.7 2 3 2s2.5-.8 3-2c1.3.4 2.7.1 3.6-.8.9-.9 1.2-2.3.8-3.6 1.2-.5 2-1.7 2-3z"/><path fill="#fff" d="M9.6 14.8 6.2 11.4l1.3-1.3 2.1 2.1 4.9-4.9 1.3 1.3z"/></svg>'
def slide(t, center, vis=""):
    return f'''<div class="s{' c' if center else ''}"><div class="in"><div class="h"><img src="avatar.png"><div><div class="n">Cátia Creator {BADGE}</div><div class="u">@catiacreator</div></div></div><p>{t}</p>{vis}</div></div>'''
html = '''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts/fonts.css"><style>
body{margin:0;background:#fff;display:flex}
.s{width:432px;height:540px;background:#fff;box-sizing:border-box;padding:28px 26px;display:flex;flex-direction:column;justify-content:flex-start;font-family:Inter,-apple-system,sans-serif;color:#0f1419}
.s.c{justify-content:center}
.h{display:flex;gap:10px;align-items:center;margin-bottom:16px}
.h img{width:40px;height:40px;border-radius:50%;object-fit:cover}
.n{font-weight:700;font-size:15px;display:flex;align-items:center;gap:4px}
.u{color:#536471;font-size:13.5px}
p{margin:0;font-size:17px;line-height:1.42}
.vis{margin-top:14px;border-radius:14px;overflow:hidden}
.ph{width:100%;object-fit:cover;display:block;border-radius:14px}
.roses{background:#5E0B15;height:190px;position:relative}
.grid{font-size:22px;line-height:27px;letter-spacing:2px;word-break:break-all;padding:6px 8px;opacity:.95}
.tag{position:absolute;left:12px;bottom:12px;background:#fff;color:#5E0B15;border-radius:999px;padding:6px 14px;font-size:14px}
.cardbg{background:#5E0B15;height:170px;display:flex;align-items:center;justify-content:center}
.note{background:#FBF7EC;width:230px;padding:14px 18px;border-radius:6px;transform:rotate(-4deg);box-shadow:0 8px 18px rgba(0,0,0,.35);display:grid;grid-template-columns:auto 1fr;gap:6px 10px;align-items:baseline;font-family:"Instrument Serif",Georgia,serif}
.note .l{font-size:16px;color:#6B4A4F}.note .v{font-size:24px;color:#2A0A0F}.note .q{font-size:34px;color:#5E0B15}
.iph{display:flex;justify-content:center;border-radius:0}
.phone{position:relative;width:118px;height:236px;border:5px solid #111;border-radius:22px;overflow:hidden;background:#111}
.phone img{width:100%;height:100%;object-fit:cover;display:block}
.qb{position:absolute;left:10px;right:10px;top:72px;background:#fff;border-radius:10px;overflow:hidden;text-align:center;box-shadow:0 4px 10px rgba(0,0,0,.25)}
.qt{background:#5E0B15;color:#fff;font-size:10px;font-weight:700;padding:7px 4px}
.qa{color:#8b98a5;font-size:9px;padding:7px 4px}
.sbg{background:#F4F6F8;border:1px solid #dfe4e8;padding:16px}
.sbar{background:#fff;border:1px solid #dfe4e8;border-radius:999px;padding:10px 16px;font-size:14px;color:#0f1419}
.cur{color:#1d9bf0;margin-left:1px}
.sug{font-size:13.5px;color:#536471;padding:8px 16px 0}.sug b{color:#0f1419}
.cont{background:#0f1419;height:190px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;position:relative}
.bars{position:absolute;top:12px;left:12px;right:12px;display:flex;gap:4px}.bars i{flex:1;height:3px;border-radius:2px;background:rgba(255,255,255,.35)}.bars i.on{background:#fff}
.ct{font-family:"Instrument Serif",Georgia,serif;font-size:44px;color:#F7E9A8}.cs{color:#d9d9d9;font-size:14px}
.news{border:1px solid #dfe4e8}
.news img{width:100%;height:185px;object-fit:cover;object-position:50% 0%;display:block}
.nb{padding:10px 12px}.src{color:#536471;font-size:12.5px}.hl{font-size:14px;font-weight:600;line-height:1.3;margin-top:2px}
.cred{font-size:11px;color:#536471;margin-top:4px;padding-left:4px}
.sbgr{position:absolute;inset:0;background:radial-gradient(circle at 30% 20%,#9b1b2a,#5E0B15 55%,#2a050a)}
.trio{display:flex;gap:10px;border-radius:0}
.st{flex:1;height:170px;border-radius:12px;background:#5E0B15;color:#F7E9A8;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center}
.st.q{background:#0f1419}.st b{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:24px}.st.q b{font-size:44px}
.st span{font-size:12px;color:#f3dfc9}
.sb{position:absolute;top:8px;left:8px;right:8px;display:flex;gap:3px}.sb i{flex:1;height:2px;background:rgba(255,255,255,.35);border-radius:2px}.sb i.on{background:#fff}
</style></head><body>''' + ''.join(slide(*x) for x in S) + '</body></html>'
open('index.html','w').write(html)

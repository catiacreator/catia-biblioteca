# Gera index.html: post estilo tweet, ancoragem (rosas da Virginia), 432x540 por slide
S = [
 ("🌹 Mandaram mil rosas vermelhas à Virginia.<br><br>Ela leu o cartão, riu-se… e não disse quem foi.<br><br>Agora o Brasil inteiro quer saber. E há aqui uma lição para o teu conteúdo 👇", True),
 ("Ontem, no Dubai, a Virginia Fonseca recebeu um ramo gigante: <b>mil rosas vermelhas</b>, cerca de R$ 15 mil.<br><br>Leu o cartão. Riu-se. E disse só isto:<br><br>«Tem alguém brincando com a minha cara e eu vou descobrir quem é.»", False),
 ("Não mostrou o nome.<br><br>E foi <b>exatamente por isso</b> que virou notícia em vários sites, com toda a gente a tentar adivinhar quem mandou as rosas.", False),
 ("O cérebro não aguenta uma história sem fim.<br><br>Uma pergunta em aberto prende mais do que qualquer resposta. 🧠", False),
 ("No teu conteúdo é igual:<br><br>Mostras o resultado e guardas o «como» para amanhã.<br><br>Contas o problema e deixas a solução para o story seguinte.<br><br>Fazes a pergunta e só respondes no próximo reel.", False),
 ("Experimenta hoje nos stories:<br><br>1️⃣ Mostra a surpresa: uma caixa, uma mensagem, um resultado<br>2️⃣ Diz que contas tudo à noite<br>3️⃣ Põe uma caixinha: «Quem achas que foi?»<br>4️⃣ À noite, conta o fim", False),
 ("Não contes tudo no primeiro story.<br><br>Quem fica à espera do fim, volta. 🤍", True),
 ("Envia isto à amiga que conta tudo no primeiro story 🌹<br><br>E segue a Cátia Creator 👉 @catiacreator", True),
]
BADGE='<svg viewBox="0 0 22 22" width="15" height="15"><path fill="#1d9bf0" d="M20.4 11c0-1.3-.8-2.5-2-3 .4-1.3.1-2.7-.8-3.6-.9-.9-2.3-1.2-3.6-.8-.5-1.2-1.7-2-3-2s-2.5.8-3 2c-1.3-.4-2.7-.1-3.6.8-.9.9-1.2 2.3-.8 3.6-1.2.5-2 1.7-2 3s.8 2.5 2 3c-.4 1.3-.1 2.7.8 3.6.9.9 2.3 1.2 3.6.8.5 1.2 1.7 2 3 2s2.5-.8 3-2c1.3.4 2.7.1 3.6-.8.9-.9 1.2-2.3.8-3.6 1.2-.5 2-1.7 2-3z"/><path fill="#fff" d="M9.6 14.8 6.2 11.4l1.3-1.3 2.1 2.1 4.9-4.9 1.3 1.3z"/></svg>'
def slide(t, center):
    return f'''<div class="s{' c' if center else ''}"><div class="in"><div class="h"><img src="avatar.png"><div><div class="n">Cátia Creator {BADGE}</div><div class="u">@catiacreator</div></div></div><p>{t}</p></div></div>'''
html = '''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts/fonts.css"><style>
body{margin:0;background:#fff;display:flex}
.s{width:432px;height:540px;background:#fff;box-sizing:border-box;padding:28px 26px;display:flex;flex-direction:column;justify-content:flex-start;font-family:Inter,-apple-system,sans-serif;color:#0f1419}
.s.c{justify-content:center}
.h{display:flex;gap:10px;align-items:center;margin-bottom:16px}
.h img{width:40px;height:40px;border-radius:50%;object-fit:cover}
.n{font-weight:700;font-size:15px;display:flex;align-items:center;gap:4px}
.u{color:#536471;font-size:13.5px}
p{margin:0;font-size:17px;line-height:1.42}
</style></head><body>''' + ''.join(slide(t,c) for t,c in S) + '</body></html>'
open('index.html','w').write(html)

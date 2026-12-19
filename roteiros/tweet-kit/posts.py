import sys; sys.path.insert(0, '.')
from kit import *
N = sys.argv[1]; R = '..'
FOLLOW = "Ah! E não te esqueças de seguir a Cátia Creator 👉 @catiacreator"
def wave():
    hs=[8,16,26,12,30,20,10,24,14,28,18,8,22,12]
    return '<div class="wave">'+''.join(f'<i style="height:{h}px"></i>' for h in hs)+'</div>'

# 1 · Tânia Laranjo
build(f'{R}/tweet-ancoragem-parceria', [
 ("😬 Uma influencer pediu uma publicidade a uma jornalista da CMTV.<br><br>A conversa acabou em insultos… e foi parar ao Instagram da jornalista 👇", False,
  news('tania.jpg','infocul.pt','Tânia Laranjo denuncia abordagem de influencer que acabou em insultos')),
 ("A Tânia Laranjo recebeu uma mensagem de uma jovem «maquilhadora‑influencer» a propor uma publicidade. Recusou: as regras da profissão não o permitem.<br><br>A jovem insistiu e pediu contactos de famosos. Nova recusa. A conversa acabou em insultos.", False, ""),
 ("A Tânia publicou a conversa toda no Instagram. Vê tu 👇", False,
  '<div style="position:relative;width:272px;margin:14px auto 0 50px">'
  '<div class="vis vidbox" id="vid" style="width:272px;height:340px;margin:0;background:#0f1419"></div>'
  '<div class="hand" style="position:absolute;left:286px;top:60px;transform:rotate(-10deg)">vídeo</div>'
  '<svg style="position:absolute;left:270px;top:100px;overflow:visible" width="80" height="90" viewBox="0 0 80 90" fill="none" stroke="#e0245e" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">'
  '<path d="M48 4 C 58 34, 44 62, 8 70"/><path d="M20 58 L 7 70 L 22 80"/></svg></div>'),
 ("Numa parceria é igual:<br><br>Não sabes as regras de quem estás a abordar, e ofereces na mesma.<br><br>Ouves um «não», e insistes.<br><br>Ficas chateada, e escreves o que não devias.", False, ""),
 ("Antes de enviares uma proposta a uma marca ou a alguém conhecido:", False,
  '<div class="vis chk"><b>3 regras</b><div>1️⃣ Confirma se a pessoa pode aceitar (há profissões com regras)</div><div>2️⃣ Diz em 2 linhas o que ganhas tu e o que ganha ela</div><div>3️⃣ Aceita o «não» à primeira e agradece</div></div>'),
 ("Cada mensagem que envias é uma montra.<br><br>Escreve como se fosse ser publicada. 📸", False, photo('tania.jpg','Infocul')),
 ("Envia isto à amiga que vai começar a mandar propostas a marcas 💌<br><br>E segue a Cátia Creator 👉 @catiacreator", True, ""),
], f"""Uma influencer pediu uma publicidade a uma jornalista, ouviu um «não» e acabou nos insultos. A conversa foi parar ao Instagram da jornalista. 😬

Antes de enviares uma proposta a uma marca ou a alguém conhecido:

1️⃣ Confirma se a pessoa pode aceitar (há profissões com regras)
2️⃣ Diz em 2 linhas o que ganhas tu e o que ganha ela
3️⃣ Aceita o «não» à primeira e agradece

Cada mensagem que envias é uma montra. Escreve como se fosse ser publicada. 📸

💬 Queres aprender a falar com marcas sem passar por isto? Comenta CLUBE e eu envio-te tudo por mensagem.

Fonte: Infocul (infocul.pt)

{FOLLOW}""", [f'{N}/tania.jpg'])

# 2 · Claude Quick Write
build(f'{R}/tweet-ancoragem-quickwrite', [
 ("🎙️ O Claude agora escreve o que dizes em quase todas as aplicações do computador.<br><br>Carregas num atalho, falas, e o texto aparece.", False,
  f'<div class="vis field"><div class="inp">Hoje quero falar-vos de uma coisa que mudou a forma como escrevo as minhas legendas…</div><div class="mic"><div class="dot">🎙</div>{wave()}<span>a ouvir…</span></div></div>'),
 ("Chama‑se Quick Write e foi lançado pela Anthropic esta semana.<br><br>Está em fase de testes e também funciona no plano grátis.", False,
  '<div class="vis chips"><span>Mac</span><span>Windows</span><span>Linux</span><span class="b">Plano grátis</span><span class="b">60 línguas no ditado</span></div>'),
 ("Saiu dias depois de a OpenAI lançar o Skydive, o comando por voz dela.<br><br>A corrida agora é pela tua voz.", False, ""),
 ("Para quem cria conteúdo, isto muda o dia:<br><br>Falas a ideia assim que ela aparece.<br><br>Ditas a legenda como a dirias a uma amiga.<br><br>Escreves o roteiro sem estar agarrada ao teclado.", False, ""),
 ("Experimenta hoje:<br><br>1️⃣ Abre o sítio onde escreves as legendas<br>2️⃣ Carrega no atalho do Quick Write e fala a ideia como se fosse um áudio<br>3️⃣ Lê, corta o que sobra e publica", False, ""),
 ("A tua melhor legenda já existe.<br><br>Está nos áudios que mandas às amigas. 🎧", False,
  f'<div class="vis vs"><div class="a"><span>O que dizes</span>{wave()}</div><div class="bb"><span>O que fica escrito</span><b>«Escrevi isto sem tocar no teclado.»</b></div></div>'),
 ("Envia isto à amiga que demora uma hora a escrever uma legenda ⌨️<br><br>E segue a Cátia Creator 👉 @catiacreator", True, ""),
], f"""O Claude agora escreve o que dizes em quase todas as aplicações do computador. Chama-se Quick Write: carregas num atalho, falas, e o texto aparece. 🎙️

Está em fase de testes para Mac, Windows e Linux, e também funciona no plano grátis.

Experimenta hoje:

1️⃣ Abre o sítio onde escreves as legendas
2️⃣ Carrega no atalho e fala a ideia como se fosse um áudio
3️⃣ Lê, corta o que sobra e publica

A tua melhor legenda já existe. Está nos áudios que mandas às amigas. 🎧

📩 Envia isto à amiga que demora uma hora a escrever uma legenda.

Fonte: CNBC (cnbc.com)

{FOLLOW}""")

# 3 · Renata Lo Prete
build(f'{R}/tweet-ancoragem-lado-escondido', [
 ("🎤 A apresentadora mais séria do Jornal da Globo apareceu a cantar pagode no karaoke.<br><br>E a internet ficou apaixonada 👇", False,
  news('renata.jpg','areavip.com.br','Renata Lo Prete surge dançando em pagode e momento viraliza na web')),
 ("A Renata Lo Prete publicou um vídeo a cantar «P do Pecado» na festa de Natal com os colegas.<br><br>Na legenda, brincou que cumpriu a «última meta de 2026».", False, ""),
 ("O vídeo tornou‑se viral, quase só com elogios.<br><br>Ninguém esperava aquilo dela. E foi exatamente por isso que funcionou.", False, ""),
 ("A surpresa aproxima.<br><br>Quando alguém mostra um lado que não esperávamos, sentimos que a conhecemos melhor.", False,
  '<div class="vis vs"><div class="a"><span>O que já mostras</span><b>O trabalho</b></div><div class="bb"><span>O que ainda não viram</span><b>Tu</b></div></div>'),
 ("No teu perfil é igual:<br><br>Se só mostras o trabalho, mostra um hobby.<br><br>Se és sempre séria, mostra uma gargalhada.<br><br>Se tudo parece perfeito, mostra um bastidor.", False, ""),
 ("Esta semana:<br><br>1️⃣ Escolhe um lado teu que as seguidoras ainda não viram<br>2️⃣ Faz um story ou um reel curto com ele<br>3️⃣ Liga‑o a ti com uma frase: «Também sou isto»", False, photo('renata.jpg','Área VIP')),
 ("As pessoas seguem o conteúdo. Ficam pela pessoa. 🤍<br><br>Envia isto à amiga que é muito mais divertida do que o Instagram dela mostra.<br><br>E segue a Cátia Creator 👉 @catiacreator", True, ""),
], f"""A apresentadora mais séria do Jornal da Globo apareceu a cantar pagode no karaoke e a internet ficou apaixonada. 🎤

Quando alguém mostra um lado que não esperávamos, sentimos que a conhecemos melhor.

Esta semana:

1️⃣ Escolhe um lado teu que as seguidoras ainda não viram
2️⃣ Faz um story ou um reel curto com ele
3️⃣ Liga-o a ti com uma frase: «Também sou isto»

As pessoas seguem o conteúdo. Ficam pela pessoa. 🤍

📩 Envia isto à amiga que é muito mais divertida do que o Instagram dela mostra.

Fonte: Área VIP (areavip.com.br)

{FOLLOW}""", [f'{N}/renata.jpg'])

# 4 · TikTok Autocut
M = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']
build(f'{R}/tweet-ancoragem-resumo-ano', [
 ("📲 O TikTok quer entrar na tua galeria para fazer vídeos por ti.<br><br>Antes de deixares, lê isto 👇", False,
  news('tiktok.jpg','marketeer.sapo.pt','TikTok quer vasculhar as suas fotografias para criar vídeos: a surpresa de Natal que pode levantar dúvidas sobre privacidade')),
 ("Chama‑se Autocut: junta fotos e vídeos do telemóvel e monta vídeos curtos com modelos prontos.<br><br>Há também o «2026 Recap», de 22 de dezembro a 6 de janeiro, que fica mais pessoal se deres acesso à galeria.", False, ""),
 ("A Marketeer já levanta dúvidas sobre a privacidade.<br><br>Dar acesso à galeria inteira é dar acesso a tudo o que lá está.", False,
  '<div class="vis perm"><div class="pbox"><div class="t">Permitir acesso às fotografias?</div><div class="d">A app quer ver as fotos e vídeos da tua galeria.</div><div class="o">Selecionar fotografias</div><div class="o st2">Permitir acesso total</div><div class="o">Não permitir</div></div></div>'),
 ("Antes de carregares em «Permitir»:<br><br>Não precisas de dar a galeria toda, podes escolher as fotos.<br><br>Não precisas da app para fazer o teu resumo.<br><br>Não precisas de um modelo pronto para contar o teu ano.", False, ""),
 ("Faz tu o teu resumo de 2026 em reel:<br><br>1️⃣ Escolhe 12 fotos, uma por mês<br>2️⃣ 1 segundo cada, ao ritmo da música<br>3️⃣ No ecrã: «2026 em 12 segundos»<br>4️⃣ Termina com o que vem em 2027", False,
  '<div class="vis months">'+''.join(f'<span>{m}</span>' for m in M)+'</div>'),
 ("E vê hoje que acesso às fotos dás a cada app.<br><br>No iPhone: Definições › Privacidade e segurança › Fotografias.", False, photo('tiktok.jpg','Marketeer')),
 ("Envia isto à amiga que vai fazer o resumo do ano 🎞️<br><br>E segue a Cátia Creator 👉 @catiacreator", True, ""),
], f"""O TikTok quer entrar na tua galeria para fazer vídeos por ti. Antes de carregares em «Permitir», lê isto. 📲

Faz tu o teu resumo de 2026 em reel:

1️⃣ Escolhe 12 fotos, uma por mês
2️⃣ 1 segundo cada, ao ritmo da música
3️⃣ No ecrã: «2026 em 12 segundos»
4️⃣ Termina com o que vem em 2027

E vê hoje que acesso às fotos dás a cada app. No iPhone: Definições › Privacidade e segurança › Fotografias.

📩 Envia isto à amiga que vai fazer o resumo do ano.

Fonte: Marketeer (marketeer.sapo.pt)

{FOLLOW}""", [f'{N}/tiktok.jpg'])

# 5 · Shakira
build(f'{R}/tweet-ancoragem-silencio', [
 ("🎟️ Os bilhetes para os concertos da Shakira no Brasil desapareceram do site.<br><br>Ninguém explicou porquê. E o público começou a inventar 👇", False,
  news('shakira.jpg','metropoles.com','Venda de ingressos para os shows de Shakira no Brasil é interrompida')),
 ("A venda para os quatro concertos parou no site da Fever. Esgotou? Há cancelamentos? Não se sabe.<br><br>Duas produtoras já tinham saído do espetáculo de Ano Novo em Balneário Camboriú. Cancelamento oficial, não há.", False, ""),
 ("A menos de duas semanas do Ano Novo, o silêncio virou notícia.<br><br>Quando ninguém explica, cada pessoa conta a sua versão.", False,
  '<div class="vis bubs"><span>Esgotou?</span><span>Foi cancelado?</span><span>Mudou de data?</span><span>E o meu bilhete?</span><span>Alguém sabe alguma coisa?</span></div>'),
 ("No teu negócio é igual:<br><br>Uma encomenda atrasa e, se não falas, acham que não chega.<br><br>Um link deixa de funcionar e, se não explicas, acham que é burla.<br><br>Uma live é cancelada e, se ficas calada, acham que desististe.", False, ""),
 ("Se algo correr mal:<br><br>1️⃣ Fala primeiro, antes das perguntas<br>2️⃣ Diz o que sabes e o que ainda não sabes<br>3️⃣ Dá uma data para a próxima atualização<br>4️⃣ Cumpre essa data", False, ""),
 ("O silêncio também comunica.<br><br>Só que comunica o que os outros quiserem. 🤫", False, photo('shakira.jpg','Metrópoles')),
 ("Envia isto a quem tem um negócio online 💼<br><br>E segue a Cátia Creator 👉 @catiacreator", True, ""),
], f"""Os bilhetes para os concertos da Shakira no Brasil desapareceram do site e ninguém explicou porquê. Resultado: o público começou a inventar. 🎟️

Se algo correr mal no teu negócio:

1️⃣ Fala primeiro, antes das perguntas
2️⃣ Diz o que sabes e o que ainda não sabes
3️⃣ Dá uma data para a próxima atualização
4️⃣ Cumpre essa data

O silêncio também comunica. Só que comunica o que os outros quiserem. 🤫

📩 Envia isto a quem tem um negócio online.

Fonte: Metrópoles (metropoles.com)

{FOLLOW}""", [f'{N}/shakira.jpg'])

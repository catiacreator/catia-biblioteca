/* 10 carrosséis a partir de temas da Tay: só fica a ideia central. Exemplos, histórias, citações, ordem dos argumentos
   e frases finais são todos novos e do mundo da Cátia (Instagram, conteúdo, IA, alunas), para ninguém reconhecer a origem.
   Forma = fórmula da Luiza, em storytelling: capa com gancho de história → "Não é X. Nem Y." → o que aconteceu → a viragem →
   passos 1, 2, 3 → "O que muda: ~~antes~~ → depois" → desafio ("faz isto e conta-me") → CTA CLUBE / MENTORIA.
   Regras: nenhum nome, caso, citação ou frase da Tay; histórias na primeira pessoa vão para "rever" para a Cátia confirmar;
   fotos só com o cabelo pelos ombros.
   Cada slide: [layout, {campos}]. Campos: foto (id da biblioteca), fundo, a, b, c, fy (posição da foto, 0 a 100), esc (escurecer, 0 a 100). */
(() => {
const CTA = fundo => ['cta', {fundo, a: 'Queres todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tens acesso a tudo (até 26/12).\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}];
const LEG = '\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
window.PRONTOS = [
{
  id: 'p01-muse', nome: '01 · Perguntei ao ChatGPT quem me recomendava', tay: 'É O FIM DO CHATGPT (notícia + palavra-chave)',
  legenda: 'Fiz o teste por curiosidade e fiquei a pensar nisto o dia todo.\n\nAs pessoas já não pesquisam só no Google. Perguntam à IA. E a IA responde com nomes.\n\nJá fizeste o teste com o teu nome?' + LEG,
  rever: ['Slide 3: faz mesmo o teste no ChatGPT (ou noutra IA) e escreve o que aconteceu contigo. Se apareceste, muda a história para «apareci, mas…».'],
  slides: [
    ['capa', {foto: 'retrato-noite', fy: 25, a: 'Perguntei ao ChatGPT\nquem me recomendava para aprender Instagram.', b: 'A resposta deixou-me a pensar ->'}],
    ['liso', {fundo: 'castanho', a: '**Não é o Google. Nem são os teus seguidores.**', b: 'A primeira opinião que a cliente ouve já vem, muitas vezes, de uma IA. ->'}],
    ['dialogo', {foto: 'computador', fy: 40, a: 'O que aconteceu:', b: 'deu-me uma lista de nomes, com uma frase sobre cada um.', c: '**Quem tinha uma frase clara sobre o que faz, aparecia. Quem não tinha, não existia.**'}],
    ['liso', {fundo: 'rosa', a: '**A IA só recomenda quem consegue explicar.**', c: 'Se nem tu dizes numa frase o que fazes, ela também não vai dizer por ti. ->'}],
    ['dialogo', {foto: 'secretaria-pb', fy: 35, a: '1. Escreve a tua frase.', b: '«Ajudo [quem] a [resultado] com [como].»', c: '**Põe-na na bio, no site e na primeira linha dos posts.**'}],
    ['dialogo', {foto: 'maos-escrever', fy: 45, a: '2. Usa as palavras da tua cliente.', b: 'Não as do teu curso. As que ela escreve quando pede ajuda.', c: '**É com essas que a IA a liga a ti.**'}],
    ['caixa', {foto: 'maos-planear', esc: 45, a: '3. Deixa rasto.', b: 'Posts com texto, não só imagem\nRespostas a perguntas reais\nO teu nome dito por outras pessoas', c: 'Quanto mais rasto, mais a IA te encontra. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~esperar que te descubram~~ → **seres a resposta que a IA dá**'}],
    ['dialogo', {foto: 'secretaria-noite', fy: 50, a: 'Faz o teste agora:', b: '«Quem me recomendas para [o que fazes] em Portugal?»', c: 'Apareceste? **Conta-me nos comentários.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p02-numero', nome: '02 · Tive vergonha de dizer o meu preço', tay: 'Eu fiz R$8.8 milhões na segunda-feira',
  legenda: 'Durante muito tempo, quando me perguntavam o preço, eu pedia desculpa antes de responder.\n\nHoje digo-o sem tremer. E não foi por ter ficado mais confiante. Foi por ter percebido o que entrego.\n\nTu ainda pedes desculpa pelo teu preço?' + LEG,
  rever: ['É uma história tua (vergonha de dizer o preço). Confirma ou ajusta os pormenores.'],
  slides: [
    ['capa', {foto: 'sofa-riso', fy: 30, a: 'A primeira vez que disse o meu preço,\nfiquei calada à espera do «é caro».'}],
    ['liso', {fundo: 'branco', a: '**Não era falta de coragem. Nem de clientes.**', b: 'Era não saber explicar o que valia o meu trabalho. ->'}],
    ['dialogo', {foto: 'telemovel-cama', fy: 60, a: 'Respondia às mensagens à noite,', b: 'escrevia o valor, apagava, baixava, voltava a escrever.', c: '**E mandava sempre o número mais baixo.**'}],
    ['liso', {fundo: 'castanho', a: '**O problema nunca foi o número.**', c: 'Era eu falar do preço antes de falar do que a pessoa ia ganhar. ->'}],
    ['dialogo', {foto: 'tripe-sala', fy: 30, a: '1. Fala primeiro do depois.', b: 'Como fica a vida da cliente quando acabarmos.', c: '**O preço vem no fim, não no início.**'}],
    ['dialogo', {foto: 'livraria', fy: 30, a: '2. Junta provas.', b: 'Uma mensagem, um antes e depois, um número de uma aluna.', c: '**Quem vê o resultado de outra pessoa não precisa de ser convencido.**'}],
    ['caixa', {foto: 'maos-caderno', esc: 45, a: '3. Treina a frase.', b: 'Diz o valor\nPára de falar\nEspera pela resposta', c: 'O silêncio não é teu inimigo. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~pedir desculpa pelo preço~~ → **explicar o que a pessoa leva**'}],
    ['dialogo', {foto: 'poltrona-noite', fy: 50, a: 'Escreve nos comentários', b: 'o resultado que a tua cliente tem depois de trabalhar contigo.', c: '**Numa frase. Depois lê-a antes de dizeres o preço.**'}],
    CTA('castanho')
  ]
},
{
  id: 'p03-rotina', nome: '03 · Vi 40 rotinas da manhã num dia', tay: 'Dá pra ter sucesso acordando às 10am',
  legenda: 'O Instagram está cheio de manhãs perfeitas. A tua não tem de ser uma delas.\n\nA que horas é que o teu cérebro funciona melhor?' + LEG,
  rever: ['Slide 3: confirma que te revês nisto (trabalhar melhor à noite) ou troca pelo teu horário real.'],
  slides: [
    ['capa', {foto: 'campo-retrato', fy: 25, a: 'Vi 40 vídeos de «a minha rotina da manhã»\nnum só dia. Fechei a app cansada.'}],
    ['liso', {fundo: 'branco', a: '**Não é preguiça. Nem falta de disciplina.**', b: 'É tentares viver o dia de outra pessoa. ->'}],
    ['dialogo', {foto: 'janela-chuva', fy: 50, a: 'Eu escrevo os melhores posts depois do jantar.', b: 'De manhã respondo a mensagens e trato do que não exige cabeça.', c: '**Demorei anos a deixar de me sentir culpada por isso.**'}],
    ['liso', {fundo: 'castanho', a: '**A rotina perfeita não existe.**', c: 'Existe a que te leva ao que queres, com a energia que tens. ->'}],
    ['dialogo', {foto: 'cafe', fy: 45, a: '1. Descobre a tua hora boa.', b: 'Durante uma semana, aponta quando te sentes mais desperta.', c: '**É aí que vai o trabalho difícil.**'}],
    ['dialogo', {foto: 'tripe-gravar', fy: 40, a: '2. Protege essa hora.', b: 'Sem reuniões, sem mensagens, sem lavar loiça.', c: '**Uma hora boa vale mais do que quatro distraídas.**'}],
    ['caixa', {foto: 'biblioteca-noite', esc: 50, a: '3. Arruma o resto à volta.', b: 'Tarefas leves quando estás cansada\nPausas antes de te esgotares\nUm fim de dia que seja teu', c: 'E esquece a rotina dos outros. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~a manhã de outra pessoa~~ → **o teu dia, ao teu ritmo**'}],
    ['dialogo', {foto: 'alfama-tarde', fy: 25, a: 'Conta-me nos comentários:', b: 'és de manhã, de tarde ou de noite?', c: '**Quero ver quantas somos do clube da noite.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p04-concorrencia', nome: '04 · Contas que começaram em janeiro', tay: 'Não existe "competição"',
  legenda: 'Ter medo de quem faz o mesmo que tu é normal. Mas olha para os perfis com atenção: a maioria já parou.\n\nQuanto tempo seguido já publicaste sem falhar?' + LEG,
  rever: ['Slide 3: faz mesmo a pesquisa no teu nicho antes de publicar, para o exemplo ser real.'],
  slides: [
    ['capa', {foto: 'correr-parque', fy: 30, a: 'Fui ver as contas do meu nicho\nque começaram em janeiro.'}],
    ['liso', {fundo: 'castanho', a: '**Não é falta de talento. Nem de ideias.**', b: 'O que separa quem cresce de quem desaparece é mais simples. ->'}],
    ['dialogo', {foto: 'secretaria-cima', fy: 40, a: 'O que encontrei:', b: 'a maioria tinha o último post em março ou abril.', c: '**Começaram com tudo. E pararam quando os números não vieram logo.**'}],
    ['liso', {fundo: 'rosa', a: '**A tua concorrência real não são as outras.**', c: 'É a tua vontade de parar ao terceiro mês. ->'}],
    ['dialogo', {foto: 'cafe-pb', fy: 35, a: '1. Combina um ritmo que aguentas.', b: 'Três posts por semana durante um ano ganham a sete por semana durante um mês.', c: '**Pequeno e sempre.**'}],
    ['dialogo', {foto: 'quarto-gravar', fy: 40, a: '2. Prepara-te para o mês sem resultados.', b: 'Ele vai chegar. Decide já o que fazes nesse dia.', c: '**Quem decide antes, não desiste depois.**'}],
    ['caixa', {foto: 'telemovel-cafe', esc: 45, a: '3. Mede o que depende de ti.', b: 'Quantos posts publicaste\nQuantas conversas começaste\nQuanto aprendeste este mês', c: 'Os seguidores vêm atrás disto. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~olhar para as outras com medo~~ → **continuar quando elas param**'}],
    ['dialogo', {foto: 'tweed', fy: 20, a: 'Compromete-te comigo:', b: 'escreve nos comentários o ritmo que vais manter até ao verão.', c: '**Em junho venho perguntar.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p05-enganada', nome: '05 · «Eu não sou boa a falar para a câmara»', tay: '"Quantas coisas você deixou de viver" (legenda de cinema)',
  legenda: 'Há frases que repetimos tantas vezes que deixamos de perguntar se são verdade.\n\nQual é a tua?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'selfie', fy: 30, a: '«Eu não sou boa a falar para a câmara.»\nOuço esta frase todas as semanas.'}],
    ['liso', {fundo: 'castanho', a: '**Não é timidez. Nem falta de jeito.**', b: 'É uma frase antiga que nunca foi posta à prova. ->'}],
    ['frase', {foto: 'canto-gravacao', fy: 50, esc: 20, a: '«O meu nicho já está **saturado**.»'}],
    ['frase', {foto: 'secretaria-noite', fy: 50, esc: 20, a: '«Com tão poucos seguidores, **ninguém** me compra.»'}],
    ['liso', {fundo: 'rosa', a: '**Quase sempre são frases sem prova nenhuma.**', c: 'Só nunca ninguém as testou. ->'}],
    ['dialogo', {foto: 'maos-escrever', fy: 45, a: '1. Escreve a frase que te trava.', b: 'Exatamente como a dizes na tua cabeça.', c: '**Lida em voz alta, já soa diferente.**'}],
    ['dialogo', {foto: 'cafe-manha', fy: 40, a: '2. Faz um teste pequeno.', b: 'Três stories a falar. Uma oferta a dez pessoas. Um post sobre o tema «saturado».', c: '**Um teste vale mais do que mil opiniões tuas sobre ti.**'}],
    ['dialogo', {foto: 'rua-eletrico', fy: 50, a: '3. Olha para o resultado, não para o medo.', b: 'O que aconteceu mesmo?', c: '**Quase nunca é o que imaginaste.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~«eu sou assim»~~ → **«vou testar e ver»**'}],
    ['dialogo', {foto: 'sofa-domingo', fy: 25, a: 'Deixa nos comentários', b: 'a frase que vais testar esta semana.', c: '**Depois diz-me se era verdade.**'}],
    CTA('castanho')
  ]
},
{
  id: 'p06-colapso', nome: '06 · Desbloqueei o telemóvel 96 vezes', tay: 'Estamos vivendo um colapso bizarro',
  legenda: 'Vivo do Instagram e mesmo assim precisei deste número para acordar.\n\nVai ao tempo de ecrã agora. Quantas vezes desbloqueaste ontem?' + LEG,
  rever: ['Slides 1, 3 e 9: troca o 96 pelo teu número real (está em Definições > Tempo de ecrã). O print do slide 3 é recriado: troca-o pelo teu.'],
  slides: [
    ['capa', {foto: 'telemovel-cama', fy: 60, a: 'Ontem desbloqueei o telemóvel 96 vezes.\nE eu trabalho com isto.'}],
    ['liso', {fundo: 'branco', a: '**Não foi trabalho. Nem foram urgências.**', b: 'Foi hábito, quase sempre sem dar por isso. ->'}],
    ['prova', {foto: 'print-tempo-ecra', fy: 0, fundo: 'rosa', a: 'Abri o tempo de ecrã por curiosidade e vi o número.', b: 'Fiquei a pensar no que deixei de ver em cada uma das 96.', p: 'o teu tempo de ecrã de ontem'}],
    ['liso', {fundo: 'castanho', a: '**Criar conteúdo não é o mesmo que viver colada ao ecrã.**', c: 'Os melhores posts que escrevi nasceram longe dele. ->'}],
    ['dialogo', {foto: 'quarto-manha', fy: 40, a: '1. Uma refeição por dia sem telemóvel.', b: 'Na mesa, só o prato e quem está contigo.', c: '**Repara no que ouves.**'}],
    ['dialogo', {foto: 'maos-caderno', fy: 50, a: '2. Ideias no papel, não nas notas da app.', b: 'Um caderno não te manda notificações.', c: '**E as ideias ficam mais tuas.**'}],
    ['dialogo', {foto: 'nata-balcao', fy: 40, a: '3. Sai à rua de mãos vazias.', b: 'Dez minutos, à volta do quarteirão.', c: '**É lá fora que estão as histórias para contar.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~96 desbloqueios por dia~~ → **mais vida para contar**'}],
    ['frase', {foto: 'flores-mercado', fy: 50, esc: 20, a: 'Ontem foram 96.\n**Hoje quero que sejam menos.**'}],
    ['dialogo', {foto: 'rua-hora-azul', fy: 50, a: 'Vai ver o teu número agora', b: 'e escreve-o nos comentários.', c: '**Sem julgamentos. Eu já disse o meu.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p07-talento', nome: '07 · O que fazias aos 10 anos sem ninguém pedir?', tay: 'Negar seu talento é negar à Deus',
  legenda: 'O que fazias sem esforço em criança ainda está aí. Muitas vezes, é a melhor pista para o teu conteúdo.\n\nO que fazias em criança sem ninguém te pedir?' + LEG,
  rever: ['Slide 3: põe o que tu fazias em criança (ex.: escrever, desenhar, inventar histórias). Confirma que é verdade.'],
  slides: [
    ['capa', {foto: 'campo-retrato', fy: 25, a: 'O que fazias aos 10 anos\nsem ninguém te pedir?'}],
    ['liso', {fundo: 'castanho', a: '**Não era um passatempo. Nem uma fase.**', b: 'Era uma pista sobre aquilo em que és boa. ->'}],
    ['dialogo', {foto: 'computador', fy: 45, a: 'Eu passava as tardes a escrever histórias em cadernos.', b: 'Inventava personagens, dava-lhes nomes e escrevia o que lhes acontecia.', c: '**Hoje escrevo legendas todos os dias. Afinal, é o mesmo gesto.**'}],
    ['liso', {fundo: 'rosa', a: '**O que te torna diferente costuma estar aí.**', c: 'No que fazias sem esforço, antes de te dizerem o que era «útil». ->'}],
    ['dialogo', {foto: 'livraria', fy: 30, a: '1. Faz a lista.', b: 'Três coisas que fazias em criança sem ninguém mandar.', c: '**Não as julgues ainda.**'}],
    ['dialogo', {foto: 'secretaria-pb', fy: 35, a: '2. Procura onde já aparecem.', b: 'Nos teus posts mais comentados, nas tuas melhores aulas, nos elogios que recebes.', c: '**Já lá estão. Só não lhes deste nome.**'}],
    ['caixa', {foto: 'maos-planear', esc: 45, a: '3. Põe uma no teu trabalho.', b: 'Uma série de conteúdo\nUm formato só teu\nUma forma diferente de ensinar', c: 'É isso que ninguém consegue copiar. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~esconder o que te faz diferente~~ → **construir o negócio à volta disso**'}],
    ['dialogo', {foto: 'sofa-riso', fy: 30, a: 'Responde nos comentários:', b: 'o que fazias aos 10 anos?', c: '**Vou adorar ler isto.** 🧡'}],
    CTA('rosa')
  ]
},
{
  id: 'p08-desejo', nome: '08 · Dois cursos iguais, preços diferentes', tay: 'F*D@-se se o seu produto é bom',
  legenda: 'Ninguém compra só o conteúdo de um curso. Compra quem quer ser depois dele.\n\nO que é que a tua cliente quer sentir quando compra de ti?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'tweed', fy: 20, a: 'Duas criadoras vendem o mesmo curso.\nUma cobra o triplo e esgota.'}],
    ['liso', {fundo: 'castanho', a: '**Não é o conteúdo. Nem o número de seguidores.**', b: 'É aquilo que cada uma faz a cliente sentir. ->'}],
    ['dialogo', {foto: 'cafe', fy: 40, a: 'Uma diz: «12 aulas sobre Reels.»', b: 'A outra diz: «Vais deixar de ter vergonha de aparecer.»', c: '**Adivinha qual vende mais.**'}],
    ['liso', {fundo: 'rosa', a: '**As pessoas compram uma versão nova de si.**', c: 'O curso é o veículo. A mudança é o produto. ->'}],
    ['dialogo', {foto: 'tripe-sala', fy: 45, a: '1. Descobre a transformação.', b: 'Pergunta às tuas clientes: o que mudou em ti depois?', c: '**Usa as palavras delas, não as tuas.**'}],
    ['dialogo', {foto: 'janela-chuva', fy: 50, a: '2. Vende o depois, não o conteúdo.', b: 'Troca «12 aulas» por aquilo que ela vai conseguir fazer.', c: '**A lista de aulas vem no fim.**'}],
    ['caixa', {foto: 'comboio-noite', esc: 50, a: '3. Mostra quem já lá chegou.', b: 'O antes e o depois de uma aluna\nUma mensagem real\nO que ela faz hoje', c: 'É isso que cria desejo. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~vender um curso~~ → **vender quem ela vai ser**'}],
    ['dialogo', {foto: 'alfama-tarde', fy: 25, a: 'Escreve nos comentários', b: 'a frase que as tuas clientes dizem depois de trabalhar contigo.', c: '**É essa que vai para a tua próxima oferta.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p09-falhar', nome: '09 · O lançamento que correu mal', tay: 'Fracassar é um alívio',
  legenda: 'Contar o que correu mal não te tira autoridade. Dá-te credibilidade.\n\nO que é que aprendeste com algo que não resultou?' + LEG,
  rever: ['É uma história tua (um lançamento ou projeto que correu mal). Troca pelos pormenores reais ou escolhe outro episódio.'],
  slides: [
    ['capa', {foto: 'passadeira-multidao', fy: 35, a: 'Houve um lançamento meu\nque quase ninguém comprou.'}],
    ['liso', {fundo: 'branco', a: '**Não foi azar. Nem foi o algoritmo.**', b: 'Foi pressa. E aprendi mais com ele do que com os que correram bem. ->'}],
    ['dialogo', {foto: 'poltrona-noite', fy: 50, a: 'O que aconteceu:', b: 'abri as vendas sem ter falado do tema durante semanas.', c: '**As pessoas não estavam prontas. E eu fingi que estava tudo bem.**'}],
    ['liso', {fundo: 'castanho', a: '**Quando finalmente contei isto, recebi dezenas de mensagens.**', c: '«A mim também me aconteceu.» Foi o post que mais me aproximou de quem me segue. ->'}],
    ['dialogo', {foto: 'maos-escrever', fy: 45, a: '1. Conta o que aconteceu.', b: 'Sem drama e sem esconder os números.', c: '**Factos, não lamentos.**'}],
    ['dialogo', {foto: 'secretaria-cima', fy: 50, a: '2. Diz o que aprendeste.', b: 'É esta parte que faz o erro valer alguma coisa.', c: '**Para ti e para quem lê.**'}],
    ['dialogo', {foto: 'tripe-gravar', fy: 40, a: '3. Mostra o que fazes diferente agora.', b: 'O próximo passo, o novo plano.', c: '**Assim o erro vira prova de que sabes do que falas.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~esconder o que correu mal~~ → **ensinar com o que correu mal**'}],
    ['dialogo', {foto: 'telemovel-cafe', fy: 50, a: 'Esta semana, conta um erro teu', b: 'com estes três passos.', c: '**E vem dizer-me nos comentários como reagiram.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p10-metas', nome: '10 · Janeiro: «este ano vou faturar o dobro»', tay: 'Todo ano eu vejo empresários cometendo o mesmo erro',
  legenda: 'Uma meta só sai do papel quando vira coisas para fazer na segunda-feira.\n\nQual é a tua meta para o próximo ano? Escreve-a em ações.' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'selfie', fy: 30, a: 'Janeiro: «este ano vou faturar o dobro.»\nDezembro: o mesmo de sempre.'}],
    ['liso', {fundo: 'castanho', a: '**Não é falta de vontade. Nem de trabalho.**', b: 'É uma meta que nunca chegou à agenda. ->'}],
    ['dialogo', {foto: 'canto-gravacao', fy: 45, a: 'O que costuma acontecer:', b: 'a meta fica escrita na primeira página do caderno.', c: '**E em fevereiro já ninguém se lembra dela.**'}],
    ['liso', {fundo: 'rosa', a: '**Uma meta é um resultado. Tu só controlas ações.**', c: 'Por isso a pergunta não é «quanto?», é «o que faço esta semana?». ->'}],
    ['caixa', {foto: 'biblioteca-noite', esc: 50, a: '1. Traduz a meta em vendas.', b: 'Quanto custa o que vendes?\nQuantas vendas precisas por mês?\nQuantas por semana?', c: 'Agora já é um número pequeno. ->'}],
    ['caixa', {foto: 'quarto-gravar', esc: 45, a: '2. Traduz as vendas em ações.', b: 'Quantos posts a falar da oferta\nQuantas conversas no direct\nQuantos convites para comprar', c: 'Isto é o que vai para a agenda. ->'}],
    ['dialogo', {foto: 'eletrico-chuva', fy: 40, a: '3. Revê à sexta-feira.', b: 'Fizeste as ações? Então ajusta. Não fizeste? Então percebe porquê.', c: '**Quinze minutos por semana mudam o ano.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~uma meta bonita em janeiro~~ → **uma lista do que fazer na segunda-feira**'}],
    ['dialogo', {foto: 'secretaria-noite', fy: 50, a: 'Faz já as contas:', b: 'quantas vendas por semana precisas para a tua meta?', c: '**Escreve o número nos comentários.**'}],
    CTA('rosa')
  ]
}
];
window.PRONTOS.forEach(p => { p.grupo = p.grupo || 'Modelados da Tay'; });
})();

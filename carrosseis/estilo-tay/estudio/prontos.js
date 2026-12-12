/* 10 carrosséis modelados da Tay: o conteúdo (a ideia) é dela, a forma é a fórmula da Luiza e as palavras são da Cátia, em storytelling.
   Fórmula (carrossel A da Luiza): capa com gancho de história → "Não é X. Nem Y." → o que aconteceu → a viragem →
   passos 1, 2, 3 → "O que muda: ~~antes~~ → depois" → desafio ("faz isto e conta-me") → CTA CLUBE / MENTORIA.
   Regra: nenhuma frase igual à da Tay; números e casos só se forem verdadeiros (o resto vai em "rever").
   Cada slide: [layout, {campos}]. Campos: foto (id da biblioteca), fundo, a, b, c, fy (posição da foto, 0 a 100), esc (escurecer, 0 a 100). */
(() => {
const CTA = fundo => ['cta', {fundo, a: 'Queres todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tens acesso a tudo (até 26/12).\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}];
const LEG = '\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
window.PRONTOS = [
{
  id: 'p01-muse', nome: '01 · Pedi à IA uma viagem e ela reservou tudo', tay: 'É O FIM DO CHATGPT (notícia + palavra-chave)',
  legenda: 'Há pouco tempo, para escolher um hotel, abríamos dez separadores. Daqui a pouco vamos só pedir.\n\nE quando pedirmos, quem é que a IA vai sugerir? É isso que me interessa.\n\nJá deixaste uma IA escolher alguma coisa por ti?' + LEG,
  rever: ['O Muse (a IA da Meta) foi lançado no Brasil. Confirma se já chegou a Portugal e o que faz por cá antes de publicar.'],
  slides: [
    ['capa', {foto: 'retrato-noite', fy: 25, a: 'Imagina pedir à IA uma viagem\ne ela tratar de tudo sozinha.', b: 'Já existe. Chama-se Muse e é da Meta ->'}],
    ['liso', {fundo: 'castanho', a: '**Não é mais um ChatGPT. Nem mais um chatbot.**', b: 'É uma IA que deixa de responder e passa a fazer. ->'}],
    ['dialogo', {foto: 'computador', fy: 40, a: 'O que mudou:', b: 'pedes o fim de semana em Sevilha e ela compara voos, escolhe o hotel e marca a mesa para jantar.', c: '**Tu só dizes que sim.**'}],
    ['liso', {fundo: 'rosa', a: '**E isto muda tudo para quem vende.**', c: 'Se é a IA que escolhe, a tua marca tem de estar na cabeça dela, não só na do cliente. ->'}],
    ['dialogo', {foto: 'janela-cidade', fy: 40, a: 'As marcas grandes já perceberam.', b: 'Estão a tratar isto como um novo canal de vendas que não se compra com anúncios.', c: '**E as pequenas podem chegar lá primeiro.**'}],
    ['caixa', {foto: 'maos-planear', esc: 45, a: 'Como te preparas:', b: 'Diz numa frase o que fazes e para quem\nAparece onde o teu cliente já procura\nPublica com as palavras que ele escreve na pesquisa', c: 'A IA recomenda quem consegue perceber. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~a IA escolhe a concorrência~~ → **a IA recomenda-te a ti**'}],
    ['dialogo', {foto: 'secretaria-noite', fy: 50, a: 'Faz este teste hoje:', b: 'pergunta a uma IA quem recomenda na tua área, na tua cidade.', c: 'Apareceste? **Conta-me nos comentários.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p02-numero', nome: '02 · Se eu te disser quanto faturei', tay: 'Eu fiz R$8.8 milhões na segunda-feira',
  legenda: 'Falar de dinheiro ainda deixa muita gente desconfortável. A mim também deixava.\n\nMas aprendi que o número diz pouco. O que interessa é o que está por trás dele.\n\nO que é que sentiste quando leste a capa?' + LEG,
  rever: ['O slide 3 é uma história tua (a primeira vez que partilhaste um resultado): confirma ou ajusta.', 'Se tiveres prints de mensagens de alunas, junta-os à biblioteca como "Prova" e troca a foto do slide 6 por um.'],
  slides: [
    ['capa', {foto: 'sofa-riso', fy: 30, a: 'Se eu te disser quanto faturei este mês,\nvais sentir uma de três coisas.'}],
    ['liso', {fundo: 'branco', a: '**Não é inveja. Nem é só curiosidade.**', b: 'É uma mistura que quase toda a gente sente quando alguém fala de dinheiro. ->'}],
    ['dialogo', {foto: 'secretaria-noite', fy: 50, a: 'A primeira vez que partilhei um resultado,', b: 'recebi parabéns, desconfiança e duas mensagens zangadas.', c: '**E percebi que o número não era o que importava.**'}],
    ['liso', {fundo: 'castanho', a: '**O meu número não muda a tua vida.**', c: 'O que muda é perceberes que dá para ganhar bem a fazer uma coisa boa. ->'}],
    ['dialogo', {foto: 'bastidor', fy: 30, a: '1. Começa pelo valor.', b: 'Antes de pensares no preço, pensa no que a pessoa leva para casa.', c: '**Quem recebe muito não regateia.**'}],
    ['dialogo', {foto: 'tripe-sala', fy: 30, a: '2. Mede-te pelos resultados dos outros.', b: 'O meu trabalho não é vender cursos. É ver as minhas alunas a crescer.', c: '**O dinheiro vem atrás disso.**'}],
    ['caixa', {foto: 'maos-planear', esc: 45, a: '3. Não escolhas entre dinheiro e arte.', b: 'Cria com cuidado\nCobra o que vale\nE mostra o caminho a quem vem atrás', c: 'Dá para ter as duas coisas. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~vender por vender~~ → **crescer porque os outros crescem contigo**'}],
    ['dialogo', {foto: 'poltrona-noite', fy: 50, a: 'Pensa no teu último cliente.', b: 'O que é que ele tem hoje que não tinha antes de ti?', c: '**Escreve-o nos comentários.** Vais ver que vale mais do que cobraste.'}],
    CTA('castanho')
  ]
},
{
  id: 'p03-rotina', nome: '03 · O sucesso não acorda às 5h', tay: 'Dá pra ter sucesso acordando às 10am',
  legenda: 'Passei anos a sentir-me culpada por não acordar às 5h. Hoje sei que a rotina certa é a que serve o que queres.\n\nPara ti, o que é sucesso? Escreve numa frase.' + LEG,
  rever: ['O slide 3 é uma confissão: confirma que os teus horários são mesmo assim ou ajusta.'],
  slides: [
    ['capa', {foto: 'campo-retrato', fy: 25, a: 'Venderam-te a história\nde que o sucesso acorda às 5h.', c: 'Não te vou mentir'}],
    ['liso', {fundo: 'branco', a: '**Não é a hora a que acordas. Nem o banho gelado.**', b: 'É saberes para onde vais. ->'}],
    ['dialogo', {foto: 'quarto-manha', fy: 50, a: 'Eu tentei a rotina perfeita.', b: 'Despertador às 5h, treino, sumo verde. Durou uma semana.', c: '**Hoje almoço a meio da tarde e o negócio cresce na mesma.**'}],
    ['liso', {fundo: 'castanho', a: 'Elon Musk chegou a dormir no chão da fábrica da Tesla.', b: 'Ninguém lhe chama rotina perfeita. Chama-se prioridade. ->'}],
    ['dialogo', {foto: 'maos-escrever', fy: 45, a: '1. Define o que é sucesso para ti.', b: 'Não o da influencer das 5h. O teu.', c: '**Sem isto, copias a rotina de quem quer outra coisa.**'}],
    ['dialogo', {foto: 'tripe-gravar', fy: 40, a: '2. Aceita uma fase desequilibrada.', b: 'Para chegares longe em alguma coisa, vai haver meses em que ela leva mais do que devia.', c: '**Faz parte. Não é para sempre.**'}],
    ['caixa', {foto: 'biblioteca-noite', esc: 50, a: '3. Deixa a rotina seguir a ambição.', b: 'Primeiro o destino\nDepois o horário\nE só no fim os hábitos', c: 'Nunca ao contrário. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~copiar a rotina dos outros~~ → **construir a tua à volta do que queres**'}],
    ['dialogo', {foto: 'alfama-tarde', fy: 25, a: 'Responde só a isto:', b: 'o que é sucesso para ti, numa frase?', c: '**Deixa-a nos comentários.** Eu leio todas.'}],
    ['citacao', {fundo: 'castanho', a: '"Decide primeiro quem queres ser. O resto é trabalho."', b: 'Ideia de Epicteto'}],
    CTA('rosa')
  ]
},
{
  id: 'p04-concorrencia', nome: '04 · Começaram 100 pessoas contigo', tay: 'Não existe "competição"',
  legenda: 'A concorrência assusta menos quando percebes quantas pessoas desistem pelo caminho.\n\nO que vais levar a sério a partir de janeiro?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'chiado', fy: 20, a: 'Começaram 100 pessoas\na fazer o mesmo que tu.'}],
    ['liso', {fundo: 'castanho', a: '**Não são tuas inimigas. Nem tuas rivais.**', b: 'A maioria nem vai estar cá daqui a um ano. ->'}],
    ['caixa', {foto: 'comboio-noite', esc: 50, a: 'O que aconteceu às 100:', b: 'metade nunca passou da ideia\numa parte parou no primeiro problema\noutras queriam, mas não muito\noutras gastaram tempo no que não interessa', c: 'No fim, ficaram duas. ->'}],
    ['liso', {fundo: 'rosa', a: '**Toda a gente quer alguma coisa.**', c: 'Pouca gente a leva a sério o tempo suficiente para lá chegar. ->'}],
    ['dialogo', {foto: 'escadas-pb', fy: 50, a: '1. Leva uma ideia simples a sério.', b: 'Charlie Munger dizia que era este o segredo.', c: '**Não precisas de ser a mais talentosa. Precisas de continuar.**'}],
    ['dialogo', {foto: 'secretaria-pb', fy: 35, a: '2. Faz o que os outros adiam.', b: 'Prepara-te, atualiza-te, aparece a horas.', c: '**Parece pouco. É o que separa as duas das 98.**'}],
    ['caixa', {foto: 'maos-caderno', esc: 45, a: '3. Aceita o risco de perder.', b: 'Fome\nCoragem\nE vontade de ficar mesmo quando corre mal', c: 'A obsessão ganha ao talento. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~competir com toda a gente~~ → **ser das duas que ficam**'}],
    ['dialogo', {foto: 'correr-parque', fy: 30, a: 'Escolhe uma coisa', b: 'e compromete-te com ela durante 30 dias.', c: '**Diz-me nos comentários qual é.** Daqui a um mês pergunto-te.'}],
    CTA('rosa')
  ]
},
{
  id: 'p05-enganada', nome: '05 · Quantas coisas deixaste por fazer?', tay: '"Quantas coisas você deixou de viver" (legenda de cinema)',
  legenda: 'Há certezas sobre nós que nunca pusemos à prova. Só as repetimos.\n\nQual foi a última que deixaste cair?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'livraria', fy: 30, a: 'Quantas coisas deixaste de fazer\npor causa de uma certeza?'}],
    ['liso', {fundo: 'castanho', a: '**Não foi falta de tempo. Nem de dinheiro.**', b: 'Foi uma frase que repetes sobre ti há anos. ->'}],
    ['frase', {foto: 'rua-hora-azul', fy: 50, esc: 20, a: '«Não tenho **talento** para isto.»'}],
    ['frase', {foto: 'comboio-noite', fy: 50, esc: 20, a: '«Já é **tarde** para começar.»'}],
    ['liso', {fundo: 'rosa', a: '**E se estiveres enganada?**', c: 'Estar enganada sobre ti é a melhor notícia que podes ter: quer dizer que há mais caminhos. ->'}],
    ['dialogo', {foto: 'maos-escrever', fy: 45, a: '1. Escreve a frase.', b: 'Aquela que te trava sempre que pensas em começar.', c: '**No papel, perde metade da força.**'}],
    ['dialogo', {foto: 'eletrico-chuva', fy: 50, a: '2. Procura uma prova do contrário.', b: 'Alguém que começou mais tarde, com menos, sem jeito nenhum.', c: '**Há sempre uma.**'}],
    ['dialogo', {foto: 'janela-chuva', fy: 50, a: '3. Dá-te licença para mudar de ideias.', b: 'Pergunta, experimenta, erra.', c: '**Crescer é isto.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~«isto não é para mim»~~ → **«ainda não experimentei»**'}],
    ['dialogo', {foto: 'poltrona-noite', fy: 50, a: 'Escreve nos comentários', b: 'a certeza que vais pôr à prova este mês.', c: '**Há um mundo inteiro do outro lado dela.**'}],
    CTA('castanho')
  ]
},
{
  id: 'p06-colapso', nome: '06 · Quase toda a gente está a olhar para baixo', tay: 'Estamos vivendo um colapso bizarro',
  legenda: 'Reparei nisto numa passadeira e nunca mais deixei de ver.\n\nQuando foi a última vez que saíste sem o telemóvel?' + LEG,
  rever: ['O slide 3 conta uma cena tua (o jantar de família): ajusta-a se não se passou assim.'],
  slides: [
    ['capa', {foto: 'passadeira-multidao', fy: 30, a: 'Olha à tua volta na rua.\nQuase toda a gente está a olhar para baixo.'}],
    ['liso', {fundo: 'branco', a: '**Não é cansaço. Nem é falta de jeito.**', b: 'É a nossa atenção a ser levada, aos bocadinhos, todos os dias. ->'}],
    ['dialogo', {foto: 'telemovel-cama', fy: 60, a: 'Dei por mim num jantar de família', b: 'a responder a mensagens enquanto a minha mãe contava uma história.', c: '**Não me lembro do fim da história.**'}],
    ['liso', {fundo: 'castanho', a: '**Não somos todas distraídas por natureza.**', c: 'As apps são feitas para nos prender. E a memória paga a conta: datas, nomes, conversas, tudo passou para o ecrã. ->'}],
    ['dialogo', {foto: 'rua-eletrico', fy: 40, a: '1. Escolhe um momento para estar presente.', b: 'O café da manhã, o caminho para casa, o jantar.', c: '**Sem filmar. Sem responder.**'}],
    ['dialogo', {foto: 'maos-caderno', fy: 50, a: '2. Escreve tu.', b: 'Uma mensagem, um bilhete, uma legenda. Sem pedir ajuda a ninguém, nem à IA.', c: '**A tua cabeça precisa de treino.**'}],
    ['dialogo', {foto: 'sofa-domingo', fy: 40, a: '3. Deixa a mão descansar.', b: 'Quando ela for sozinha ao bolso, repara.', c: '**Só reparar já muda muito.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~publicar a vida~~ → **viver a vida**'}],
    ['frase', {foto: 'campo-dourado', fy: 50, esc: 20, a: 'O feed fica.\n**A vida acaba.**'}],
    ['dialogo', {foto: 'quarto-manha', fy: 50, a: 'Hoje, uma hora sem telemóvel.', b: 'Depois vem contar-me o que reparaste.', c: '**Aposto que foi alguma coisa bonita.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p07-talento', nome: '07 · O sonho ou o ordenado', tay: 'Negar seu talento é negar à Deus',
  legenda: 'Ensinaram-nos a escolher entre o que gostamos e o que paga as contas. Eu acho que dá para juntar os dois.\n\nQue talento andas a guardar na gaveta?' + LEG,
  rever: ['O slide 3 é uma confissão tua (esconder o lado criativo). Confirma que é verdade ou troca pela tua história.'],
  slides: [
    ['capa', {foto: 'correr-parque', fy: 30, a: 'Disseram-te que tinhas de escolher:\nou o sonho, ou o ordenado.'}],
    ['liso', {fundo: 'castanho', a: '**Não é ser realista. Nem ser responsável.**', b: 'É deitar fora a coisa mais valiosa que tens. ->'}],
    ['dialogo', {foto: 'secretaria-pb', fy: 35, a: 'Durante anos escondi o meu lado criativo.', b: 'Achava que me fazia parecer menos séria, menos profissional.', c: '**Guardei-o na gaveta para parecer competente.**'}],
    ['liso', {fundo: 'rosa', a: '**Esse talento não te foi dado por acaso.**', c: 'É uma gota de Deus que te confiaram. E costuma ser a primeira coisa que largamos. ->'}],
    ['dialogo', {foto: 'pintar', fy: 40, a: '1. Tira-o da gaveta.', b: 'Pinta, escreve, fotografa, desenha. Mesmo que ninguém veja.', c: '**Primeiro para ti.**'}],
    ['dialogo', {foto: 'livraria', fy: 30, a: '2. Junta-o ao teu trabalho.', b: 'Quando pus a criatividade ao lado da estratégia, comecei a ver o que antes me escapava.', c: '**E ganhei mais, não menos.**'}],
    ['dialogo', {foto: 'escadas-pb', fy: 50, a: '3. Põe alma em tudo o que fazes.', b: 'No post, na aula, na proposta ao cliente.', c: '**É isso que as pessoas sentem.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~uma vida segura e sem alma~~ → **uma vida com alma, e que paga as contas**'}],
    ['dialogo', {foto: 'maos-caderno', fy: 50, a: 'Diz-me nos comentários', b: 'que talento andas a esconder.', c: '**Às vezes, dizê-lo em voz alta é o primeiro passo.** 🤍'}],
    CTA('rosa')
  ]
},
{
  id: 'p08-desejo', nome: '08 · Em 1984, uma marca apostou num miúdo', tay: 'F*D@-se se o seu produto é bom',
  legenda: 'Ninguém compra só o produto. Compra o que ele diz sobre si.\n\nQue marca compras pelo que ela representa?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'fato', fy: 20, a: 'Em 1984, uma marca apostou\nnum miúdo que ainda não tinha ganho nada.'}],
    ['liso', {fundo: 'castanho', a: '**Não foi pela qualidade. Nem pelo preço.**', b: 'Foi pelo que ele podia vir a representar. ->'}],
    ['dialogo', {foto: 'mercado', fy: 40, a: 'O miúdo era Michael Jordan.', b: 'A marca era a Nike. E a sapatilha, as Air Jordan.', c: '**Hoje há modelos iguais a metade do preço. E ninguém quer saber.**'}],
    ['caixa', {foto: 'biblioteca-noite', esc: 50, a: 'Compram o que ele representa:', b: 'vitória\nambição\nestatuto', c: 'A sapatilha é só o caminho até lá. ->'}],
    ['dialogo', {foto: 'maos-escrever', fy: 45, a: '1. Pergunta o que o teu produto diz sobre quem o compra.', c: '**Não o que faz. O que diz.**'}],
    ['dialogo', {foto: 'secretaria-noite', fy: 50, a: '2. Escolhe um significado e repete-o.', b: 'Em cada post, em cada foto, em cada palavra da tua marca.', c: '**O desejo nasce da repetição.**'}],
    ['dialogo', {foto: 'tweed', fy: 20, a: '3. Mostra quem já vive esse significado.', b: 'A Nike tinha o Jordan. Tu tens os teus clientes.', c: '**Mostra-os.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~um produto bom~~ → **um produto desejado**'}],
    ['dialogo', {foto: 'chiado', fy: 25, a: 'Escreve nos comentários', b: 'a palavra que queres que as pessoas sintam quando compram de ti.', c: '**Uma só.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p09-falhar', nome: '09 · Milhares de pessoas a mostrar o que correu mal', tay: 'Fracassar é um alívio',
  legenda: 'Mostrar o que correu mal também aproxima. Às vezes mais do que mostrar o que correu bem.\n\nO que é que não correu como querias este ano?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'alfama-tarde', fy: 25, a: 'Este ano vi milhares de pessoas\na mostrar o que correu mal.'}],
    ['liso', {fundo: 'branco', a: '**Não é drama. Nem é fraqueza.**', b: 'É alívio: afinal, não fomos só nós. ->'}],
    ['dialogo', {foto: 'poltrona-noite', fy: 50, a: 'Metas falhadas, planos que não saíram do papel, meses maus.', b: 'O Instagram das vidas perfeitas encheu-se de desabafos.', c: '**E muitos desses posts chegaram mais longe do que os das conquistas.**'}],
    ['liso', {fundo: 'castanho', a: '**Cada vez que uma moda cresce, nasce o contrário dela.**', c: 'Primeiro, a vida perfeita. Agora, a vida real. E há público para as duas. ->'}],
    ['dialogo', {foto: 'janela-chuva', fy: 50, a: '1. Mostra o que correu mal.', b: 'Com o que aprendeste, não só com a queixa.', c: '**É isso que cria ligação.**'}],
    ['dialogo', {foto: 'cafe-pb', fy: 40, a: '2. Procura onde ninguém está a olhar.', b: 'As boas oportunidades raramente estão onde toda a gente já está.', c: '**Menos disputa, mais espaço para ti.**'}],
    ['dialogo', {foto: 'esplanada-riso', fy: 30, a: '3. Fala para quem quer uma vida leve e verdadeira.', b: 'Se é esse o teu público,', c: '**esta tendência joga a teu favor.**'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~uma vida perfeita que ninguém sente~~ → **uma vida real que as pessoas reconhecem**'}],
    ['dialogo', {foto: 'quarto-gravar', fy: 40, a: 'Esta semana, publica uma coisa que correu mal', b: 'e o que aprendeste com ela.', c: '**Depois conta-me nos comentários como reagiram.**'}],
    CTA('rosa')
  ]
},
{
  id: 'p10-metas', nome: '10 · Janeiro: «este ano vou faturar o dobro»', tay: 'Todo ano eu vejo empresários cometendo o mesmo erro',
  legenda: 'Meta sem caminho é só um desejo bonito.\n\nJá tens o próximo ano feito em números, mês a mês?' + LEG,
  rever: [],
  slides: [
    ['capa', {foto: 'tweed', fy: 20, a: 'Janeiro: «este ano vou faturar o dobro.»\nDezembro: o mesmo de sempre.'}],
    ['liso', {fundo: 'castanho', a: '**Não é falta de vontade. Nem de trabalho.**', b: 'É a forma como a meta foi feita. ->'}],
    ['dialogo', {foto: 'maos-planear', fy: 50, a: 'Pegas no que faturaste este ano', b: 'e somas-lhe uma percentagem que parece bonita.', c: '**E depois ninguém sabe como lá chegar.**'}],
    ['liso', {fundo: 'rosa', a: '**O número é o menos importante.**', c: 'O que importa é o caminho até ele, contado passo a passo. E os anúncios estão cada vez mais caros. ->'}],
    ['caixa', {foto: 'computador', esc: 50, a: '1. Faz as contas ao contrário.', b: 'Quanto queres faturar por mês?\nQuantos clientes é isso?\nQuantas conversas precisas para os fechar?', c: 'Responde com números. ->'}],
    ['caixa', {foto: 'secretaria-pb', esc: 45, a: '2. Divide por origem.', b: 'Quanto vem de quem já te conhece\nQuanto vem de lançamentos\nQuanto vem de conteúdo novo', c: 'Cada parte tem o seu plano. ->'}],
    ['caixa', {foto: 'tripe-sala', esc: 50, a: '3. Dá um dono a cada número.', b: 'Quem trata de cada etapa\nQue número acompanhas todas as semanas\nO que fazes nos meses fracos', c: 'Os meses fracos também se planeiam. ->'}],
    ['liso', {fundo: 'vermelho', a: 'O que muda:', b: '~~uma meta bonita em janeiro~~ → **um plano que chega a dezembro**'}],
    ['dialogo', {foto: 'secretaria-noite', fy: 50, a: 'Antes do fim do ano, responde a isto:', b: 'quantos clientes precisas por mês?', c: '**Escreve o número nos comentários.** É por aí que se começa.'}],
    CTA('rosa')
  ]
}
];
window.PRONTOS.forEach(p => { p.grupo = p.grupo || 'Modelados da Tay'; });
})();

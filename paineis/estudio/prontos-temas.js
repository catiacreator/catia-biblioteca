/* Temas para comentar (painel «Temas para comentar»): 19 carrosséis nos estilos da Tay e da Bárbara,
   todos afinados ao perfil da Cátia para a grelha ficar harmoniosa:
   - só a paleta do Estúdio (castanho, vermelho, bordô, creme, rosa, amarelo-manteiga);
   - só fotos da Cátia (cabelo pelos ombros), sem fotos escondidas;
   - os mesmos 3 últimos slides em todos (CLUBE, seguir a Cátia Creator, MENTORIA);
   - português que serve no Brasil e em Portugal (telefone, tela, «Comenta»).
   A Geração Z já está em prontos-ecras.js e não se repete aqui. */
(function () {
/* Três fechos diferentes, sempre pela mesma ordem: CLUBE → seguir → MENTORIA. */
const CTAS = [
  ['cta', {fundo: 'rosa', a: 'Quer todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tem acesso a tudo (até 26/12).'}],
  ['centro', {foto: 'tweed', fy: 30, esc: 60, a: 'Segue a Cátia Creator', b: 'Todos os dias, um tema para pensar e comentar.\n@catiacreator'}],
  ['cta', {fundo: 'creme', a: 'Quer o meu acompanhamento para crescer no Instagram?', b: 'MENTORIA', c: 'e recebe os detalhes por mensagem.'}]
];
const FIM = '\n\nSegue a Cátia Creator para mais temas como este.\n\nComenta CLUBE e tem acesso a todos os meus cursos e skills pelo preço de um. Se quiser o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
const CONF = 'Confirma os números na fonte antes de publicar (estão no painel «Temas para comentar»).';

const GA = 'Temas · Tay · capa com foto', GB = 'Temas · Tay · cinema', GC = 'Temas · Tay · carta', GD = 'Temas · Tay · revista', GE = 'Temas · Bárbara · tese e moral';

(window.PRONTOS = window.PRONTOS || []).push(

/* ---------- TAY A · capa com foto + sequência (capa → liso → diálogo → prova → viragem → frase → CTA) ---------- */
{
  criador: 'Tay', id: 'ta1-harvard-felicidade', grupo: GA,
  grupoInfo: 'O estilo principal da Tay: capa com a tua foto e título amarelo-manteiga, depois liso → diálogo → prova → viragem → foto com uma frase → palavra-chave. Cerca de metade dos slides com foto.',
  nome: 'TA1 · Harvard estudou a felicidade durante 85 anos', origem: 'Temas para comentar · estudo de Harvard',
  legenda: 'Harvard acompanhou pessoas durante 85 anos para descobrir o que traz felicidade. Não foi dinheiro nem sucesso.\n\nPara quem você vai ligar hoje?' + FIM,
  rever: ['O estudo começou só com homens americanos em 1938. Se alguém comentar isso, tem razão.'],
  slides: [
    ['capa', {foto: 'campo-retrato', esc: 45, fy: 30, a: 'Harvard estudou a felicidade durante 85 anos.', b: 'A resposta não foi dinheiro.'}],
    ['liso', {fundo: 'castanho', a: 'Começou em 1938. Acompanhou pessoas da juventude até aos 90 anos.', b: 'Para responder a uma pergunta: o que faz uma vida boa? ->'}],
    ['dialogo', {foto: 'livraria', esc: 45, fy: 40, a: 'Não foi o dinheiro.', c: 'Não foi a fama.\nNão foi o sucesso no trabalho.'}],
    ['prova', {fundo: 'creme', foto: 'biblioteca-classica', fy: 35, a: 'Quem estava satisfeito com as relações aos 50…', b: '…estava mais saudável aos 80. E isso previa a saúde melhor que o colesterol.'}],
    ['liso', {fundo: 'vermelho', a: 'A viragem:', b: '**A solidão fazia o contrário: pior saúde, pior memória, vida mais curta.** ->'}],
    ['dialogo', {foto: 'sofa-riso', fy: 40, a: 'Eu já cancelei jantar com amiga porque «tinha de gravar».', c: '**Sucesso sem ninguém para dividir é só cansaço.**'}],
    ['frase', {foto: 'eletrico-chuva', esc: 55, fy: 50, a: 'Liga hoje para alguém de quem gosta.\n**Não manda mensagem. Liga.**'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'ta2-ia-vaza', grupo: GA,
  nome: 'TA2 · O que você escreve na IA pode não ficar só entre vocês', origem: 'Temas para comentar · notícia de 10/12/2026',
  legenda: 'Metade das plataformas de IA gratuitas analisadas enviava o título das conversas para empresas de rastreio.\n\nA IA é uma ótima assistente. Mas não é o seu diário.' + FIM,
  rever: [CONF, 'Slide 4: pus a tua foto «secretaria cima». Há uma imagem gerada para este slide no teu Canva (portátil com conversa de IA, luz quente): https://www.canva.com/M/MAHdpH0JsrM — descarrega-a e carrega-a na biblioteca se a preferires.'],
  slides: [
    ['capa', {foto: 'computador', fy: 30, a: 'O que você escreve na IA pode não ficar só entre vocês.'}],
    ['liso', {fundo: 'castanho', a: 'Pesquisadores dos EUA analisaram 42 sites gratuitos de chat com IA.', b: 'O resultado saiu esta semana. ->'}],
    ['dialogo', {foto: 'telemovel-cama', fy: 45, a: '21 mandavam o título das conversas para empresas de rastreio.', c: '**E 9 enviavam o texto completo, palavra por palavra.**'}],
    ['prova', {fundo: 'creme', foto: 'secretaria-cima', fy: 40, a: 'Universidade Stony Brook, 10 de dezembro de 2026', b: 'Saúde, dinheiro, problemas de casal, dados de clientes. Tudo o que as pessoas escrevem.'}],
    ['liso', {fundo: 'vermelho', a: 'O problema não é a IA.', b: '**É usar o primeiro site grátis que aparece.** ->'}],
    ['caixa', {foto: 'secretaria-noite', esc: 45, a: 'As minhas 3 regras:', b: 'só ferramentas de empresas conhecidas\nnunca nome completo, documentos ou senhas\nnunca dados de clientes', c: 'Guarda este post.'}],
    ['frase', {foto: 'maos-caderno', esc: 55, fy: 50, a: 'A IA é uma ótima assistente.\n**Mas não é o seu diário.**'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'ta3-chatgpt-cerebro', grupo: GA,
  nome: 'TA3 · O MIT mediu o cérebro de quem escreve com o ChatGPT', origem: 'Temas para comentar · estudo do MIT (2025)',
  legenda: 'Usar IA não deixa ninguém menos inteligente. Usar no lugar de pensar, talvez.\n\nVocê escreve primeiro ou pede logo à IA?' + FIM,
  rever: [CONF, 'O estudo é um preprint com 54 pessoas: diz «um estudo pequeno» se te perguntarem.'],
  slides: [
    ['capa', {foto: 'tweed', esc: 45, fy: 25, a: 'O MIT mediu o cérebro de quem escreve com o ChatGPT.', b: 'Eu uso IA todos os dias. Isto mudou a forma como uso.'}],
    ['liso', {fundo: 'castanho', a: 'Dividiram as pessoas em 3 grupos: só com a cabeça, com o Google e com o ChatGPT.', b: 'E mediram o cérebro enquanto escreviam. ->'}],
    ['dialogo', {foto: 'maos-escrever', esc: 45, fy: 40, a: 'Quem usou o ChatGPT teve a ligação cerebral mais fraca.', c: '**Minutos depois, a maioria não lembrava de uma frase do próprio texto.**'}],
    ['citacao', {fundo: 'vermelho', a: 'Escreveu. Mas não pensou.', b: 'O resumo do estudo numa linha'}],
    ['liso', {fundo: 'creme', a: 'Não é a IA que faz mal.', b: '**É entregar para ela a parte de pensar.** ->'}],
    ['dialogo', {foto: 'secretaria-cima', fy: 40, a: 'A minha regra:', c: 'a ideia é minha, o rascunho é meu.\n**A IA só entra para melhorar.**'}],
    ['frase', {foto: 'biblioteca-noite', esc: 55, fy: 50, a: 'A IA devia ser o seu segundo cérebro.\n**Não o primeiro.**'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'ta4-internet-morta', grupo: GA,
  nome: 'TA4 · Metade da internet já não foi escrita por pessoas', origem: 'Temas para comentar · estudos de 2025',
  legenda: 'Metade dos artigos novos na internet já é escrita por IA. É por isso que o seu conteúdo precisa ter a sua cara.\n\nVocê percebe quando um texto foi feito por IA?' + FIM,
  rever: [CONF],
  slides: [
    ['capa', {foto: 'espelho', fy: 30, a: 'Metade da internet já não foi escrita por pessoas.'}],
    ['liso', {fundo: 'castanho', a: 'Um estudo analisou 65 mil artigos publicados desde 2020.', b: 'No fim de 2024, a IA passou os humanos. ->'}],
    ['dialogo', {foto: 'janela-chuva', fy: 45, a: 'E mais de metade do tráfego da internet já vem de robôs.', c: '**Tem quem chame isso de «internet morta»: robôs que escrevem para robôs.**'}],
    ['prova', {fundo: 'creme', foto: 'print-tempo-ecra', fy: 0, a: 'Quanto tempo você passa a ler coisas que ninguém escreveu?', b: 'Copia, cola, publica. Tudo soa igual.'}],
    ['liso', {fundo: 'vermelho', a: 'A viragem:', b: '**Quando tudo soa igual, quem tem cara e história ganha.** ->'}],
    ['dialogo', {foto: 'tripe-gravar', fy: 40, a: 'A sua cara. A sua voz. A sua história.', c: '**Isso a IA não copia.**'}],
    ['frase', {foto: 'canto-gravacao', esc: 55, fy: 50, a: 'Usa a IA para trabalhar.\n**Nunca para desaparecer.**'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'ta5-maes-esgotadas', grupo: GA,
  nome: 'TA5 · 93% das mães dizem estar esgotadas', origem: 'Temas para comentar · pesquisas de 2026',
  legenda: '93% das mães dizem já ter sentido burnout. Não é falta de organização, é carga demais para uma pessoa só.\n\nEnvia a quem divide a casa com você.' + FIM,
  rever: [CONF, 'É uma pesquisa de empresas (Peanut e Nuna), não um estudo científico: diz «uma pesquisa».'],
  slides: [
    ['capa', {foto: 'quarto-manha', esc: 45, fy: 30, a: '93% das mães dizem estar esgotadas.', b: 'E não é falta de organização.'}],
    ['liso', {fundo: 'castanho', a: 'Uma pesquisa de 2026 com 4 mil mães nos EUA e no Reino Unido.', b: '58% sentem isso muitas vezes ou quase sempre. ->'}],
    ['dialogo', {foto: 'maos-planear', esc: 45, fy: 40, a: '47% reduziram, pausaram ou largaram a carreira depois dos filhos.', c: '**Quase metade.**'}],
    ['notas', {fundo: 'branco', a: 'A vacina. O presente da festa. A lista do mercado. A reunião da escola.', b: 'Quem lembra destas coisas na sua casa?', c: 'Eu\nDividimos\nOutra pessoa'}],
    ['liso', {fundo: 'vermelho', a: 'O mais pesado não são as tarefas.', b: '**É a lista que nunca sai da cabeça.** ->'}],
    ['dialogo', {foto: 'cafe-manha', esc: 45, fy: 40, a: 'A minha mãe fazia tudo e ainda pedia desculpa por estar cansada.', c: '**A gente cresceu achando isso normal. Não é.**'}],
    ['frase', {foto: 'sofa-domingo', esc: 55, fy: 50, a: 'Envia para quem divide a casa com você.\n**Sem dizer nada. Só envia.**'}],
    ...CTAS
  ]
},

/* ---------- TAY B · cinema (legenda de filme que continua de slide em slide) ---------- */
{
  criador: 'Tay', id: 'tb1-solidao', grupo: GB,
  grupoInfo: 'Legenda de cinema da Tay: uma frase que continua de slide em slide, em itálico amarelo, sobre fotos tuas de luz quente. Capa e fecho iguais aos teus.',
  nome: 'TB1 · Nunca estivemos tão ligados e tão sozinhos', origem: 'Temas para comentar · OMS (2025) e alerta dos EUA (2023)',
  legenda: 'A solidão faz tão mal à saúde como fumar 15 cigarros por dia.\n\nEnvia a alguém de quem tem saudade.' + FIM,
  rever: [CONF],
  slides: [
    ['capa', {foto: 'poltrona-noite', fy: 35, a: 'Nunca estivemos tão ligados.\nE tão sozinhos.'}],
    ['cinema', {foto: 'telemovel-cafe', fy: 50, esc: 65, a: 'Em 2025, a OMS disse que 1 em cada 6 pessoas'}],
    ['cinema', {foto: 'janela-chuva', fy: 50, esc: 10, a: 'se sente sozinha.'}],
    ['cinema', {foto: 'telemovel-cama', fy: 50, esc: 10, a: 'Temos centenas de seguidores'}],
    ['cinema', {foto: 'rua-hora-azul', fy: 50, esc: 65, a: 'e ninguém para quem ligar às 2 da manhã.'}],
    ['citacao', {fundo: 'vermelho', a: 'A solidão faz tão mal como fumar 15 cigarros por dia.', b: 'Alerta oficial do principal médico dos EUA, 2023'}],
    ['cinema', {foto: 'nata-balcao', fy: 50, esc: 65, a: 'Ver os stories de alguém não é estar com essa pessoa.'}],
    ['cinema', {foto: 'cafe-pb', fy: 50, esc: 10, a: 'Um café ao vivo por semana. Sem telefone na mesa.'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'tb2-segunda-tela', grupo: GB,
  nome: 'TB2 · Já ninguém vê um filme sem o telefone na mão', origem: 'Temas para comentar · revista n+1 (2024)',
  legenda: 'As séries já são escritas para quem está de olho no telefone. Pensa nisso.\n\nQual foi o último filme que você viu do começo ao fim?' + FIM,
  rever: ['É um relato de roteiristas numa revista, não um estudo: mantém «roteiristas contaram».'],
  slides: [
    ['capa', {foto: 'sofa-domingo', esc: 45, fy: 30, a: 'Já ninguém vê um filme sem o telefone na mão.'}],
    ['filme', {foto: 'telemovel-cama', foto2: 'poltrona-noite', fy: 50, fy2: 50, a: 'Você vê uma série.', b: 'E pega no telefone.'}],
    ['filme', {foto: 'secretaria-noite', foto2: 'janela-chuva', fy: 50, fy2: 50, a: 'É tão comum que as plataformas', b: 'já escrevem a contar com isso.'}],
    ['liso', {fundo: 'castanho', a: 'Roteiristas contaram que pedem personagens a dizer em voz alta o que fazem.', b: 'Para quem está de olho no telefone.'}],
    ['filme', {foto: 'biblioteca-noite', foto2: 'cafe-pb', fy: 50, fy2: 50, a: 'A gente já não vê filmes.', b: 'Ouve filmes enquanto rola o feed.'}],
    ['cinema', {foto: 'rua-hora-azul', fy: 50, esc: 65, a: 'Presente no corpo. Ausente na cabeça.'}],
    ['frase', {foto: 'quarto-manha', esc: 55, fy: 50, a: 'Um filme por semana com o telefone noutro lugar da casa.\n**Experimenta.**'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'tb3-millennials', grupo: GB,
  nome: 'TB3 · Fomos a última geração a crescer sem tela no bolso', origem: 'Temas para comentar · opinião + estudo norueguês (2018)',
  legenda: 'Fomos a última geração a crescer sem tela no bolso. E a primeira a viciar nela já adulta.\n\nQual é a sua «última vez» preferida?' + FIM,
  rever: ['É sobretudo opinião. O único dado é o estudo norueguês (pico do QI por volta da geração de 1975).'],
  slides: [
    ['capa', {foto: 'alfama-tarde', esc: 45, fy: 30, a: 'Fomos a última geração a crescer sem tela no bolso.'}],
    ['cinema', {foto: 'rua-eletrico', fy: 50, esc: 65, a: 'A última a saber de cor o telefone dos amigos.'}],
    ['cinema', {foto: 'cafe-manha', fy: 50, esc: 65, a: 'A última a sentir tédio de verdade'}],
    ['cinema', {foto: 'campo-dourado', fy: 50, esc: 65, a: 'e a inventar alguma coisa com isso.'}],
    ['cinema', {foto: 'eletrico-chuva', fy: 50, esc: 10, a: 'A última a marcar um encontro e aparecer.'}],
    ['liso', {fundo: 'castanho', a: 'Na Noruega, os testes de raciocínio subiram até à geração de 1975.', b: 'Depois começaram a descer.'}],
    ['cinema', {foto: 'telemovel-cama', fy: 50, esc: 10, a: 'E a primeira a viciar na tela já adulta.'}],
    ['frase', {foto: 'flores-mercado', esc: 55, fy: 50, a: 'Qual é a sua «última vez» preferida?\n**Escreve nos comentários.**'}],
    ...CTAS
  ]
},

/* ---------- TAY C · carta (capa centrada → notas com escolha → lista → frase serifada) ---------- */
{
  criador: 'Tay', id: 'tc1-harvard-redes', grupo: GC,
  grupoInfo: 'Estilo carta da Tay: capa com título ao centro, notas com frase marcada e opções, lista de bolinhas e frase serifada no fim. Fundos claros para equilibrar a grelha com os slides escuros.',
  nome: 'TC1 · Menos 36 minutos de redes por dia e a cabeça muda', origem: 'Temas para comentar · pesquisa de Harvard (2026)',
  legenda: 'Não precisa de apagar as redes. Usar menos já muda o humor e o sono.\n\nTopa o desafio de 7 dias?' + FIM,
  rever: [CONF, 'Só encontrei esta pesquisa citada na revista Inc.: confirma no artigo original.'],
  slides: [
    ['centro', {foto: 'telemovel-cafe', fy: 40, esc: 60, a: 'Não precisa de apagar o Instagram.', b: 'Harvard tem uma ideia melhor.'}],
    ['notas', {fundo: 'branco', a: 'Quanto tempo de redes o seu telefone mostrou esta semana?', b: 'Por dia, mais ou menos:', c: 'Menos de 1 hora\nEntre 1 e 3 horas\nNem quero ver'}],
    ['prova', {fundo: 'creme', foto: 'print-tempo-ecra', fy: 0, a: '373 pessoas passaram de 1h24 para 48 minutos de redes por dia.', b: 'Resultado: melhor humor, menos ansiedade e melhor sono.'}],
    ['lista', {fundo: 'branco', a: 'Tira as redes da primeira tela do telefone.\nDesliga as notificações de gostos.\nTelefone fora do quarto.\nCompra um despertador.', b: 'Testa durante 7 dias.'}],
    ['marca', {fundo: 'creme', a: '**O problema nunca foi a rede.** É abrir sem decidir abrir.'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'tc2-formula-sono', grupo: GC,
  nome: 'TC2 · 7 horas de sono, 42 minutos de movimento', origem: 'Temas para comentar · dados do Reino Unido + Harvard (2026)',
  legenda: '7 horas de sono, 42 minutos de movimento e comida de verdade. Parece óbvio. Quase ninguém faz.\n\nQual é o seu ponto fraco?' + FIM,
  rever: [CONF],
  slides: [
    ['centro', {foto: 'quarto-manha', fy: 40, esc: 60, a: '7 horas de sono.\n42 minutos de movimento.', b: 'A fórmula que quase ninguém cumpre.'}],
    ['notas', {fundo: 'branco', a: 'Dormir pouco virou medalha de quem não sabe parar.', b: 'Quantas horas dormiu esta noite?', c: 'Menos de 6\nEntre 6 e 7\nMais de 7'}],
    ['lista', {fundo: 'branco', a: 'Pelo menos 7,2 horas de sono.\n42 minutos de movimento por dia: caminhar conta.\nComida de verdade na maior parte das refeições.', b: 'A mistura que um estudo com milhares de britânicos ligou a viver mais.'}],
    ['citacao', {fundo: 'vermelho', a: 'Os números parecem mais exatos do que realmente são.', b: 'I-Min Lee, professora de Harvard, sobre o estudo'}],
    ['notas', {fundo: 'branco', a: 'Não é preciso contar minutos. A direção é que importa.', b: 'Qual é o seu ponto fraco?', c: 'Sono\nMovimento\nComida'}],
    ['marca', {fundo: 'creme', a: '**O sono é a primeira coisa que a gente corta** e a última que devia cortar.'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'tc3-ninguem-le', grupo: GC,
  nome: 'TC3 · Só 1 em cada 3 crianças gosta de ler', origem: 'Temas para comentar · National Literacy Trust (2025)',
  legenda: 'As crianças nunca gostaram tão pouco de ler. E os adultos também não estão melhor.\n\nQual foi o último livro que você terminou?' + FIM,
  rever: [CONF],
  slides: [
    ['centro', {foto: 'livraria', fy: 40, esc: 60, a: 'Só 1 em cada 3 crianças diz que gosta de ler.', b: 'O valor mais baixo em 20 anos.'}],
    ['notas', {fundo: 'branco', a: 'As crianças não leem porque não veem os adultos a ler.', b: 'Na sua casa, quem lê mais?', c: 'Eu\nAs crianças\nNinguém, sejamos honestos'}],
    ['dialogo', {foto: 'biblioteca-classica', esc: 45, fy: 40, a: 'Não é falta de livros.', c: '**É que o livro compete com a tela. E perde.**'}],
    ['lista', {fundo: 'branco', a: 'Ler treina a atenção.\nA memória.\nO vocabulário.\nA empatia.', b: 'É o treino mais completo que existe.'}],
    ['marca', {fundo: 'creme', a: '**10 páginas por noite** são 12 livros por ano.'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'tc4-peixinho', grupo: GC,
  nome: 'TC4 · A nossa atenção não é a de um peixinho dourado', origem: 'Temas para comentar · Gloria Mark, «Attention Span» (2023)',
  legenda: 'O mito dos 8 segundos não tem estudo nenhum por trás. Mas a realidade não é muito melhor.\n\nQuantos minutos consegue ficar numa tarefa sem mudar de tela?' + FIM,
  rever: [CONF],
  slides: [
    ['centro', {foto: 'secretaria-pb', fy: 40, esc: 60, a: '«Temos menos atenção que um peixinho dourado.»', b: 'Você já ouviu isso. É mentira.'}],
    ['notas', {fundo: 'branco', a: 'Os famosos 8 segundos vêm de um relatório de marketing de 2015.', b: 'Que estudo estava por trás?', c: 'Um estudo de neurociência\nUm site sem estudo nenhum'}],
    ['dialogo', {foto: 'computador', fy: 40, a: 'O dado real é pior.', c: 'Em 2004, ficávamos 2 minutos e meio numa tela antes de mudar.\n**Hoje, cerca de 47 segundos.**'}],
    ['lista', {fundo: 'branco', a: 'Uma coisa de cada vez durante 25 minutos.\nTelefone noutro lugar da casa.\nUma aba aberta, não dez.', b: 'O que se treina também se destreina.'}],
    ['marca', {fundo: 'creme', a: '**A atenção não se perdeu.** A gente treinou o contrário.'}],
    ...CTAS
  ]
},

/* ---------- TAY D · revista (formato notícia, letra serifada, caixa rosa) ---------- */
{
  criador: 'Tay', id: 'td1-herpes-alzheimer', grupo: GD,
  grupoInfo: 'Formato revista da Tay: título serifado de notícia, texto curto e caixa rosa com o que importa. Foi o que lhe deu mais comentários. Bom para estudos de saúde.',
  nome: 'TD1 · O vírus da herpes labial ligado ao Alzheimer', origem: 'Temas para comentar · análise liderada pela USC (nov. 2026)',
  legenda: 'Um vírus que a maioria dos adultos tem pode estar ligado ao Alzheimer. Ligado não é causa, mas vale a pena saber.\n\nVocê sabia desta ligação?' + FIM,
  rever: [CONF, 'Deixa claro que é uma associação, não uma causa.'],
  slides: [
    ['capa', {foto: 'selfie', fy: 30, a: 'Um vírus que quase todo mundo tem foi ligado ao Alzheimer.'}],
    ['revista', {fundo: 'creme', foto: 'biblioteca-noite', fy: 50, a: '48% mais chance.', b: 'Uma análise de 11 estudos encontrou mais demência em quem tem o vírus da herpes labial.', c: 'A maioria dos adultos tem este vírus.'}],
    ['revista', {fundo: 'creme', a: 'Ligado não quer dizer causa.', b: 'Quer dizer que aparecem juntos mais vezes do que o acaso explica.', c: 'Ainda não se sabe se tratar o vírus protege o cérebro.'}],
    ['dialogo', {foto: 'maos-caderno', esc: 45, fy: 40, a: 'O vírus fica escondido no corpo a vida toda.', c: '**E pode acordar com stress e imunidade baixa.**'}],
    ['revista', {fundo: 'rosa', a: 'O que já protege o cérebro', b: 'Dormir bem. Mexer o corpo. Cuidar dos dentes. Ter gente por perto.', c: 'Sem pânico. Com informação.'}],
    ['frase', {foto: 'alfama-tarde', esc: 55, fy: 50, a: 'Envia a quem tem sempre «aquela ferida» na boca.'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'td2-menopausa', grupo: GD,
  nome: 'TD2 · Na menopausa, nem toda a dieta saudável funciona', origem: 'Temas para comentar · Harvard Gazette (ago. 2026)',
  legenda: 'Harvard comparou 11 dietas em 38 mil mulheres. Na menopausa, só duas se destacaram para o peso.\n\nEnvia a uma mulher de 40+ de quem gosta.' + FIM,
  rever: [CONF, 'Acrescenta na legenda: fala com o seu médico antes de mudar a alimentação.'],
  slides: [
    ['capa', {foto: 'campo-retrato', esc: 45, fy: 30, a: '«Eu como igual e engordo na mesma.»', b: 'Se tem mais de 40, não é imaginação.'}],
    ['revista', {fundo: 'creme', foto: 'nata-balcao', fy: 50, a: '11 dietas. 38 mil mulheres.', b: 'Harvard comparou o que comiam e o que acontecia ao peso na menopausa.', c: 'Só duas se destacaram.'}],
    ['revista', {fundo: 'creme', a: '1. A dieta da saúde planetária', b: 'Sobretudo plantas: legumes, frutas, grãos integrais e leguminosas. Pouca carne vermelha.', c: 'Boa para o corpo e para o planeta.'}],
    ['revista', {fundo: 'creme', a: '2. A dieta da insulina', b: 'Corta o que faz a insulina disparar: açúcar, farinha branca e ultraprocessados.', c: 'Menos picos, menos fome.'}],
    ['liso', {fundo: 'vermelho', a: 'Não é «só fechar a boca».', b: '**O corpo muda, e a comida tem de mudar com ele.**'}],
    ['frase', {foto: 'flores-mercado', esc: 55, fy: 50, a: 'Envia a uma mulher de 40+ de quem gosta.'}],
    ...CTAS
  ]
},
{
  criador: 'Tay', id: 'td3-proibicoes', grupo: GD,
  nome: 'TD3 · Os países que proíbem as redes para crianças', origem: 'Temas para comentar · leis de 2025',
  legenda: 'A Austrália proibiu as redes até aos 16. O Brasil e Portugal tiraram o telefone das salas de aula.\n\nVocê concorda? Sim ou não?' + FIM,
  rever: [CONF],
  slides: [
    ['capa', {foto: 'genz-banco', esc: 45, fy: 40, a: 'Os países que proíbem as redes para crianças.', b: 'O que eles sabem que a gente ignora?'}],
    ['revista', {fundo: 'creme', foto: 'genz-quarto', fy: 50, a: 'Austrália: redes só a partir dos 16.', b: 'Em vigor desde dezembro de 2025.', c: 'Quem paga a multa são as plataformas, não as famílias.'}],
    ['revista', {fundo: 'creme', foto: 'genz-sala-aula', fy: 50, a: 'Brasil e Portugal: telefone fora da sala de aula.', b: 'Leis e medidas de 2025.', c: 'França e Países Baixos também apertaram as regras.'}],
    ['liso', {fundo: 'castanho', a: 'Os pais sozinhos não conseguem dizer não.', b: '**Quando é para todos, deixa de ser castigo.**'}],
    ['revista', {fundo: 'rosa', a: 'Mas proibir não ensina.', b: 'Alguém vai ter de ensinar estas crianças a usar as redes quando fizerem 16.', c: 'Concorda com a proibição? Sim ou não.'}],
    ...CTAS
  ]
},

/* ---------- BÁRBARA · tese e moral (capa-tese com foto, reflexão, moral em vermelho-escuro, legenda de uma frase) ---------- */
{
  criador: 'Bárbara', id: 'bb1-jovens', grupo: GE,
  grupoInfo: 'Estilo editorial da Bárbara: capa-tese com foto, reflexão em letra grande sobre creme, a moral em vermelho-escuro e legenda de uma frase. Ela usa arte clássica nos slides de reflexão: aqui estão fotos tuas até carregares quadros (domínio público) na biblioteca.',
  nome: 'BB1 · Os 20 anos já não são a melhor fase da vida', origem: 'Temas para comentar · Social Indicators Research (dez. 2026)',
  legenda: 'Não é frescura. É uma geração a pedir ajuda com os números.' + FIM,
  rever: [CONF, 'Para ficar igual à Bárbara: troca a foto do slide 3 por um quadro clássico (ex.: «Melancolia», domínio público).'],
  slides: [
    ['centro', {foto: 'genz-quarto', fy: 40, esc: 45, a: 'Os 20 anos já não são a melhor fase da vida.'}],
    ['justificado', {fundo: 'creme', a: '92 países, dez. 2026', b: 'Quem tem entre 18 e 25 anos tem o **pior bem-estar psicológico** de todas as idades. Pior que quem está na crise dos 40.'}],
    ['frase', {foto: 'biblioteca-classica', fy: 50, esc: 55, a: 'Durante décadas, a curva era outra: felizes em jovens, crise no meio da vida.\n**Agora começa lá em baixo.**'}],
    ['justificado', {fundo: 'creme', a: 'O que eu penso', b: 'Não é a geração que é fraca. É **estar sozinha no meio de tanta gente**, a comparar a vida o dia inteiro.'}],
    ['aspas', {fundo: 'bordo', a: 'Se tem alguém de 20 anos em casa, **pergunta como está.** E ouve a resposta até ao fim.', b: 'Cátia Creator'}],
    ...CTAS
  ]
},
{
  criador: 'Bárbara', id: 'bb2-tradwife', grupo: GE,
  nome: 'BB2 · Ninguém sonha com a cozinha. Sonha com calma', origem: 'Temas para comentar · Motherly 2026 (Forbes, 8/12/2026)',
  legenda: 'Ninguém sonha com a cozinha. Sonha com calma.' + FIM,
  rever: [CONF, 'Arte clássica sugerida para o slide 3: uma pintura de mulher na cozinha (por exemplo, «A Leiteira», de Vermeer, domínio público).'],
  slides: [
    ['centro', {foto: 'nata-balcao', fy: 40, esc: 60, a: 'Metade das mães acha atraente a vida de «tradwife».'}],
    ['justificado', {fundo: 'creme', a: 'Relatório sobre maternidade, 2026', b: '**48% das mães que trabalham fora** e **52% das que ficam em casa** acham atraente a vida da esposa tradicional.'}],
    ['frase', {foto: 'cafe-manha', fy: 50, esc: 55, a: 'Nas redes parece pão caseiro, vestido florido e calma.\n**Na vida real, é outra coisa.**'}],
    ['justificado', {fundo: 'creme', a: 'O que eu penso', b: 'Não é vontade de voltar aos anos 50. **É cansaço.** E o vídeo bonito esconde o que não aparece: dinheiro, independência e o que acontece se o casamento acabar.'}],
    ['aspas', {fundo: 'bordo', a: 'Quem escolhe ficar em casa merece todo o respeito. **A questão é ser escolha, não fuga.**', b: 'Cátia Creator'}],
    ...CTAS
  ]
},
{
  criador: 'Bárbara', id: 'bb3-geracao-ansiosa', grupo: GE,
  nome: 'BB3 · A rua era perigosa. O quarto não?', origem: 'Temas para comentar · Jonathan Haidt, «A Geração Ansiosa» (2024)',
  legenda: 'Protegemos as crianças demais no mundo real e de menos no mundo digital.' + FIM,
  rever: ['Alguns investigadores contestam os números de Haidt: mantém a ressalva do slide 4.', 'Arte clássica sugerida para o slide 3: crianças a brincar na rua (por exemplo, «Jogos Infantis», de Bruegel, domínio público).'],
  slides: [
    ['centro', {foto: 'genz-banco', fy: 40, esc: 60, a: 'A rua era perigosa.\nO quarto não?'}],
    ['justificado', {fundo: 'creme', a: 'Jonathan Haidt, «A Geração Ansiosa»', b: 'Entre 2010 e 2015, o smartphone e as redes entraram na infância. **A ansiedade dos adolescentes disparou logo depois**, sobretudo nas meninas.'}],
    ['frase', {foto: 'campo-dourado', fy: 50, esc: 55, a: 'Eu brincava na rua até escurecer.\n**E ninguém achava perigoso.**'}],
    ['justificado', {fundo: 'creme', a: 'O que eu penso', b: 'Hoje uma criança não pode ir sozinha à padaria, mas pode ficar sozinha num quarto **com a internet inteira.** Há quem discorde dos números. Mas basta olhar para um jantar de família.'}],
    ['aspas', {fundo: 'bordo', a: 'Smartphone só aos 14. Redes aos 16. Escola sem telefone. **Mais brincadeira livre.**', b: 'As 4 regras de Jonathan Haidt'}],
    ...CTAS
  ]
},
{
  criador: 'Bárbara', id: 'bb4-brain-rot', grupo: GE,
  nome: 'BB4 · A palavra do ano tem 170 anos', origem: 'Temas para comentar · Oxford, Palavra do Ano 2024',
  legenda: 'O problema não é novo. Só nunca foi tão fácil.' + FIM,
  rever: ['Arte clássica sugerida para o slide 3: um retrato de Thoreau ou uma paisagem de Walden Pond (domínio público).'],
  slides: [
    ['centro', {foto: 'biblioteca-noite', fy: 40, esc: 45, a: '«Brain rot».\nCérebro podre.'}],
    ['justificado', {fundo: 'creme', a: 'Oxford, Palavra do Ano 2024', b: 'O desgaste da mente por consumir conteúdo sem valor. **O uso da expressão subiu 230% num ano.** Foi o público que a escolheu.'}],
    ['frase', {foto: 'livraria', fy: 50, esc: 55, a: 'Thoreau escreveu «brain rot» em 1854, no livro «Walden».\n**Já se queixava das ideias fáceis.**'}],
    ['justificado', {fundo: 'creme', a: 'O que eu penso', b: 'Fomos nós que escolhemos esta palavra. Todo mundo sabe, todo mundo sente, **e continua no feed.** Eu estou no mesmo barco.'}],
    ['aspas', {fundo: 'bordo', a: 'Uma coisa longa por dia: **um capítulo, um podcast inteiro, uma conversa sem telefone.**', b: 'O antídoto'}],
    ...CTAS
  ]
}
);
})();

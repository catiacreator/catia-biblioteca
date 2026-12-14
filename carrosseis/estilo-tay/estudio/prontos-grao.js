/* Tipo «Pontos claros» (um dos 4 tipos de carrossel da Cátia, como «O Instagram de antigamente é o que agora te destaca»):
   fundo branco com pontinhos, emoji e título serifado preto com uma palavra a vermelho.
   Textos antes feitos no estilo grão, passados para este tipo. */
(() => {
const CTA = ['cta', {fundo: 'branco', a: 'Queres todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tens acesso a tudo (até 26/12).\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}];
const LEG = '\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
const G = 'Pontos claros', F = 'branco';
const C = (a, c) => ['pontos', {fundo: F, a, c}];
const T = (a, b) => ['pontostexto', {fundo: F, a, b: b || ''}];
(window.PRONTOS = window.PRONTOS || []).push(
{
  criador: 'Cátia', id: 'z1-larguei', grupo: G, grupoInfo: 'Um dos teus 4 tipos: fundo branco com pontinhos, um emoji e título serifado preto com uma palavra a vermelho.',
  nome: 'Z1 · O que larguei e o meu Instagram agradeceu', origem: 'Pontos claros',
  legenda: 'Não foi uma estratégia nova que mudou o meu Instagram. Foi largar estas cinco coisas, uma de cada vez.\n\nQual delas ainda te está a travar?' + LEG,
  rever: ['É tudo na primeira pessoa: confirma que cada um dos 5 hábitos é verdade para ti, ou troca pelos teus.'],
  slides: [
    C('O que eu larguei e o meu **Instagram** agradeceu', '🧹'),
    T('1. Esperar pela ideia **perfeita**', 'Agora publico a boa ideia de hoje. A perfeita nunca saía do rascunho.'),
    T('2. Comparar o meu perfil com o das **outras**', 'Quando deixei de comparar, o meu perfil começou a parecer meu.'),
    T('3. Responder aos comentários só **amanhã**', 'As primeiras horas são as que mais contam. Agora respondo logo.'),
    T('4. Gravar **sem guião**', 'Três pontos num papel e o vídeo sai à primeira.'),
    T('5. Medir-me pelos **gostos**', 'Agora olho para os guardados e para as mensagens. É aí que está quem quer comprar.'),
    T('Qual destes vais **largar** primeiro?'),
    CTA
  ]
},
{
  criador: 'Cátia', id: 'z2-comecar', grupo: G,
  nome: 'Z2 · O que eu diria a quem começa hoje no Instagram', origem: 'Pontos claros',
  legenda: 'Se começasse hoje do zero, era isto que fazia primeiro.\n\nGuarda para leres outra vez daqui a um mês.' + LEG,
  rever: [],
  slides: [
    C('O que eu diria a quem **começa** hoje no Instagram', '🌱'),
    T('1. Escreve para **uma** pessoa', 'Uma cliente só. Quem fala para todas não chega a nenhuma.'),
    T('2. Publica antes de estar **pronta**', 'A confiança vem depois do décimo post, não antes do primeiro.'),
    T('3. A tua cara vende mais que o teu **logótipo**', 'As pessoas seguem pessoas. Aparece nos stories pelo menos uma vez por dia.'),
    T('4. Guarda as **perguntas**', 'Cada pergunta que te chega no direct é um post pronto. Anota-as numa nota do telemóvel.'),
    T('5. Dá-lhe **um ano**', 'Três meses é pouco para julgar. Um ano mostra-te o caminho.'),
    T('Começa **hoje**.', 'E volta aqui daqui a um ano para me contares como foi.'),
    CTA
  ]
},
{
  criador: 'Cátia', id: 'z3-ia', grupo: G,
  nome: 'Z3 · A IA não escreve por ti. Pensa contigo.', origem: 'Pontos claros',
  legenda: 'A IA não te tira a voz. Só a tira a quem lhe pede o texto pronto.\n\nQual destas 4 vais testar hoje?' + LEG,
  rever: [],
  slides: [
    C('A IA não escreve por ti. **Pensa contigo.**', '🧠'),
    T('1. Pede-lhe **perguntas**, não respostas', '«Faz-me 5 perguntas antes de escreveres.» O texto passa a ser teu.'),
    T('2. Dá-lhe as palavras das tuas **clientes**', 'Copia mensagens e comentários reais. É assim que ela aprende a falar como quem te lê.'),
    T('3. Pede 10 ganchos. Escolhe **1**.', 'Os primeiros saem genéricos. Lê-os todos antes de escolher.'),
    T('4. Lê em voz alta o que ela **escreveu**', 'Se não soa a ti quando o dizes, muda até soar.'),
    T('O texto final é **teu**.', 'A IA dá-te o rascunho. A tua voz é o que faz alguém parar.'),
    T('Qual destas vais **testar** hoje?'),
    CTA
  ]
}
);
})();

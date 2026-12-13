/* Estilo grão, modelado do design de um carrossel da @rahuanyvelleda: foto de filme com muito grão,
   título grande em minúsculas com as linhas desalinhadas, sublinhado rosa à mão e faixas com o @ e os temas.
   Só o visual vem de lá; os temas e as frases são da Cátia. Fotos com céu ou espaço livre funcionam melhor. */
(() => {
const CTA = fundo => ['cta', {fundo, a: 'Queres todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tens acesso a tudo (até 26/12).\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}];
const LEG = '\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
const G = 'Estilo grão';
(window.PRONTOS = window.PRONTOS || []).push(
{
  criador: 'Rahuany', id: 'z1-larguei', grupo: G, grupoInfo: 'Estilo de um carrossel da @rahuanyvelleda: foto de filme com grão, título em minúsculas desalinhado, sublinhado rosa à mão e faixas com o teu @ e os teus temas. Só o visual vem de lá; as frases são tuas. Fotos com céu ou espaço livre ficam melhor (quando houver créditos, gerar fotos tuas assim).',
  nome: 'Z1 · O que larguei e o meu Instagram agradeceu', origem: 'Estilo grão · texto novo',
  legenda: 'Não foi uma estratégia nova que mudou o meu Instagram. Foi largar estas cinco coisas, uma de cada vez.\n\nQual delas ainda te está a travar?' + LEG,
  rever: ['É tudo na primeira pessoa: confirma que cada um dos 5 hábitos é verdade para ti, ou troca pelos teus.'],
  slides: [
    ['zine', {foto: 'campo-dourado', fy: 50, esc: 10, a: 'o que eu larguei', b: 'e o meu\n[instagram]  agradeceu'}],
    ['zine', {foto: 'maos-caderno', fy: 50, esc: 25, a: '1. esperar pela\nideia [perfeita]', c: 'Agora publico a boa ideia de hoje. A perfeita nunca saía do rascunho.'}],
    ['zineliso', {fundo: 'castanho', a: '2. comparar\no meu perfil\ncom o das [outras]', c: 'Quando deixei de comparar, o meu perfil começou a parecer meu.'}],
    ['zine', {foto: 'telemovel-cafe', fy: 45, esc: 25, a: '3. responder\naos comentários\nsó [amanhã]', c: 'As primeiras horas são as que mais contam. Agora respondo logo.'}],
    ['zine', {foto: 'tripe-gravar', fy: 45, esc: 30, a: '4. gravar\n[sem guião]', c: 'Três pontos num papel e o vídeo sai à primeira.'}],
    ['zineliso', {fundo: 'rosa', a: '5. medir-me\npelos [gostos]', c: 'Agora olho para os guardados e para as mensagens. É aí que está quem quer comprar.'}],
    ['zine', {foto: 'rua-eletrico', fy: 40, esc: 15, a: 'qual destes', b: 'vais [largar]\nprimeiro?'}],
    CTA('castanho')
  ]
},
{
  criador: 'Rahuany', id: 'z2-comecar', grupo: G,
  nome: 'Z2 · O que eu diria a quem começa hoje no Instagram', origem: 'Estilo grão · texto novo',
  legenda: 'Se começasse hoje do zero, era isto que fazia primeiro.\n\nGuarda para leres outra vez daqui a um mês.' + LEG,
  rever: [],
  slides: [
    ['zine', {foto: 'correr-parque', fy: 40, esc: 15, a: 'o que eu diria\na quem [começa]', b: 'hoje  no instagram'}],
    ['zine', {foto: 'campo-retrato', fy: 30, esc: 20, a: '1. escreve\npara [uma] pessoa', c: 'Uma cliente só. Quem fala para todas não chega a nenhuma.'}],
    ['zine', {foto: 'maos-planear', fy: 50, esc: 25, a: '2. publica antes\nde estar [pronta]', c: 'A confiança vem depois do décimo post, não antes do primeiro.'}],
    ['zineliso', {fundo: 'vermelho', a: '3. a tua cara\nvende mais\nque o teu [logótipo]', c: 'As pessoas seguem pessoas. Aparece nos stories pelo menos uma vez por dia.'}],
    ['zine', {foto: 'nata-balcao', fy: 50, esc: 20, a: '4. guarda\nas [perguntas]', c: 'Cada pergunta que te chega no direct é um post pronto. Anota-as numa nota do telemóvel.'}],
    ['zine', {foto: 'alfama-tarde', fy: 35, esc: 20, a: '5. dá-lhe\n[um ano]', c: 'Três meses é pouco para julgar. Um ano mostra-te o caminho.'}],
    ['zineliso', {fundo: 'creme', a: 'começa\n[hoje].', c: 'E volta aqui daqui a um ano para me contares como foi.'}],
    CTA('rosa')
  ]
},
{
  criador: 'Rahuany', id: 'z3-ia', grupo: G,
  nome: 'Z3 · A IA não escreve por ti. Pensa contigo.', origem: 'Estilo grão · texto novo',
  legenda: 'A IA não te tira a voz. Só a tira a quem lhe pede o texto pronto.\n\nQual destas 4 vais testar hoje?' + LEG,
  rever: [],
  slides: [
    ['zine', {foto: 'comboio-noite', fy: 50, esc: 10, a: 'a ia não\nescreve por ti.', b: '[pensa contigo.]'}],
    ['zine', {foto: 'computador', fy: 40, esc: 30, a: '1. pede-lhe\n[perguntas],\nnão respostas', c: '«Faz-me 5 perguntas antes de escreveres.» O texto passa a ser teu.'}],
    ['zine', {foto: 'maos-escrever', fy: 50, esc: 25, a: '2. dá-lhe\nas palavras\ndas tuas [clientes]', c: 'Copia mensagens e comentários reais. É assim que ela aprende a falar como quem te lê.'}],
    ['zineliso', {fundo: 'castanho', a: '3. pede 10 ganchos.\nescolhe [1].', c: 'Os primeiros saem genéricos. Lê-os todos antes de escolher.'}],
    ['zine', {foto: 'secretaria-cima', fy: 50, esc: 30, a: '4. lê em voz alta\no que ela [escreveu]', c: 'Se não soa a ti quando o dizes, muda até soar.'}],
    ['zineliso', {fundo: 'rosa', a: 'o texto final\né [teu].', c: 'A IA dá-te o rascunho. A tua voz é o que faz alguém parar.'}],
    ['zine', {foto: 'retrato-noite', fy: 35, esc: 20, a: 'qual destas', b: 'vais [testar]\nhoje?'}],
    CTA('castanho')
  ]
}
);
})();

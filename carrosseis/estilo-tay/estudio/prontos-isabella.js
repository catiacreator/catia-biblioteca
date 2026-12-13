/* Tipo «Pontos bordô» (um dos 4 tipos de carrossel da Cátia, como «Repete-te: é assim que te reconhecem no Instagram»):
   fundo bordô com pontinhos, emoji e título serifado creme com uma palavra a amarelo.
   Textos antes feitos no estilo etiquetas, passados para este tipo. */
(() => {
const CTA = ['cta', {fundo: 'bordo', a: 'Queres todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tens acesso a tudo (até 26/12).\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}];
const LEG = '\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
const G = 'Pontos bordô', F = 'bordo';
const C = (a, c) => ['pontos', {fundo: F, a, c}];
const T = (a, b) => ['pontostexto', {fundo: F, a, b: b || ''}];
const ND = 'Não é falta de disciplina:';
(window.PRONTOS = window.PRONTOS || []).push(
{
  criador: 'Cátia', id: 'i1-nao-precisas', grupo: G, grupoInfo: 'Um dos teus 4 tipos: fundo bordô com pontinhos, um emoji e título serifado creme com uma palavra a amarelo.',
  nome: 'I1 · O que achas que precisas para crescer no Instagram', origem: 'Pontos bordô',
  legenda: 'Passei muito tempo a achar que me faltava alguma coisa para começar a sério.\n\nUma ferramenta, mais seguidores, um feed mais bonito.\n\nNão faltava. Faltava saber para quem estava a falar.\n\nQual destes ainda achas que precisas?' + LEG,
  rever: ['Legenda: é na primeira pessoa. Confirma se é verdade para ti.'],
  slides: [
    C('O que achas que precisas para crescer no Instagram (mas **não precisas**)', '🎒'),
    T('Não precisas de publicar **todos os dias**', 'para o algoritmo gostar de ti.'),
    T('Não precisas de um feed todo **em tons bege**'),
    T('Não precisas de **dançar** nos reels', 'se isso não és tu.'),
    T('Não precisas de **milhares** de seguidores', 'para fazer a primeira venda.'),
    T('Não precisas da ferramenta **nova** de cada semana'),
    T('Não precisas de ter resposta para **tudo**', 'antes de começar.'),
    T('Precisas só de saber **para quem falas**.', 'O resto aprende-se pelo caminho.'),
    CTA
  ]
},
{
  criador: 'Cátia', id: 'i2-disciplina', grupo: G,
  nome: 'I2 · Não é falta de disciplina', origem: 'Pontos bordô',
  legenda: 'Muita gente acha que deixa de publicar por preguiça.\n\nNa maior parte das vezes, montou um plano que não cabe na vida real.\n\nQual destas te soa familiar?' + LEG,
  rever: [],
  slides: [
    C('Não é falta de **disciplina**', '🔋'),
    T('Para quem já desistiu de publicar mais vezes do que gostava de admitir:', '«Desistir a meio **não quer dizer** que não és capaz. Quer dizer que o plano era maior do que a tua semana.»'),
    T(ND, 'deixar a meio um calendário com **30 posts por mês**.'),
    T(ND, 'não conseguir gravar com a **casa cheia de gente**.'),
    T(ND, 'perder a vontade quando um post fica pelas **40 visualizações**.'),
    T(ND, 'precisar de **parar uns dias** para voltar a ter ideias.'),
    T(ND, 'não gostar de aparecer **todos os dias** nos stories.'),
    T('O que eu digo às minhas alunas quando querem desistir:', 'Ser constante não é aparecer sempre. É **voltar sempre**, mesmo depois de parar.'),
    CTA
  ]
},
{
  criador: 'Cátia', id: 'i3-rascunhos', grupo: G,
  nome: 'I3 · O post que nunca publicaste', origem: 'Pontos bordô',
  legenda: 'Quantos rascunhos tens guardados à espera do momento certo?\n\nO post imperfeito que publicas hoje ensina-te mais do que o perfeito que fica na gaveta.\n\nPublica um esta semana e conta-me.' + LEG,
  rever: ['As frases dos slides 5 e 6 são tuas (sem autor). Se preferires, põe o teu nome por baixo.'],
  slides: [
    C('O post que **nunca** publicaste', '📝'),
    T('Tenho ideias guardadas há meses à espera do momento certo para as **publicar**.'),
    T('Escrevo, reescrevo, e o rascunho perfeito **nunca** chega a sair da gaveta.'),
    T('Querer que tudo saia perfeito cansa, num mundo que muda todas as semanas.', 'Talvez o mais útil seja perceber que **o post publicado ensina mais** do que o perfeito guardado.'),
    T('«Ninguém se lembra do teu primeiro post. Mas tu vais lembrar-te **de não o ter feito.**»'),
    T('«A clareza vem de publicar, não de pensar. É a fazer que percebes **o que queres dizer.**»'),
    T('Publicar antes de estar pronta é a única forma de ficar **pronta**.'),
    CTA
  ]
}
);
})();

/* Estilo filme: modelado do post DglMfl4n-NM (@tay.ldantas). Duas ou três fotos empilhadas por slide,
   como fotogramas, com legenda em itálico amarelo que continua de foto para foto.
   Só o visual e a ideia central (pôr em causa uma crença) vêm de lá; as frases são da Cátia. */
(() => {
const CTA = ['cta', {fundo: 'rosa', a: 'Queres todos os meus cursos e skills pelo preço de um?', b: 'CLUBE', c: 'e tens acesso a tudo (até 26/12).\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}];
const LEG = '\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.';
const F = (foto, foto2, foto3, a, b, c, o) => ['filme', Object.assign({foto, foto2, foto3, a, b: b || '', c: c || '', fy: 35, esc: 30}, o)];
(window.PRONTOS = window.PRONTOS || []).push(
{
  criador: 'Tay', id: 'f1-nao-e-para-mim', grupo: 'Estilo filme', grupoInfo: 'Modelado de um post da Tay em formato de filme: 2 ou 3 fotos tuas por slide e uma frase que continua de foto para foto. No editor, o layout «Filme (2–3 fotos)» tem um botão para cada foto.',
  nome: 'F1 · E se «isto não é para mim» for só medo?', origem: 'Estilo filme · texto novo',
  legenda: 'Durante muito tempo disse que o Instagram não era para mim.\n\nQue não tinha jeito para a câmara. Que já tinha passado a idade de começar.\n\nNão era verdade. Era medo, com outro nome.\n\nQual destas frases ainda dizes a ti mesma?' + LEG,
  rever: ['Legenda: é na primeira pessoa. Confirma se é verdade para ti.'],
  slides: [
    ['capa', {foto: 'correr-parque', fy: 35, a: 'E se «isto não é para mim»\nfor só medo?'}],
    F('campo-retrato', 'alfama-tarde', 'rua-eletrico', 'Quantas vezes já disseste', 'que o Instagram não é para ti,', 'sem nunca teres tentado a sério?', {fy: 25}),
    F('selfie', 'tripe-sala', null, 'Talvez não te falte jeito para a câmara.', 'Talvez só te falte começar antes de estares pronta.', '', {fy: 30}),
    F('comboio-noite', 'telemovel-cafe', null, 'Talvez a idade certa para começar', 'seja a que tens hoje.', '', {fy: 40}),
    F('canto-gravacao', null, null, 'E se o «isto não é para mim»\nfor só medo com outro nome?', '', '', {fy: 50, esc: 35}),
    F('maos-escrever', 'computador', null, 'Há uma parte de ti', 'que já sabe muito do que ensina.', '', {fy: 50}),
    F('retrato-noite', 'quarto-gravar', 'maos-planear', 'Errar à frente de toda a gente', 'é o preço de quem', 'aprende mais depressa.', {fy: 45}),
    F('livraria', 'sofa-riso', null, 'Publica, erra, ajusta.', 'E deixa a versão de amanhã agradecer-te.', '', {fy: 40}),
    CTA
  ]
});
})();

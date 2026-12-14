"""Monta prontos-novos.js a partir de gen/novos.json.

Formatos (os dois aprovados pela Cátia):
  passo  -> capa 'nota' com foto, passos 'passo' (telemóvel, «NN / TT»), 2 fechos 'fecho' (CLUBE e seguir)
  serifa -> capa 'serifa' com emoji, passos 'serifa', 2 CTA 'serifa' (CLUBE e seguir)

Correr a partir da pasta estudio:  python3 gen/novos.py
"""
import json, os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
EST = os.path.dirname(AQUI)
D = json.load(open(os.path.join(AQUI, 'novos.json'), encoding='utf-8'))

CAPAS = ['retrato-noite', 'tweed', 'alfama-tarde', 'selfie', 'campo-retrato', 'sofa-riso',
         'passadeira-multidao', 'biblioteca-classica', 'janela-cidade', 'esplanada-riso']
GRUPO = {'Kênia': 'Novos da Kênia', 'Luiza': 'Novos da Luiza (@lucureau)', 'Cleice': 'Cleice · os mais recentes'}
INFO = {
    'Kênia': 'Modelados dos carrosséis da Kênia Bittencourt (os desta semana e os 10 de que gostaste). Só a ideia vem de lá: o texto e os exemplos são teus. Metade com foto e telemóvel, metade em serifada.',
    'Luiza': 'Modelados dos posts mais recentes e dos reels mais vistos da Luíza Cureau. Só a ideia vem de lá: o texto é teu.',
    'Cleice': 'Os carrosséis mais recentes da Cleice, modelados todos os dias. Só entram temas que ainda não tens.',
}
CTA_LEG = ('\n\nSegue @catiacreator para mais.\n\nComenta CLUBE e tens acesso a todos os meus cursos e skills '
           'pelo preço de um. Se quiseres o meu acompanhamento, comenta MENTORIA. Campanha válida até 26/12.')


def capa_nota(cp, n, ico):
    a = cp['a']
    m = re.match(r'^(.*?)\s*\*\*(.+?)\*\*\s*(.*)$', a)
    o = {'foto': CAPAS[n % len(CAPAS)], 'fy': 30}
    if m and m.group(1):
        o['a'], o['b'] = m.group(1), (m.group(2) + (' ' + m.group(3) if m.group(3) else '')).strip()
    else:
        o['a'] = a.replace('**', '')
    o['c'] = 'carrossel de ' + ico + ' · guarda para não perderes'
    return ['nota', o]


def montar(c, n):
    ps, slides = c['passos'], []
    t = c['capa']['a'] + ' ' + ' '.join(p['a'] + ' ' + p.get('b', '') for p in ps)
    ico = 'WhatsApp' if 'WhatsApp' in t else 'IA' if re.search(r'ChatGPT|\bIA\b', t) else 'Instagram'
    if c['fmt'] == 'serifa':
        o = {'capa': 1, 'a': c['capa']['a']}
        if c['capa'].get('emo'): o['c'] = c['capa']['emo']
        slides.append(['serifa', o])
        for p in ps:
            o = {'a': p['a']}
            if p.get('b'): o['b'] = p['b']
            if p.get('c'): o['c'] = p['c']
            slides.append(['serifa', o])
        slides.append(['serifa', {'c': 'queres tudo pelo preço de um?', 'a': 'Comenta **CLUBE**', 'b': 'e tens acesso a todos os meus cursos e skills (até 26/12).\n\nQueres o meu acompanhamento? Comenta **MENTORIA**.'}])
        slides.append(['serifa', {'c': 'gostaste?', 'a': 'segue a **@catiacreator**', 'b': 'Todos os dias ensino-te a criar conteúdo e a viralizar.'}])
    else:
        slides.append(capa_nota(c['capa'], n, ico))
        for j, p in enumerate(ps, 1):
            o = {'num': f'{j:02d} / {len(ps):02d}', 'a': p['a']}
            if p.get('b'): o['b'] = p['b']
            if p.get('foto'): o['foto'] = p['foto']
            slides.append(['passo', o])
        slides.append(['fecho', {'foto': CAPAS[(n + 3) % len(CAPAS)], 'fy': 30, 'a': 'Queres todos os meus cursos e skills pelo preço de **um?**', 'b': 'CLUBE|MENTORIA', 'c': 'Comenta CLUBE e tens tudo (até 26/12). Para o meu acompanhamento, comenta MENTORIA.'}])
        slides.append(['fecho', {'foto': CAPAS[(n + 6) % len(CAPAS)], 'fy': 30, 'a': 'Gostaste? Segue a **@catiacreator**', 'b': 'GUARDA|PARTILHA', 'c': 'Todos os dias ensino-te a criar conteúdo e a viralizar.'}])
    estilo = 'Serifada centrada' if c['fmt'] == 'serifa' else 'Passo a passo com telemóvel'
    fonte = c.get('fonte', '')
    origem = f"{c['criador']} · {estilo}" + (f" · post {fonte}" if re.match(r'^[A-Za-z0-9_-]{10,12}$', fonte) else '')
    return {'criador': c['criador'], 'id': 'n-' + c['id'], 'grupo': GRUPO.get(c['criador'], 'Novos'),
            'nome': c['nome'], 'origem': origem, 'legenda': c['legenda'] + CTA_LEG,
            'rever': c.get('rever', []), 'slides': slides}


out, vistos_grupo = [], set()
for n, c in enumerate(D['carrosseis']):
    o = montar(c, n)
    if o['grupo'] not in vistos_grupo:
        vistos_grupo.add(o['grupo'])
        o['grupoInfo'] = INFO.get(c['criador'], '')
    out.append(o)
# o mais recente primeiro dentro de cada criadora, criadoras pela ordem em que aparecem
ordem = {}
for o, c in zip(out, D['carrosseis']):
    ordem.setdefault(o['grupo'], len(ordem))
js = ('/* Carrosséis novos modelados da Kênia, da Luiza e da Cleice. Gerado por gen/novos.py a partir de gen/novos.json: não editar à mão. */\n'
      '(() => {\n(window.PRONTOS = window.PRONTOS || []).push(\n'
      + ',\n'.join(json.dumps(o, ensure_ascii=False) for o in sorted(out, key=lambda o: ordem[o['grupo']])) + '\n);\n})();\n')
open(os.path.join(EST, 'prontos-novos.js'), 'w', encoding='utf-8').write(js)
for o in out:
    print(o['id'], len(o['slides']), len(o['legenda']))

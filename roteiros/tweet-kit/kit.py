import os, shutil
K = os.path.dirname(os.path.abspath(__file__))
BADGE = open(os.path.join(K,'badge.svg')).read()
CSS = open(os.path.join(K,'base.css')).read()
def news(img, src, hl):
    return f'<div class="vis news"><img class="newsimg" src="fotos/{img}"><div class="nb"><div class="src">{src}</div><div class="hl">{hl}</div></div></div>'
def photo(img, credit):
    return f'<div class="vis photo"><img src="fotos/{img}"></div><div class="cred">Foto: reprodução / {credit}</div>'
def slide(t, center=False, vis=""):
    return f'<div class="s{" c" if center else ""}"><div class="in"><div class="h"><img src="avatar.png"><div><div class="n">Cátia Creator {BADGE}</div><div class="u">@catiacreator</div></div></div><p>{t}</p>{vis}</div></div>'
def build(outdir, slides, legenda, fotos=()):
    os.makedirs(os.path.join(outdir,'fotos'), exist_ok=True); os.makedirs(os.path.join(outdir,'slides'), exist_ok=True)
    shutil.copy(os.path.join(K,'avatar.png'), outdir)
    for f in fotos: shutil.copy(f, os.path.join(outdir,'fotos',os.path.basename(f)))
    html = '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts/fonts.css"><style>'+CSS+'</style></head><body>'+''.join(slide(*x) for x in slides)+'</body></html>'
    open(os.path.join(outdir,'index.html'),'w').write(html)
    open(os.path.join(outdir,'legenda.txt'),'w').write(legenda)

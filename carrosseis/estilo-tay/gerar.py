"""Gera 3 versões do carrossel "O algoritmo de 2027 acabou de ser exposto"
no "estilo da Tay": editorial com foto, só texto (letra grande) e colagem.

Paleta
  Fundos: castanho, vermelho escuro, rosa claro
  Letra:  castanho, amarelo manteiga, rosa claro, branco, preto

Uso:  python3 gerar.py <foto1> <foto2> <foto3>   (1 = fato, 2 = tweed, 3 = selfie)
Saída: editorial.html, so-texto.html, colagem.html (nesta pasta)
"""
import base64
import io
import sys
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).parent

# ---------- paleta ----------
CASTANHO = "#4A2C20"
CASTANHO_ESC = "#2E1A12"
VERMELHO = "#5E1420"
ROSA = "#F2D6D3"
ROSA_ESC = "#E7C2BE"
MANTEIGA = "#F5E3A1"
BRANCO = "#FFFFFF"
PRETO = "#150F0D"

FUNDOS = {
    "castanho": dict(bg=CASTANHO, titulo=MANTEIGA, texto=ROSA, destaque=MANTEIGA, claro=False),
    "vermelho": dict(bg=VERMELHO, titulo=ROSA, texto=BRANCO, destaque=MANTEIGA, claro=False),
    "rosa": dict(bg=ROSA, titulo=CASTANHO, texto=PRETO, destaque=VERMELHO, claro=True),
}

TOTAL = 10
HANDLE = "catiacreator"
NOME = "Cátia Creator"

# ---------- texto (roteiros/carrossel-algoritmo-2027-exposto.md) ----------
SLIDES = [
    dict(tipo="capa", titulo="O algoritmo de <em>2027</em> acabou de ser exposto."),
    dict(tipo="lista", tag="O que mudou",
         titulo="Em 2026, o Instagram mudou as regras sem fazer barulho.",
         intro="Para 2027, a direção já está escrita, e quem a escreveu foi o próprio Mosseri. Isto vai mudar:",
         itens=["quem te descobre", "quem confia em ti", "quem carrega em “seguir”"]),
    dict(tipo="lista", tag="As fontes",
         titulo="Sem achismos. Só o que o Instagram disse e fez.",
         intro="A análise vem de:",
         itens=["Carta de fim de ano do Mosseri sobre IA e autenticidade",
                "Entrevistas do Mosseri sobre o ranking em 2026",
                "Estudo com 24 milhões de publicações (Metricool 2026)",
                "Ferramentas novas que o Instagram lançou este mês"]),
    dict(tipo="mitos", tag="O que morre",
         titulo="O que morre em 2027:",
         itens=["“Um feed perfeito é o que vende”",
                "“Repostar conteúdo viral dá alcance”",
                "“As hashtags é que trazem descoberta”",
                "“Ninguém repara se for feito por IA”",
                "“Likes medem o sucesso”"],
         fecho="Estes mitos vão deixar muitos criadores para trás."),
    dict(tipo="sinais", tag="O jogo",
         titulo="O Instagram já classifica o teu conteúdo por:",
         itens=[("Originalidade", "Contas que só repostam perdem recomendações."),
                ("Envios em DM", "Partilhas privadas pesam mais do que comentários."),
                ("Tempo de visualização", "Ficam até ao fim?"),
                ("Credibilidade", "Quem publica conta tanto como o que se publica."),
                ("Palavras-chave", "As legendas já aparecem nas pesquisas, até no Google.")],
         fecho="Este é o jogo de 2027."),
    dict(tipo="citacao", tag="A frase do ano",
         citacao="A autenticidade tornou-se infinitamente reproduzível.",
         autor="Adam Mosseri, Instagram",
         texto="Com a IA a copiar tudo, o “imperfeito” deixa de ser estética.",
         destaque="Passa a ser prova de que és real.",
         fecho="A tua cara. A tua voz. Os teus bastidores."),
    dict(tipo="texto", tag="Novidade",
         titulo="Pela primeira vez, o teu seguidor também escolhe o algoritmo.",
         texto="Com o “O teu algoritmo”, as pessoas veem e editam os temas que lhes aparecem. Se ninguém percebe sobre o que falas, sais da lista delas.",
         destaque="Clareza de nicho é a nova moeda."),
    dict(tipo="lista", tag="Faz isto",
         titulo="Se queres crescer em 2027:",
         itens=["Cria original. Para partilhar o de outros, usa collab ou remix",
                "Legendas com as palavras que o teu cliente pesquisa",
                "Conteúdo que dê vontade de enviar a alguém",
                "Aparece: cara, voz, bastidores",
                "Identifica quando usas IA",
                "Testa ideias com Reels de teste para não seguidores"]),
    dict(tipo="anatomia", tag="Guarda este",
         titulo="Anatomia de um post para 2027",
         itens=[("1", "o problema, dito com palavras que se pesquisam"),
                ("2–3", "prova de que és tu: caso real, bastidor"),
                ("4–6", "valor original, uma ideia por slide"),
                ("7–8", "algo que dá vontade de enviar"),
                ("Final", "“envia a quem precisa de ler isto”")],
         fecho="Quem fizer isto já em dezembro começa 2027 à frente."),
    dict(tipo="cta"),
]


def foto_data_uri(caminho: Path) -> str:
    img = Image.open(caminho).convert("RGB")
    img.thumbnail((1100, 1500))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=84, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


# ---------- UI comum ----------
def barra(i, f):
    pct = (i + 1) / TOTAL * 100
    track = "rgba(0,0,0,0.10)" if f["claro"] else "rgba(255,255,255,0.14)"
    fill = f["destaque"]
    lab = "rgba(0,0,0,0.38)" if f["claro"] else "rgba(255,255,255,0.5)"
    return (f'<div class="pb"><div class="pb-t" style="background:{track}">'
            f'<div style="height:100%;width:{pct:.1f}%;background:{fill};border-radius:2px"></div></div>'
            f'<span style="color:{lab}">{i + 1}/{TOTAL}</span></div>')


def seta(f):
    bg = "rgba(0,0,0,0.05)" if f["claro"] else "rgba(255,255,255,0.06)"
    st = "rgba(0,0,0,0.28)" if f["claro"] else "rgba(255,255,255,0.4)"
    return (f'<div class="arrow" style="background:linear-gradient(to right,transparent,{bg})">'
            f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M9 6l6 6-6 6" '
            f'stroke="{st}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


def moldura(slides_html, fontes, css_extra, foto_uri, legenda):
    dots = "".join(f'<span class="dot{" on" if i == 0 else ""}"></span>' for i in range(TOTAL))
    return f"""<!DOCTYPE html>
<html lang="pt-PT"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Algoritmo 2027 · {legenda}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fontes}&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#EDE6E1;min-height:100vh;display:flex;justify-content:center;align-items:flex-start;padding:32px 12px;font-family:'DM Sans',sans-serif}}
.ig-frame{{width:420px;background:#fff;border-radius:14px;box-shadow:0 10px 40px rgba(46,26,18,.18);overflow:hidden}}
.ig-header{{display:flex;align-items:center;gap:10px;padding:12px 14px}}
.ig-av{{width:34px;height:34px;border-radius:50%;background:{VERMELHO};overflow:hidden;border:2px solid {ROSA}}}
.ig-av img{{width:100%;height:100%;object-fit:cover;object-position:50% 18%}}
.ig-h b{{font-size:13px;color:#111;display:block}} .ig-h span{{font-size:11px;color:#777}}
.carousel-viewport{{width:420px;height:525px;overflow:hidden;position:relative;cursor:grab;touch-action:pan-y}}
.carousel-track{{display:flex;height:100%;transition:transform .35s ease}}
.slide{{width:420px;min-width:420px;height:525px;position:relative;overflow:hidden}}
.pb{{position:absolute;bottom:0;left:0;right:0;padding:14px 28px 18px;z-index:10;display:flex;align-items:center;gap:10px;font-family:'DM Sans',sans-serif}}
.pb-t{{flex:1;height:3px;border-radius:2px;overflow:hidden}} .pb span{{font-size:11px;font-weight:500}}
.arrow{{position:absolute;right:0;top:0;bottom:0;width:44px;z-index:9;display:flex;align-items:center;justify-content:center}}
.ig-dots{{display:flex;justify-content:center;gap:4px;padding:10px 0 2px}}
.dot{{width:6px;height:6px;border-radius:50%;background:#d6d0cc}} .dot.on{{background:{VERMELHO}}}
.ig-actions{{display:flex;gap:14px;padding:8px 14px}} .ig-actions svg{{width:24px;height:24px}}
.ig-actions .sp{{flex:1}}
.ig-caption{{padding:0 14px 16px;font-size:13px;color:#222;line-height:1.4}} .ig-caption small{{display:block;color:#999;font-size:10px;margin-top:6px;letter-spacing:.5px}}
{css_extra}
</style></head><body>
<div class="ig-frame">
  <div class="ig-header"><div class="ig-av"><img class="foto" data-k="2" alt=""></div>
    <div class="ig-h"><b>{HANDLE}</b><span>{NOME}</span></div></div>
  <div class="carousel-viewport"><div class="carousel-track">{slides_html}</div></div>
  <div class="ig-dots">{dots}</div>
  <div class="ig-actions">
    <svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.8"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.8 4.5c2.2 0 3.6 1.2 5.2 3 1.6-1.8 3-3 5.2-3 3.8 0 5.9 3.9 4.4 7.3C19.5 16.4 12 21 12 21z"/></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.8"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.6-5A8.5 8.5 0 1 1 21 11.5z"/></svg>
    <svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.8"><path d="M22 3L11 13M22 3l-7 18-4-8-8-4 19-6z"/></svg>
    <span class="sp"></span>
    <svg viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.8"><path d="M6 3h12v18l-6-4-6 4z"/></svg>
  </div>
  <div class="ig-caption"><b>{HANDLE}</b> O algoritmo de 2027 já não quer saber quantos likes tens. Quer saber outra coisa: se és real.<small>HÁ 2 HORAS · {legenda.upper()}</small></div>
</div>
<script>
const FOTOS = {foto_uri};
document.querySelectorAll('img.foto').forEach(i => i.src = FOTOS[+i.dataset.k || 0]);
const track = document.querySelector('.carousel-track'), vp = document.querySelector('.carousel-viewport');
const dots = [...document.querySelectorAll('.dot')]; let idx = 0, x0 = null, dx = 0;
function go(n){{ idx = Math.max(0, Math.min({TOTAL - 1}, n)); track.style.transition='transform .35s ease';
  track.style.transform = 'translateX(' + (-idx*420) + 'px)'; dots.forEach((d,k)=>d.classList.toggle('on',k===idx)); }}
vp.addEventListener('pointerdown', e => {{ x0 = e.clientX; dx = 0; vp.setPointerCapture(e.pointerId); track.style.transition='none'; }});
vp.addEventListener('pointermove', e => {{ if (x0===null) return; dx = e.clientX - x0; track.style.transform='translateX(' + (-idx*420+dx) + 'px)'; }});
vp.addEventListener('pointerup', () => {{ if (x0===null) return; x0=null; go(Math.abs(dx)>50 ? idx-Math.sign(dx) : idx); }});
document.addEventListener('keydown', e => {{ if(e.key==='ArrowRight') go(idx+1); if(e.key==='ArrowLeft') go(idx-1); }});
</script>
</body></html>"""


def foto(pos="50% 30%", extra="", k=0):
    return f'<img class="foto" data-k="{k}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};{extra}">'


# =====================================================================
# 1) EDITORIAL COM FOTO — revista: foto grande, Playfair, numeração romana
# =====================================================================
ED_FUNDOS = ["foto", "castanho", "rosa", "vermelho", "rosa", "castanho", "rosa", "vermelho", "rosa", "foto"]
ED_CSS = f"""
.ed{{font-family:'DM Sans',sans-serif}}
.ed .serif{{font-family:'Playfair Display',serif}}
.ed .in{{position:absolute;inset:0;padding:40px 36px 56px;display:flex;flex-direction:column;z-index:2}}
.ed .tag{{font-size:9.5px;font-weight:600;letter-spacing:2.4px;text-transform:uppercase;margin-bottom:14px;display:flex;align-items:center;gap:8px}}
.ed .tag:before{{content:'';width:22px;height:1px;background:currentColor}}
.ed h2{{font-family:'Playfair Display',serif;font-weight:500;font-size:29px;line-height:1.1;letter-spacing:-.4px}}
.ed h2 em{{font-style:italic}}
.ed p{{font-size:13.5px;line-height:1.55}}
.ed ul{{list-style:none;margin-top:14px}}
.ed li{{font-size:13.5px;line-height:1.4;padding:9px 0;border-top:1px solid;display:flex;gap:12px}}
.ed li .n{{font-family:'Playfair Display',serif;font-style:italic;font-size:15px;min-width:18px}}
.ed .mast{{position:absolute;top:22px;left:36px;right:36px;display:flex;justify-content:space-between;font-size:9px;letter-spacing:2.4px;text-transform:uppercase;z-index:3}}
.ed .big-n{{position:absolute;right:28px;top:14px;font-family:'Playfair Display',serif;font-style:italic;font-size:120px;line-height:1;opacity:.12;z-index:1}}
"""


def ed_slide(i, s):
    nome = ED_FUNDOS[i]
    if nome == "foto":
        f = FUNDOS["vermelho"]
    else:
        f = FUNDOS[nome]
    linha = "rgba(0,0,0,.14)" if f["claro"] else "rgba(255,255,255,.16)"
    t = s["tipo"]
    rom = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", ""][i]
    mast = (f'<div class="mast" style="color:{f["texto"]};opacity:.7"><span>{NOME}</span><span>Edição 2027</span></div>')
    big = f'<div class="big-n" style="color:{f["titulo"]}">{rom}</div>' if rom else ""

    if t == "capa":
        body = (foto("50% 22%")
                + f'<div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(46,26,18,.05) 0%,rgba(46,26,18,0) 35%,rgba(94,20,32,.55) 62%,{VERMELHO} 92%)"></div>'
                + f'<div class="mast" style="color:{BRANCO}"><span>{NOME}</span><span>Edição 2027</span></div>'
                + f'<div class="in" style="justify-content:flex-end">'
                  f'<div class="tag" style="color:{MANTEIGA}">Instagram · o que vem aí</div>'
                  f'<h2 style="color:{BRANCO};font-size:40px;line-height:1.02">O algoritmo de <em style="color:{MANTEIGA}">2027</em> acabou de ser exposto.</h2>'
                  f'</div>')
        return body, f
    if t == "cta":
        body = (foto("50% 30%", k=2)
                + f'<div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(74,44,32,0) 25%,rgba(74,44,32,.75) 58%,{CASTANHO} 85%)"></div>'
                + f'<div class="in" style="justify-content:flex-end;align-items:flex-start">'
                  f'<div class="tag" style="color:{ROSA}">Antes de saíres</div>'
                  f'<h2 style="color:{MANTEIGA};font-size:34px">Guarda para mais tarde.</h2>'
                  f'<p style="color:{ROSA};margin:10px 0 18px">E envia a quem ainda acha que o segredo são as hashtags.</p>'
                  f'<div style="display:inline-flex;padding:11px 24px;border-radius:30px;background:{ROSA};color:{VERMELHO};font-weight:600;font-size:13px">Segue @{HANDLE}</div>'
                  f'</div>')
        return body, FUNDOS["castanho"]

    c = f'<div class="in" style="justify-content:flex-end">'
    c += f'<div class="tag" style="color:{f["destaque"]}">{s["tag"]}</div>'
    if t in ("lista", "mitos"):
        c += f'<h2 style="color:{f["titulo"]}">{s["titulo"]}</h2>'
        if s.get("intro"):
            c += f'<p style="color:{f["texto"]};margin-top:12px;opacity:.9">{s["intro"]}</p>'
        c += "<ul>"
        for k, it in enumerate(s["itens"]):
            marca = "✕" if t == "mitos" else f"{k + 1:02d}"
            deco = "text-decoration:line-through;text-decoration-thickness:1px;opacity:.85;" if t == "mitos" else ""
            c += (f'<li style="border-color:{linha};color:{f["texto"]}"><span class="n" style="color:{f["destaque"]}">{marca}</span>'
                  f'<span style="{deco}">{it}</span></li>')
        c += "</ul>"
        if s.get("fecho"):
            c += f'<p class="serif" style="color:{f["titulo"]};font-style:italic;font-size:16px;margin-top:14px">{s["fecho"]}</p>'
    elif t == "sinais":
        c += f'<h2 style="color:{f["titulo"]};font-size:26px">{s["titulo"]}</h2><ul>'
        for a, b in s["itens"]:
            c += (f'<li style="border-color:{linha};color:{f["texto"]};flex-direction:column;gap:1px;padding:7px 0">'
                  f'<b class="serif" style="color:{f["destaque"]};font-size:15.5px;font-weight:600">{a}</b><span style="font-size:12.5px">{b}</span></li>')
        c += f'</ul><p class="serif" style="color:{f["titulo"]};font-style:italic;font-size:16px;margin-top:10px">{s["fecho"]}</p>'
    elif t == "citacao":
        c = (f'<div class="in" style="justify-content:center">'
             f'<div class="tag" style="color:{f["destaque"]}">{s["tag"]}</div>'
             f'<div class="serif" style="color:{f["destaque"]};font-size:72px;line-height:.6;height:30px">“</div>'
             f'<h2 style="color:{f["titulo"]};font-style:italic;font-size:30px">{s["citacao"]}</h2>'
             f'<p style="color:{f["texto"]};font-size:11px;letter-spacing:1.6px;text-transform:uppercase;margin:12px 0 22px;opacity:.75">— {s["autor"]}</p>'
             f'<p style="color:{f["texto"]}">{s["texto"]}</p>'
             f'<p class="serif" style="color:{f["destaque"]};font-size:20px;margin:8px 0">{s["destaque"]}</p>'
             f'<p style="color:{f["texto"]};opacity:.85">{s["fecho"]}</p>')
    elif t == "texto":
        c += (f'<h2 style="color:{f["titulo"]}">{s["titulo"]}</h2>'
              f'<p style="color:{f["texto"]};margin:16px 0">{s["texto"]}</p>'
              f'<div style="border-top:1px solid {linha};padding-top:14px">'
              f'<p class="serif" style="color:{f["destaque"]};font-size:22px;font-style:italic;line-height:1.2">{s["destaque"]}</p></div>')
    elif t == "anatomia":
        c += f'<h2 style="color:{f["titulo"]}">{s["titulo"]}</h2><ul>'
        for a, b in s["itens"]:
            c += (f'<li style="border-color:{linha};color:{f["texto"]};align-items:baseline">'
                  f'<span class="serif" style="color:{f["destaque"]};font-style:italic;min-width:52px;font-size:15px">Slide {a}</span><span>{b}</span></li>'
                  if a != "Final" else
                  f'<li style="border-color:{linha};color:{f["texto"]};align-items:baseline">'
                  f'<span class="serif" style="color:{f["destaque"]};font-style:italic;min-width:52px;font-size:15px">Final</span><span>{b}</span></li>')
        c += f'</ul><p class="serif" style="color:{f["titulo"]};font-style:italic;font-size:15px;margin-top:12px">{s["fecho"]}</p>'
    c += "</div>"

    # faixa de foto no slide 7 (novidade) para respirar entre textos
    extra = ""
    if i == 6:
        extra = (f'<div style="position:absolute;left:36px;right:36px;top:58px;height:150px;overflow:hidden;z-index:2;border-radius:2px">'
                 f'{foto("50% 22%", k=1)}</div>')
        c = c.replace('justify-content:flex-end', 'justify-content:flex-end')
    return f'<div style="position:absolute;inset:0;background:{f["bg"]}"></div>{mast}{big}{extra}{c}', f


# =====================================================================
# 2) SÓ TEXTO — Instrument Serif enorme, muito ar, uma ideia por slide
# =====================================================================
ST_FUNDOS = ["castanho", "rosa", "vermelho", "castanho", "rosa", "vermelho", "rosa", "castanho", "rosa", "vermelho"]
ST_CSS = f"""
.st .in{{position:absolute;inset:0;padding:44px 40px 58px;display:flex;flex-direction:column;z-index:2}}
.st .big{{font-family:'Instrument Serif',serif;font-weight:400;letter-spacing:-.6px;line-height:.98}}
.st .big em{{font-style:italic}}
.st .sm{{font-family:'Inter',sans-serif;font-size:12.5px;line-height:1.55}}
.st .lbl{{font-family:'Inter',sans-serif;font-size:9.5px;letter-spacing:2.6px;text-transform:uppercase;font-weight:500}}
.st .row{{font-family:'Instrument Serif',serif;font-size:21px;line-height:1.15;padding:6px 0}}
"""


def st_slide(i, s):
    f = FUNDOS[ST_FUNDOS[i]]
    t = s["tipo"]
    top = f'<div class="lbl" style="color:{f["texto"]};opacity:.6;display:flex;justify-content:space-between"><span>{s.get("tag", "")}</span><span>@{HANDLE}</span></div>'
    if t == "capa":
        c = (f'<div class="in" style="justify-content:space-between">'
             f'<div class="lbl" style="color:{ROSA};opacity:.7;display:flex;justify-content:space-between"><span>Instagram</span><span>@{HANDLE}</span></div>'
             f'<div class="big" style="color:{MANTEIGA};font-size:68px">O algoritmo de <em style="color:{ROSA}">2027</em> acabou de ser exposto.</div>'
             f'<div class="sm" style="color:{ROSA};opacity:.8">Desliza →</div></div>')
    elif t == "cta":
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div><div class="big" style="color:{f["titulo"]};font-size:58px">Guarda<br><em style="color:{MANTEIGA}">para mais tarde.</em></div>'
             f'<div class="sm" style="color:{f["texto"]};margin-top:18px;font-size:14px">E segue <b>{NOME}</b> para não perderes o perfil.</div></div>'
             f'<div class="sm" style="color:{f["texto"]};opacity:.7">📩 Envia a quem ainda acha que o segredo são as hashtags.</div></div>')
    elif t == "citacao":
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div class="big" style="color:{f["titulo"]};font-size:46px"><em>“A autenticidade tornou-se infinitamente reproduzível.”</em></div>'
             f'<div><div class="sm" style="color:{f["texto"]}">— {s["autor"]}. Com a IA a copiar tudo, o imperfeito deixa de ser estética.</div>'
             f'<div class="big" style="color:{f["destaque"]};font-size:26px;margin-top:8px">{s["destaque"]}</div></div></div>')
    elif t == "texto":
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div class="big" style="color:{f["titulo"]};font-size:44px">Clareza de nicho é a <em style="color:{f["destaque"]}">nova moeda.</em></div>'
             f'<div class="sm" style="color:{f["texto"]}">Pela primeira vez, o teu seguidor também escolhe o algoritmo. Com o “O teu algoritmo”, as pessoas veem e editam os temas que lhes aparecem. Se ninguém percebe sobre o que falas, sais da lista delas.</div></div>')
    elif t == "mitos":
        rows = "".join(f'<div class="row" style="color:{f["texto"]};text-decoration:line-through;text-decoration-color:{f["destaque"]};text-decoration-thickness:2px">{x}</div>' for x in s["itens"])
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div><div class="big" style="color:{f["titulo"]};font-size:52px;margin-bottom:14px">O que <em style="color:{f["destaque"]}">morre</em> em 2027.</div>{rows}</div>'
             f'<div class="sm" style="color:{f["texto"]};opacity:.75">{s["fecho"]}</div></div>')
    elif t == "sinais":
        rows = "".join(f'<div class="row" style="color:{f["titulo"]};display:flex;justify-content:space-between;border-bottom:1px solid rgba(0,0,0,.12)"><span>{a}</span><span style="color:{f["destaque"]};font-style:italic">0{k + 1}</span></div>' for k, (a, b) in enumerate(s["itens"]))
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div class="big" style="color:{f["titulo"]};font-size:40px">O jogo de 2027 tem <em style="color:{f["destaque"]}">5 regras.</em></div>'
             f'<div>{rows}<div class="sm" style="color:{f["texto"]};margin-top:10px;opacity:.8">Envios em DM já pesam mais do que comentários.</div></div></div>')
    elif t == "anatomia":
        rows = "".join(f'<div class="sm" style="color:{f["texto"]};display:flex;gap:12px;padding:4px 0"><span style="color:{f["destaque"]};min-width:44px;font-weight:600">{a}</span><span>{b}</span></div>' for a, b in s["itens"])
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div class="big" style="color:{f["titulo"]};font-size:50px">Anatomia de um post <em style="color:{f["destaque"]}">para 2027.</em></div>'
             f'<div>{rows}</div></div>')
    else:  # lista
        if i == 1:
            grande = 'Isto vai mudar <em style="color:%s">quem te descobre.</em>' % f["destaque"]
            pequeno = "Em 2026, o Instagram mudou as regras sem fazer barulho. Para 2027, a direção já está escrita, e quem a escreveu foi o próprio Mosseri. Muda quem te descobre, quem confia em ti e quem carrega em “seguir”."
        elif i == 2:
            grande = 'Sem achismos. <em style="color:%s">Só o que o Instagram disse e fez.</em>' % f["destaque"]
            pequeno = "Fontes: carta de fim de ano do Mosseri · entrevistas sobre o ranking em 2026 · estudo com 24 milhões de publicações (Metricool 2026) · ferramentas novas do Instagram."
        else:
            grande = 'Se queres crescer, <em style="color:%s">aparece.</em>' % f["destaque"]
            pequeno = " · ".join(s["itens"]) + "."
        c = (f'<div class="in" style="justify-content:space-between">{top}'
             f'<div class="big" style="color:{f["titulo"]};font-size:50px">{grande}</div>'
             f'<div class="sm" style="color:{f["texto"]}">{pequeno}</div></div>')
    return f'<div style="position:absolute;inset:0;background:{f["bg"]}"></div>{c}', f


# =====================================================================
# 3) COLAGEM — papel rosa, polaroids com fita, letra manuscrita
# =====================================================================
CO_FUNDOS = ["rosa", "rosa", "castanho", "rosa", "vermelho", "rosa", "castanho", "rosa", "rosa", "vermelho"]
CO_CSS = f"""
.co .in{{position:absolute;inset:0;padding:36px 34px 56px;display:flex;flex-direction:column;z-index:3}}
.co .hand{{font-family:'Caveat',cursive;font-weight:600}}
.co .dis{{font-family:'DM Serif Display',serif;line-height:1.02;letter-spacing:-.3px}}
.co .typ{{font-family:'Special Elite',monospace;font-size:12px;line-height:1.5}}
.co .paper{{position:absolute;inset:0;z-index:0;
  background-image:radial-gradient(rgba(0,0,0,.05) 1px,transparent 1px),radial-gradient(rgba(255,255,255,.08) 1px,transparent 1px);
  background-size:7px 7px,11px 11px;background-position:0 0,3px 5px}}
.co .pol{{position:absolute;background:#FBF7F2;padding:8px 8px 30px;box-shadow:0 6px 16px rgba(46,26,18,.28);z-index:2}}
.co .pol .ph{{position:relative;overflow:hidden;width:100%;height:100%}}
.co .pol .cap{{position:absolute;left:0;right:0;bottom:5px;text-align:center;font-family:'Caveat',cursive;font-size:17px;color:{CASTANHO}}}
.co .tape{{position:absolute;width:74px;height:22px;background:rgba(245,227,161,.78);z-index:4;box-shadow:0 1px 2px rgba(0,0,0,.08)}}
.co .note{{background:{MANTEIGA};padding:12px 14px;box-shadow:0 4px 10px rgba(46,26,18,.2);color:{CASTANHO}}}
.co .lined{{background:#FBF7F2;padding:16px 18px;box-shadow:0 4px 14px rgba(46,26,18,.22);
  background-image:repeating-linear-gradient(transparent 0 25px,rgba(94,20,32,.14) 25px 26px)}}
.co .scrib{{text-decoration:underline;text-decoration-color:{VERMELHO};text-decoration-thickness:3px;text-underline-offset:4px}}
"""


def pol(left, top, w, h, rot, pos, cap="", tape_rot=-4, k=0):
    return (f'<div class="pol" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div class="ph">{foto(pos, k=k)}</div><div class="cap">{cap}</div>'
            f'<div class="tape" style="top:-10px;left:{w / 2 - 37}px;transform:rotate({tape_rot}deg)"></div></div>')


def co_slide(i, s):
    f = FUNDOS[CO_FUNDOS[i]]
    t = s["tipo"]
    fundo = f'<div style="position:absolute;inset:0;background:{f["bg"]}"></div><div class="paper"></div>'
    if t == "capa":
        c = (pol(150, 40, 230, 290, 4, "50% 20%", "dez. 2026 ✶")
             + f'<div class="in" style="justify-content:flex-end">'
               f'<div class="hand" style="color:{VERMELHO};font-size:24px;transform:rotate(-4deg);margin-bottom:4px">psst… lê isto</div>'
               f'<div class="dis" style="color:{CASTANHO};font-size:44px">O algoritmo de <span class="scrib" style="color:{VERMELHO}">2027</span> acabou de ser exposto.</div></div>')
    elif t == "cta":
        c = (pol(36, 46, 170, 215, -5, "50% 12%", "a Cátia :)", k=1)
             + f'<div class="in" style="justify-content:flex-end">'
               f'<div class="hand" style="color:{MANTEIGA};font-size:46px;line-height:1">🔖 Guarda para mais tarde</div>'
               f'<div class="hand" style="color:{ROSA};font-size:24px;margin:2px 0">— e —</div>'
               f'<div class="dis" style="color:{BRANCO};font-size:28px">Segue {NOME}</div>'
               f'<div class="typ" style="color:{ROSA};margin-top:6px">para não perderes o perfil :)</div></div>')
    elif t == "mitos":
        rows = "".join(f'<div class="hand" style="font-size:22px;color:{PRETO};line-height:1.15;padding:2px 0"><span style="color:{VERMELHO}">✗</span> <span style="text-decoration:line-through;text-decoration-color:{VERMELHO};text-decoration-thickness:2px">{x}</span></div>' for x in s["itens"])
        c = (f'<div class="in" style="justify-content:center">'
             f'<div class="dis" style="color:{CASTANHO};font-size:36px;margin-bottom:12px">O que <span class="scrib">morre</span> em 2027:</div>'
             f'<div class="lined" style="transform:rotate(-1.2deg)">{rows}</div>'
             f'<div class="typ" style="color:{CASTANHO};margin-top:14px">{s["fecho"]}</div></div>')
    elif t == "sinais":
        rows = "".join(f'<div style="padding:4px 0;border-bottom:1px dashed rgba(242,214,211,.3)"><span class="hand" style="color:{MANTEIGA};font-size:23px">{a}.</span> <span class="typ" style="color:{ROSA};font-size:11px">{b}</span></div>' for a, b in s["itens"])
        c = (f'<div class="in" style="justify-content:center">'
             f'<div class="dis" style="color:{BRANCO};font-size:30px;margin-bottom:10px">O Instagram já classifica o teu conteúdo por:</div>{rows}'
             f'<div class="hand" style="color:{MANTEIGA};font-size:26px;margin-top:10px;transform:rotate(-2deg)">← este é o jogo de 2027</div></div>')
    elif t == "citacao":
        c = (pol(230, 30, 150, 190, 6, "50% 30%", "real ✓", 5, k=2)
             + f'<div class="in" style="justify-content:flex-end">'
               f'<div class="note" style="transform:rotate(-2deg);margin-bottom:16px;max-width:280px">'
               f'<div class="hand" style="font-size:26px;line-height:1.05">“A autenticidade tornou-se infinitamente reproduzível.”</div>'
               f'<div class="typ" style="font-size:10px;margin-top:6px">— {s["autor"]}</div></div>'
               f'<div class="typ" style="color:{PRETO}">{s["texto"]}</div>'
               f'<div class="dis" style="color:{VERMELHO};font-size:25px;margin:6px 0">{s["destaque"]}</div>'
               f'<div class="hand" style="color:{CASTANHO};font-size:22px">{s["fecho"]}</div></div>')
    elif t == "texto":
        c = (f'<div class="in" style="justify-content:center">'
             f'<div class="hand" style="color:{ROSA};font-size:24px;transform:rotate(-3deg)">novidade!</div>'
             f'<div class="dis" style="color:{MANTEIGA};font-size:32px">Pela primeira vez, o teu seguidor também escolhe o algoritmo.</div>'
             f'<div class="typ" style="color:{ROSA};margin:14px 0">{s["texto"]}</div>'
             f'<div class="note" style="transform:rotate(1.5deg);align-self:flex-start"><span class="hand" style="font-size:27px">Clareza de nicho é a nova moeda.</span></div></div>')
    elif t == "anatomia":
        rows = "".join(f'<div style="display:flex;gap:10px;align-items:baseline;padding:3px 0"><span class="hand" style="color:{VERMELHO};font-size:21px;min-width:58px">slide {a}</span><span class="typ" style="color:{PRETO}">{b}</span></div>' if a != "Final" else f'<div style="display:flex;gap:10px;align-items:baseline;padding:3px 0"><span class="hand" style="color:{VERMELHO};font-size:21px;min-width:58px">final</span><span class="typ" style="color:{PRETO}">{b}</span></div>' for a, b in s["itens"])
        c = (f'<div class="in" style="justify-content:center">'
             f'<div class="dis" style="color:{CASTANHO};font-size:34px;margin-bottom:12px">Anatomia de um post para <span class="scrib">2027</span></div>'
             f'<div class="lined" style="transform:rotate(.8deg)">{rows}</div>'
             f'<div class="hand" style="color:{CASTANHO};font-size:22px;margin-top:12px">{s["fecho"]}</div></div>')
    else:  # lista
        escuro = not f["claro"]
        cor_t = MANTEIGA if escuro else CASTANHO
        cor_x = ROSA if escuro else PRETO
        rows = "".join(f'<div class="hand" style="color:{cor_x};font-size:23px;line-height:1.1;padding:2px 0"><span style="color:{f["destaque"]}">→</span> {x}</div>' for x in s["itens"])
        foto_html = ""
        if i == 1:
            foto_html = pol(250, 26, 135, 170, 7, "50% 18%", "", 4, k=1)
        intro = f'<div class="typ" style="color:{cor_x};margin:10px 0 6px">{s["intro"]}</div>' if s.get("intro") else ""
        fs = 19 if i == 7 else 23
        rows = rows.replace("font-size:23px", f"font-size:{fs}px")
        c = (foto_html + f'<div class="in" style="justify-content:flex-end">'
             f'<div class="dis" style="color:{cor_t};font-size:{31 if i != 1 else 29}px;{"max-width:220px" if i == 1 else ""}">{s["titulo"]}</div>'
             f'{intro}{rows}</div>')
    return fundo + c, f


ESTILOS = [
    ("editorial", "Editorial com foto", ed_slide, ED_CSS, "family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:wght@400;500;600", "ed"),
    ("so-texto", "Só texto, letra grande", st_slide, ST_CSS, "family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=DM+Sans:wght@400;500", "st"),
    ("colagem", "Colagem / scrapbook", co_slide, CO_CSS, "family=Caveat:wght@500;600;700&family=DM+Serif+Display&family=Special+Elite&family=DM+Sans:wght@400;500", "co"),
]


def main():
    import json
    foto_uri = json.dumps([foto_data_uri(Path(a)) for a in sys.argv[1:4]])
    for slug, nome, fn, css, fontes, cls in ESTILOS:
        partes = []
        for i, s in enumerate(SLIDES):
            corpo, f = fn(i, s)
            ui = barra(i, f) + (seta(f) if i < TOTAL - 1 else "")
            partes.append(f'<div class="slide {cls}">{corpo}{ui}</div>')
        (AQUI / f"{slug}.html").write_text(moldura("".join(partes), fontes, css, foto_uri, nome), encoding="utf-8")
        print("ok", slug)


if __name__ == "__main__":
    main()

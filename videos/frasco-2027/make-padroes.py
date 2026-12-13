import math, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 30, 15
SWITCH = 0.6  # segundos por fundo
D, OUT = sys.argv[1], sys.argv[2]
random.seed(11); np.random.seed(11)

# Paleta do guia de estilo (carrosséis Tay)
CAST = (0x3B, 0x24, 0x18); VERM = (0x5E, 0x14, 0x20); BORDO = (0x7A, 0x26, 0x33)
PRETO = (0x15, 0x0F, 0x0D); BRANCO = (0xFF, 0xFF, 0xFF); CREME = (0xF1, 0xEC, 0xE4)
ROSA = (0xF2, 0xD6, 0xD3); ROSAF = (0xE7, 0x7F, 0xA8); MANT = (0xF7, 0xE5, 0x9B)
TXT = (0x3A, 0x24, 0x14)

S = 2  # supersampling
def canvas(bg): return Image.new("RGB", (W*S, H*S), bg)
def fin(im): return im.resize((W, H), Image.LANCZOS)

def heart_pts(cx, cy, r):
    pts = []
    for i in range(80):
        t = 2*math.pi*i/80
        x = 16*math.sin(t)**3; y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx + x*r/16, cy - y*r/16))
    return pts

def p_bolinhas():
    im = canvas(ROSA); d = ImageDraw.Draw(im); g = 150*S; r = 30*S
    for j in range(-1, H*S//g + 2):
        for i in range(-1, W*S//g + 2):
            x = i*g + (g//2 if j % 2 else 0); y = j*g
            d.ellipse([x-r, y-r, x+r, y+r], fill=VERM)
    return fin(im)

def p_vichy():
    a = np.zeros((H, W, 3), np.float32); a[:] = MANT
    band = 72
    vx = ((np.arange(W)//band) % 2 == 0)[None, :]; hy = ((np.arange(H)//band) % 2 == 0)[:, None]
    k = (vx.astype(np.float32) + hy.astype(np.float32)) * 0.42
    a = a*(1-k[..., None]) + np.array(CAST, np.float32)*k[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def p_riscas():
    im = canvas(BRANCO); d = ImageDraw.Draw(im); w = 70*S
    for x in range(0, W*S, 2*w): d.rectangle([x, 0, x+w-1, H*S], fill=VERM)
    return fin(im)

def p_tabuleiro():
    im = canvas(CREME); d = ImageDraw.Draw(im); g = 135*S
    for j in range(H*S//g + 1):
        for i in range(W*S//g + 1):
            if (i+j) % 2: d.rectangle([i*g, j*g, (i+1)*g-1, (j+1)*g-1], fill=PRETO)
    return fin(im)

def p_coracoes():
    im = canvas(ROSA); d = ImageDraw.Draw(im); g = 170*S
    for j in range(-1, H*S//g + 2):
        for i in range(-1, W*S//g + 2):
            x = i*g + (g//2 if j % 2 else 0); y = j*g
            d.polygon(heart_pts(x, y, 34*S), fill=VERM if (i+j) % 3 else ROSAF)
    return fin(im)

def p_arlequim():
    im = canvas(ROSA); d = ImageDraw.Draw(im); w, h = 180*S, 260*S
    for j in range(-1, H*S//h + 2):
        for i in range(-1, W*S//w + 2):
            cx = i*w + (w//2 if j % 2 else 0); cy = j*h//2*1 + j*h//2
            cy = j*(h//2)
            col = BORDO if (i + j) % 2 == 0 else ROSA
            if col == ROSA: continue
            d.polygon([(cx, cy-h//2), (cx+w//2, cy), (cx, cy+h//2), (cx-w//2, cy)], fill=col)
    return fin(im)

def p_leques():
    im = canvas(VERM); d = ImageDraw.Draw(im); r = 90*S
    for j in range(-1, int(H*S/(r*0.5)) + 2):
        y = j*r*0.5
        for i in range(-1, W*S//(2*r) + 2):
            x = i*2*r + (r if j % 2 else 0)
            for k, rr in enumerate([r, r*0.78, r*0.56, r*0.34]):
                d.pieslice([x-rr, y-rr, x+rr, y+rr], 180, 360, fill=MANT if k % 2 == 0 else VERM)
    return fin(im)

def p_margaridas():
    im = canvas(MANT); d = ImageDraw.Draw(im); g = 200*S
    for j in range(-1, H*S//g + 2):
        for i in range(-1, W*S//g + 2):
            x = i*g + (g//2 if j % 2 else 0); y = j*g
            for p in range(8):
                a = p*math.pi/4; px, py = x + math.cos(a)*30*S, y + math.sin(a)*30*S
                d.ellipse([px-19*S, py-19*S, px+19*S, py+19*S], fill=BRANCO)
            d.ellipse([x-17*S, y-17*S, x+17*S, y+17*S], fill=CAST)
    return fin(im)

def p_diagonais():
    a = np.zeros((H, W, 3), np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    m = ((xx + yy) // 60) % 2 == 0
    a[m] = CAST; a[~m] = ROSA
    return Image.fromarray(a)

def p_tartan():
    a = np.zeros((H, W, 3), np.float32); a[:] = VERM
    def bands(n, period, specs):
        mask = np.zeros((n, 3)); alpha = np.zeros(n)
        pos = np.arange(n) % period
        for (s0, s1, col, al) in specs:
            sel = (pos >= s0) & (pos < s1); mask[sel] = col; alpha[sel] = al
        return mask, alpha
    specs = [(0, 70, PRETO, .55), (120, 132, MANT, .9), (180, 196, PRETO, .7)]
    cx, ax = bands(W, 260, specs); cy, ay = bands(H, 260, specs)
    a = a*(1-ax[None, :, None]) + cx[None, :, :]*ax[None, :, None]
    a = a*(1-0.5*ay[:, None, None]) + cy[:, None, :]*0.5*ay[:, None, None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def p_riscas_h():
    im = canvas(ROSA); d = ImageDraw.Draw(im); w = 46*S
    for y in range(0, H*S, 3*w): d.rectangle([0, y, W*S, y+w-1], fill=BRANCO)
    for y in range(w*3//2, H*S, 3*w): d.rectangle([0, y-5*S, W*S, y+5*S], fill=ROSAF)
    return fin(im)

PATTERNS = [p_bolinhas(), p_vichy(), p_riscas(), p_tabuleiro(), p_coracoes(), p_arlequim(),
            p_leques(), p_margaridas(), p_diagonais(), p_tartan(), p_riscas_h()]
# grão leve em todos
PATTERNS = [Image.fromarray(np.clip(np.asarray(p, np.float32) + np.random.normal(0, 4, (H, W, 1)), 0, 255).astype(np.uint8)) for p in PATTERNS]

# ---------- etiqueta de tecido remendado ----------
LW, LH = 920, 1220
pad = 80
lab = Image.new("RGBA", (LW + 2*pad, LH + 2*pad), (0, 0, 0, 0))
# contorno desfiado
def jag(p0, p1, step=6, amp=5):
    L = math.dist(p0, p1); n = int(L // step); out = []
    nx, ny = -(p1[1]-p0[1])/L, (p1[0]-p0[0])/L
    for i in range(n):
        t = i/n; o = random.uniform(-amp, amp*0.6)
        out.append((p0[0]+(p1[0]-p0[0])*t + nx*o, p0[1]+(p1[1]-p0[1])*t + ny*o))
    return out
c = [(pad, pad), (pad+LW, pad+6), (pad+LW-4, pad+LH), (pad+6, pad+LH-4)]
poly = []
for i in range(4): poly += jag(c[i], c[(i+1) % 4])
mask = Image.new("L", lab.size, 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(0.8))
# sombra
sh = mask.filter(ImageFilter.GaussianBlur(26)).point(lambda p: int(p*0.55))
shadow = Image.new("RGBA", lab.size, (20, 10, 6, 0)); shadow.putalpha(sh)
lab.alpha_composite(shadow, (12, 26))
# linho
LWp, LHp = lab.size
base = np.array((233, 226, 212), np.float32)
cl = np.zeros((LHp, LWp, 3), np.float32); cl[:] = base
cl += np.random.normal(0, 6, (LHp, LWp, 1))
rowv = np.random.normal(0, 5, (LHp, 1, 1)); colv = np.random.normal(0, 5, (1, LWp, 1))
cl += rowv + colv
cl += (np.sin(np.arange(LWp)*2.2)[None, :, None] + np.sin(np.arange(LHp)*2.2)[:, None, None]) * 2.5
yy = np.linspace(-1, 1, LHp)[:, None]; xx = np.linspace(-1, 1, LWp)[None, :]
cl *= (1 - 0.08*(xx**6 + yy**6))[..., None]
cloth = Image.fromarray(cl.clip(0, 255).astype(np.uint8)).convert("RGBA")
cloth.putalpha(mask)
lab.alpha_composite(cloth)
d = ImageDraw.Draw(lab)
# fios soltos na borda
for _ in range(140):
    i = random.randrange(len(poly)); x, y = poly[i]
    cx_, cy_ = pad+LW/2, pad+LH/2; vx, vy = x-cx_, y-cy_; n = math.hypot(vx, vy)
    l = random.uniform(4, 12)
    d.line([(x, y), (x+vx/n*l+random.uniform(-2, 2), y+vy/n*l+random.uniform(-2, 2))], fill=(222, 213, 196, 230), width=1)
# bainha dobrada (sombra interior)
d.rounded_rectangle([pad+16, pad+18, pad+LW-18, pad+LH-18], 10, outline=(212, 203, 186, 255), width=3)
# pesponto torcido (fio cru grosso)
def stitch(p0, p1):
    L = math.dist(p0, p1); n = int(L // 30); ang = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
    for i in range(n):
        t = (i + 0.5)/n
        x = p0[0]+(p1[0]-p0[0])*t + random.uniform(-1.5, 1.5); y = p0[1]+(p1[1]-p0[1])*t + random.uniform(-1.5, 1.5)
        a = ang + 0.5; l = 13
        dx, dy = math.cos(a)*l, math.sin(a)*l
        d.line([(x-dx+1.5, y-dy+2.5), (x+dx+1.5, y+dy+2.5)], fill=(160, 146, 124, 200), width=9)
        d.line([(x-dx, y-dy), (x+dx, y+dy)], fill=(246, 240, 228, 255), width=8)
        d.line([(x-dx*0.6, y-dy*0.6-2), (x+dx*0.3, y+dy*0.3-2)], fill=(255, 252, 245, 255), width=2)
ins = 52
sc = [(pad+ins, pad+ins), (pad+LW-ins, pad+ins+4), (pad+LW-ins-3, pad+LH-ins), (pad+ins+4, pad+LH-ins-3)]
for i in range(4): stitch(sc[i], sc[(i+1) % 4])

# ---------- texto manuscrito ----------
FH = f"{D}/PatrickHand.ttf"
def hand_line(dr, x, y, txt, size, col):
    f = ImageFont.truetype(FH, size)
    for ch in txt:
        jx, jy = random.uniform(-1.2, 1.2), random.uniform(-2.5, 2.5)
        s = ImageFont.truetype(FH, int(size * random.uniform(0.95, 1.06)))
        dr.text((x + jx, y + jy + (size - s.size)*0.7), ch, font=s, fill=col + (255,))
        x += f.getlength(ch) * 1.06 + 1.5
    return x
def wlen(txt, size): return ImageFont.truetype(FH, size).getlength(txt) * 1.06 + 1.5*len(txt)
def wrap(txt, size, maxw):
    out, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if wlen(t, size) <= maxw: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out

tl = Image.new("RGBA", lab.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
x0 = pad + 110; maxw = LW - 220; y = pad + 150
title = "UMA IDEIA PARA 2027:"
ts = 66; tw = wlen(title, ts); tx = pad + (LW - tw)/2
hand_line(td, tx, y, title, ts, VERM)
pts = [(tx - 10 + k*(tw+20)/40, y + ts + 14 + math.sin(k/6)*2 - k*0.12) for k in range(41)]
td.line(pts, fill=VERM + (255,), width=4, joint="curve")
y += 150
items = ["COMEÇA JANEIRO COM UM FRASCO VAZIO.",
         "TODAS AS SEMANAS, JUNTA UM PAPELINHO COM ALGO BONITO QUE ACONTECEU.",
         "A 31 DE DEZEMBRO, ESVAZIA O FRASCO E LÊ TODAS AS TUAS NOTAS."]
bs = 47; lh = 66
for it in items:
    td.ellipse([x0 - 8, y + 28, x0 + 2, y + 38], fill=TXT + (255,))
    for ln in wrap(it, bs, maxw - 40):
        hand_line(td, x0 + 26, y, ln, bs, TXT); y += lh
    y += 26
y += 30
ay = y + 32
td.line([(x0 - 22, ay), (x0 + 18, ay - 2)], fill=VERM + (255,), width=4)
td.line([(x0 + 4, ay - 14), (x0 + 20, ay - 2), (x0 + 5, ay + 11)], fill=VERM + (255,), width=4, joint="curve")
for ln in wrap("E REDESCOBRES QUANTA BELEZA JÁ TINHAS ESQUECIDO.", 52, maxw - 40):
    hand_line(td, x0 + 36, y, ln, 52, VERM); y += 72
print("texto acaba em", y - pad, "de", LH)
# tinta um pouco esbatida, como caneta em tecido
tl = tl.filter(ImageFilter.GaussianBlur(0.6))
lab.alpha_composite(tl)
lab = lab.rotate(-1.2, resample=Image.BICUBIC, expand=True)
LX, LY = (W - lab.width)//2, (H - lab.height)//2 - 10

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
    "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
cache = {}
for fr in range(DUR * FPS):
    k = int(fr / FPS / SWITCH) % len(PATTERNS)
    if k not in cache:
        im = PATTERNS[k].convert("RGBA"); im.alpha_composite(lab, (LX, LY)); cache[k] = im.convert("RGB").tobytes()
    ff.stdin.write(cache[k])
ff.stdin.close(); ff.wait()
print("ok")

import math, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 30, 15
D = sys.argv[1]
OUT = sys.argv[2]

# Paleta da marca
ROSA = (0xF2, 0xD6, 0xD3)        # fundo
VERMELHO = (0x5E, 0x14, 0x20)      # vermelho escuro
CASTANHO = (0x3B, 0x24, 0x18)
CAST_TXT = (0x3A, 0x24, 0x14)
ROSA_FORTE = (0xE7, 0x7F, 0xA8)      # castanho
MANTEIGA = (0xF7, 0xE5, 0x9B)    # amarelo manteiga
MANTEIGA_ESC = (0xE3, 0xCC, 0x7C)

random.seed(7); np.random.seed(7)

def font(sz, w=300): return ImageFont.truetype(f"{D}/Poppins-{w}.ttf", sz)

# ---------- fundo rosa com leve grão ----------
bg = np.zeros((H, W, 3), np.float32); bg[:] = ROSA
yy = np.linspace(-1, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None, :]
bg *= (1 - 0.06 * (xx**2 + yy**2))[..., None]
bg += np.random.normal(0, 3, (H, W, 1))
BG = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))

# ---------- corações ----------
def heart_sprite(size, color):
    s = size * 4
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = []
    for i in range(200):
        t = 2 * math.pi * i / 200
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        pts.append((s/2 + x * s/36, s/2 - y * s/36 - s*0.03))
    d.polygon(pts, fill=color + (255,))
    return im.resize((size, size), Image.LANCZOS)

hearts = []
for _ in range(190):
    col = random.choices([VERMELHO, CASTANHO, ROSA_FORTE], [0.55, 0.25, 0.2])[0]
    sz = random.randint(18, 40)
    hearts.append(dict(spr=heart_sprite(sz, col), x=random.uniform(0, W), y=random.uniform(0, H),
                       v=random.uniform(18, 45), ph=random.uniform(0, 6.28),
                       amp=random.uniform(6, 18), rot=random.uniform(-30, 30),
                       rs=random.uniform(-15, 15), a=random.uniform(0.75, 1)))

# ---------- etiqueta de tecido ----------
LW, LH = 940, 1090
def make_label():
    pad = 60
    im = Image.new("RGBA", (LW + 2*pad, LH + 2*pad), (0, 0, 0, 0))
    # sombra
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad+10, pad+22, pad+LW+10, pad+LH+22], 26, fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    im.paste((70, 30, 30, 255), (0, 0), sh)
    # tecido
    cloth = np.zeros((LH, LW, 3), np.float32); cloth[:] = MANTEIGA
    cloth += np.random.normal(0, 5, (LH, LW, 1))
    weave = (np.sin(np.arange(LW) * 1.9)[None, :] + np.sin(np.arange(LH) * 1.9)[:, None]) * 3
    cloth += weave[..., None]
    yy = np.linspace(-1, 1, LH)[:, None]; xx = np.linspace(-1, 1, LW)[None, :]
    cloth *= (1 - 0.07 * (xx**4 + yy**4))[..., None]
    c = Image.fromarray(np.clip(cloth, 0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (LW, LH), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, LW-1, LH-1], 22, fill=255)
    # bainha dobrada
    dc = ImageDraw.Draw(c)
    dc.rounded_rectangle([14, 14, LW-15, LH-15], 18, outline=MANTEIGA_ESC, width=3)
    # pesponto
    inset = 46
    def stitch_line(p0, p1):
        L = math.dist(p0, p1); n = int(L // 34)
        for i in range(n):
            t0, t1 = i / n, (i + 0.62) / n
            a = (p0[0] + (p1[0]-p0[0])*t0, p0[1] + (p1[1]-p0[1])*t0)
            b = (p0[0] + (p1[0]-p0[0])*t1, p0[1] + (p1[1]-p0[1])*t1)
            dc.line([a, b], fill=CASTANHO, width=6)
            dc.line([(a[0]+1, a[1]+2), (b[0]+1, b[1]+2)], fill=(40, 24, 16), width=2)
    corners = [(inset, inset), (LW-inset, inset), (LW-inset, LH-inset), (inset, LH-inset)]
    for i in range(4): stitch_line(corners[i], corners[(i+1) % 4])
    im.paste(c, (pad, pad), m)
    return im, pad
LABEL, LPAD = make_label()
LX, LY = (W - LW) // 2 - LPAD, (H - LH) // 2 - LPAD - 20

# ---------- texto ----------
blocks = [
    ("title", "UMA IDEIA PARA 2027:"),
    ("b", "Começa janeiro com um frasco vazio."),
    ("b", "Todas as semanas, junta um papelinho com algo bonito que aconteceu."),
    ("b", "A 31 de dezembro, esvazia o frasco e lê todas as tuas notas."),
    ("end", "E redescobres quanta beleza já tinhas esquecido."),
]
def wrap(txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

FT, FB, FE = font(60, 700), font(42), font(46, 700)
x0 = LX + LPAD + 105; maxw = LW - 210
layers = []  # (img, x, y)
y = LY + LPAD + 140
for kind, txt in blocks:
    f = FT if kind == "title" else FE if kind == "end" else FB
    col = CAST_TXT if kind == "b" else VERMELHO
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if kind == "title":
        tw = f.getlength(txt); tx = (W - tw) / 2
        d.text((tx, y), txt, font=f, fill=col)
        d.line([(tx - 6, y + 92), (tx + tw + 6, y + 88)], fill=col, width=5)
        y += 150
    else:
        ind = 50
        lines = wrap(txt, f, maxw - ind)
        if kind == "end":
            ay = y + f.size*0.58
            d.line([(x0-8, ay), (x0+34, ay)], fill=col, width=5)
            d.line([(x0+20, ay-13), (x0+36, ay), (x0+20, ay+13)], fill=col, width=5, joint="curve")
        else:
            d.text((x0, y), "•", font=f, fill=ROSA_FORTE)
        for ln in lines:
            d.text((x0 + ind, y), ln, font=f, fill=col); y += int(f.size * 1.38)
        y += 34 if kind != "end" else 0
        if kind == "b" and blocks.index((kind, txt)) == 3: y += 26
    layers.append(lay)

starts = [0.8, 2.2, 3.9, 6.1, 8.6]
def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
    "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

for fr in range(DUR * FPS):
    t = fr / FPS
    im = BG.copy().convert("RGBA")
    for h in hearts:
        yy_ = (h["y"] + h["v"] * t) % (H + 60) - 30
        xx_ = h["x"] + h["amp"] * math.sin(t * 0.9 + h["ph"])
        spr = h["spr"].rotate(h["rot"] + h["rs"] * math.sin(t * 0.7 + h["ph"]), expand=True, resample=Image.BICUBIC)
        if h["a"] < 1:
            a = spr.split()[3].point(lambda p, k=h["a"]: int(p * k)); spr.putalpha(a)
        im.alpha_composite(spr, (int(xx_ - spr.width/2), int(yy_ - spr.height/2)))
    # etiqueta entra com leve zoom
    e = ease(t / 0.7)
    lab = LABEL
    if e < 1:
        s = 0.92 + 0.08 * e
        lab = LABEL.resize((int(LABEL.width*s), int(LABEL.height*s)), Image.BICUBIC)
        a = lab.split()[3].point(lambda p: int(p * e)); lab.putalpha(a)
    im.alpha_composite(lab, (LX + (LABEL.width - lab.width)//2, LY + (LABEL.height - lab.height)//2))
    for lay, st in zip(layers, starts):
        k = ease((t - st) / 0.6)
        if k <= 0: continue
        if k < 1:
            l2 = lay.copy(); l2.putalpha(lay.split()[3].point(lambda p: int(p * k)))
            im.alpha_composite(l2, (0, int(14 * (1 - k))))
        else:
            im.alpha_composite(lay)
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("ok")

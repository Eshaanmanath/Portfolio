"""
Generates the 8-bit assets used by the portfolio into assets/art/.
Run from the project root:  python3 tools/make-assets.py   (needs Pillow)
"""
from PIL import Image, ImageEnhance
import os

IMG = "assets/img"
OUT = "assets/art"
os.makedirs(OUT, exist_ok=True)

SAND = (216, 203, 179)
INK = (30, 30, 28)

# ----------------------------------------------------------------- sprites
PAL = {
    "S": "#d8cbb3", "s": "#b5a88c", "D": "#14130f", "K": "#2d2b27",
    "P": "#f2c4d0", "p": "#e8a3b6", "G": "#bcd5c3", "L": "#cfc7ea",
    "B": "#f0dcae", "b": "#e3c585", "W": "#fbf7ee", "C": "#b9d2e6",
}

def svg_from_grid(grid, name, scale=1):
    h = len(grid)
    w = max(len(r) for r in grid)
    rects = []
    for y, row in enumerate(grid):
        x = 0
        while x < len(row):
            ch = row[x]
            if ch == "." or ch not in PAL:
                x += 1
                continue
            e = x + 1
            while e < len(row) and row[e] == ch:
                e += 1
            rects.append(f'<rect x="{x}" y="{y}" width="{e - x}" height="1" fill="{PAL[ch]}"/>')
            x = e
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * scale}" height="{h * scale}" '
           f'shape-rendering="crispEdges">' + "".join(rects) + "</svg>")
    open(f"{OUT}/{name}.svg", "w").write(svg)

def canvas(w, h):
    return [["."] * w for _ in range(h)]

def rect(g, x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= y < len(g) and 0 <= x < len(g[0]):
                g[y][x] = ch

def dot(g, x, y, ch):
    if 0 <= y < len(g) and 0 <= x < len(g[0]):
        g[y][x] = ch

def out(g):
    return ["".join(r) for r in g]

# laptop with code on screen
g = canvas(28, 18)
rect(g, 3, 0, 24, 13, "S")
rect(g, 5, 2, 22, 11, "D")
rect(g, 6, 3, 9, 3, "P");  rect(g, 11, 3, 16, 3, "L")
rect(g, 8, 5, 13, 5, "G"); rect(g, 15, 5, 19, 5, "B")
rect(g, 6, 7, 7, 7, "B");  rect(g, 9, 7, 14, 7, "P"); rect(g, 16, 7, 18, 7, "C")
rect(g, 8, 9, 10, 9, "L"); rect(g, 12, 9, 15, 9, "G")
rect(g, 0, 14, 27, 14, "S")
rect(g, 0, 15, 27, 16, "s")
rect(g, 11, 14, 16, 14, "s")
rect(g, 2, 17, 25, 17, "K")
svg_from_grid(out(g), "laptop")

# blinking cursor block for the laptop screen
svg_from_grid(out([list("WW"), list("WW"), list("WW")]), "cursor-block")

# mug
mug = [
    ".SSSSSSSS....",
    ".WWWWWWWW.SSS",
    ".WWWWWWWW.S.S",
    ".WWWWWWWW.S.S",
    ".WWWWWWWW.SSS",
    ".WWWWWWWW....",
    "..WWWWWW.....",
    "..WWWWWW.....",
    ".ssssssssss..",
]
svg_from_grid(mug, "mug")

# steam wisp
svg_from_grid([".W...", "W....", ".W...", "..W..", ".W...", "W...."], "steam")

# pointer arrow (pink)
arrow = """D.........
DD........
DPD.......
DPPD......
DPPPD.....
DPPPPD....
DPPPPPD...
DPPPPPPD..
DPPPPPPPD.
DPPPPDDDDD
DPPDPD....
DPD.DPD...
DD..DPD...
D....DPD..
.....DPD..
......DD..""".split("\n")
svg_from_grid(arrow, "arrow")

# heart
heart = [".PP...PP.", "PWPP.PPPP", "PPPPPPPPP", "PPPPPPPPP", ".PPPPPPp.", "..PPPPp..", "...PPp...", "....p...."]
svg_from_grid(heart, "heart")

# sparkles
def plus(ch, arm=3):
    n = arm * 2 + 1
    g = canvas(n, n)
    for i in range(n):
        dot(g, arm, i, ch); dot(g, i, arm, ch)
    dot(g, arm, arm, "W")
    return out(g)
svg_from_grid(plus("S"), "sparkle-sand")
svg_from_grid(plus("P"), "sparkle-pink")
svg_from_grid(plus("L", 2), "sparkle-lavender")

# graduation cap
g = canvas(18, 11)
for y, (a, b) in enumerate([(8, 9), (6, 11), (3, 14), (1, 16), (3, 14)]):
    rect(g, a, y, b, y, "S")
rect(g, 5, 5, 12, 8, "s")
rect(g, 5, 5, 12, 5, "K")
rect(g, 16, 4, 16, 8, "P"); rect(g, 15, 9, 17, 10, "P")
svg_from_grid(out(g), "cap")

# briefcase
g = canvas(15, 12)
rect(g, 4, 0, 10, 0, "S"); rect(g, 4, 1, 4, 2, "S"); rect(g, 10, 1, 10, 2, "S")
rect(g, 0, 2, 14, 10, "B")
rect(g, 0, 10, 14, 10, "b")
rect(g, 0, 5, 14, 5, "b")
rect(g, 6, 4, 8, 7, "S"); rect(g, 7, 5, 7, 6, "D")
svg_from_grid(out(g), "briefcase")

# game cartridge
g = canvas(14, 17)
rect(g, 1, 0, 12, 14, "S")
rect(g, 0, 2, 13, 14, "S")
rect(g, 3, 2, 10, 8, "D")
rect(g, 4, 3, 9, 7, "K")
for (x, y) in [(5, 4), (8, 4), (4, 5), (9, 5), (5, 6), (6, 6), (7, 6), (8, 6)]:
    dot(g, x, y, "P")
rect(g, 2, 10, 11, 12, "s")
rect(g, 3, 15, 10, 16, "s")
for x in (4, 6, 8):
    rect(g, x, 15, x, 16, "D")
svg_from_grid(out(g), "cartridge")


# hand-drawn Figma logo (the photographic one turns to mush at this size)
FIG = {"r": "#f4876c", "c": "#f9a8a0", "u": "#b997f2", "a": "#7ccdf2", "g": "#7ad9a8"}
PAL.update(FIG)
g = canvas(12, 18)
rect(g, 0, 0, 5, 5, "r"); rect(g, 6, 0, 11, 5, "c")
rect(g, 0, 6, 5, 11, "u"); rect(g, 6, 6, 11, 11, "a")
rect(g, 0, 12, 5, 17, "g")
for (x, y) in [(0, 0), (11, 0), (0, 17), (5, 17), (0, 12), (11, 6), (11, 11)]:
    dot(g, x, y, ".")
for (x, y) in [(10, 7), (10, 10), (11, 7), (11, 10), (11, 8), (11, 9)]:
    pass
svg_from_grid(out(g), "figma")

# little walker: 2-frame sprite sheet (12 x 14 each)
def walker(frame):
    g = canvas(12, 14)
    rect(g, 3, 0, 8, 1, "D")            # hair
    rect(g, 3, 2, 8, 5, "S")            # face
    dot(g, 4, 3, "D"); dot(g, 7, 3, "D")
    rect(g, 2, 6, 9, 10, "P")           # hoodie
    rect(g, 1, 7, 1, 9, "p"); rect(g, 10, 7, 10, 9, "p")
    if frame == 0:
        rect(g, 3, 11, 5, 13, "K"); rect(g, 7, 11, 8, 12, "K")
    else:
        rect(g, 3, 11, 4, 12, "K"); rect(g, 6, 11, 8, 13, "K")
    return out(g)
a, b = walker(0), walker(1)
sheet = [ra + rb for ra, rb in zip(a, b)]
svg_from_grid(sheet, "walker")

# dune tiles (seamless, two layers)
import math
def dunes(name, w, h, base, amp, seed, color, shade):
    g = canvas(w, h)
    for x in range(w):
        t = x / w * math.tau
        top = base + amp * math.sin(t + seed) + amp * 0.45 * math.sin(2 * t + seed * 2.3)
        top = int(round(top))
        for y in range(h):
            if y == top:
                g[y][x] = shade
            elif y > top:
                g[y][x] = color
    return g
svg_from_grid(out(dunes("d1", 96, 16, 6, 3, 0.4, "K", "S")), "dunes-back")
svg_from_grid(out(dunes("d2", 96, 16, 9, 3, 2.1, "D", "s")), "dunes-front")


# cursors (drawn 2x so they're a usable size) and a tiny "EA_" favicon
svg_from_grid(arrow, "cursor", scale=2)
svg_from_grid([r.replace("P", "S") for r in arrow], "cursor-point", scale=2)

fav = canvas(16, 16)
rect(fav, 0, 0, 15, 15, "S")
for (x, y) in [(0, 0), (15, 0), (0, 15), (15, 15)]:
    dot(fav, x, y, ".")
E = ["EEE", "E..", "EE.", "E..", "EEE"]
A = [".E.", "E.E", "EEE", "E.E", "E.E"]
for dy in range(5):
    for dx in range(3):
        if E[dy][dx] == "E": dot(fav, 2 + dx, 4 + dy, "D")
        if A[dy][dx] == "E": dot(fav, 6 + dx, 4 + dy, "D")
rect(fav, 10, 8, 13, 8, "p")
svg_from_grid(out(fav), "favicon")
img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
for y, row in enumerate(out(fav)):
    for x, ch in enumerate(row):
        if ch in PAL:
            h = PAL[ch].lstrip("#")
            img.putpixel((x, y), tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,))
img.resize((64, 64), Image.NEAREST).save(f"{OUT}/favicon.png")

# ------------------------------------------------------ raster conversions
def pixelate(img, w):
    ratio = img.height / img.width
    small = img.resize((w, max(1, round(w * ratio))), Image.BOX)
    return small

# dithered portrait: sand on charcoal, four tones
p = Image.open(f"{IMG}/Profile.jpeg").convert("L")
p = p.crop((190, 90, 630, 780))                       # around the speaker
p = ImageEnhance.Contrast(p).enhance(1.25)
p = ImageEnhance.Brightness(p).enhance(1.08)
p = p.resize((140, round(140 * p.height / p.width)), Image.LANCZOS)
tones = [INK, (88, 84, 76), (156, 147, 130), SAND]
pal_img = Image.new("P", (1, 1))
flat = []
for t in tones:
    flat += list(t)
flat += [0] * (768 - len(flat))
pal_img.putpalette(flat)
dith = p.convert("RGB").quantize(palette=pal_img, dither=Image.FLOYDSTEINBERG)
dith.convert("RGB").save(f"{OUT}/profile-dither.png")

# tech logos -> 8-bit, softened toward sand so they sit in the palette
for name in ["html5", "css3", "bootstrap", "tailwind"]:
    im = Image.open(f"{IMG}/{name}.png").convert("RGBA")
    im = im.resize((30, 30), Image.BOX)
    alpha = im.split()[3].point(lambda a: 255 if a > 110 else 0)
    rgb = im.convert("RGB").quantize(colors=8, dither=Image.NONE).convert("RGB")
    soft = Image.blend(rgb, Image.new("RGB", rgb.size, SAND), 0.16)
    soft.putalpha(alpha)
    soft.save(f"{OUT}/{name}-px.png")

# social icons -> sand silhouettes
def silhouette(name, size, luminance=False):
    im = Image.open(f"{IMG}/{name}.png").convert("RGBA").resize((size, size), Image.BOX)
    r, g_, b, a = im.split()
    if luminance:
        mask = im.convert("L").point(lambda v: 255 if v > 150 else 0)
        mask = Image.composite(mask, Image.new("L", im.size, 0), a.point(lambda v: 255 if v > 120 else 0))
    else:
        mask = a.point(lambda v: 255 if v > 120 else 0)
    out_im = Image.new("RGBA", im.size, SAND + (0,))
    out_im.putalpha(mask)
    out_im.save(f"{OUT}/{name}-px.png")
silhouette("github", 24, luminance=True)
silhouette("linkedin", 22)
silhouette("mail", 22)
silhouette("insta", 22)

# organisation logos -> sand
for name, w in [("IBM_logo", 120), ("TinkerHub", 150)]:
    im = Image.open(f"{IMG}/{name}.png").convert("RGBA")
    im = pixelate(im, w)
    a = im.split()[3].point(lambda v: 255 if v > 110 else 0)
    flat_im = Image.new("RGBA", im.size, SAND + (0,))
    flat_im.putalpha(a)
    flat_im.save(f"{OUT}/{name}-px.png")

# college crest: sand sticker with dark line work
im = Image.open(f"{IMG}/Clg Logo.png").convert("L")
im = im.resize((96, round(96 * im.height / im.width)), Image.BOX)
im = im.point(lambda v: 255 if v > 150 else 0)
sticker = Image.new("RGB", im.size, INK)
sand = Image.new("RGB", im.size, SAND)
sticker = Image.composite(sand, sticker, im)
sticker.save(f"{OUT}/college-px.png")

# project thumbnails -> 8-bit
for name in ["kanbanify", "eduhub", "secretus"]:
    im = Image.open(f"{IMG}/{name}.png").convert("RGBA")
    bg = Image.new("RGBA", im.size, INK + (255,))
    im = Image.alpha_composite(bg, im).convert("RGB")
    sm = im.resize((128, round(128 * im.height / im.width)), Image.BOX)
    sm = sm.quantize(colors=14, dither=Image.NONE).convert("RGB")
    sm.save(f"{OUT}/{name}-px.png")

print("assets written to", OUT)
print(sorted(os.listdir(OUT)))

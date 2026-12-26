# Draws the pictures of this skin: uv run --no-project --with pillow python make.py .
import random, sys
from PIL import Image, ImageDraw
out = sys.argv[1] + "/"; random.seed(4)
def save(im, name, k=1): im.resize((im.width * k, im.height * k), 0).quantize(64).save(out + name) if im.mode == "RGB" else im.resize((im.width * k, im.height * k), 0).save(out + name)
def art(rows, colours):
    im = Image.new("RGBA", (max(map(len, rows)), len(rows)))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c in colours: im.putpixel((x, y), colours[c])
    return im
def stack(ims):
    im = Image.new("RGBA", (ims[0].width, sum(i.height for i in ims))); y = 0
    for i in ims: im.paste(i, (0, y)); y += i.height
    return im

# the sky, 384 x 216 big dots
W, H = 384, 216; sky = Image.new("RGB", (W, H)); px = sky.load(); D = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
bands = [(6, 5, 20), (12, 8, 38), (24, 12, 60), (44, 16, 84), (74, 22, 102)]
for y in range(H):
    for x in range(W):
        v = (y / H) ** 1.7 * (len(bands) - 1); i = int(v); px[x, y] = bands[min(i + ((v - i) * 16 > D[y % 4][x % 4]), len(bands) - 1)]
for _ in range(230): px[random.randrange(W), random.randrange(H - 40)] = random.choice([(255, 255, 255), (150, 160, 220), (90, 90, 150), (255, 220, 150)])
d = ImageDraw.Draw(sky)
for y in range(-34, 35):      # a planet with a ring
    for x in range(-34, 35):
        if x * x + y * y <= 34 * 34:
            light = (-x * .7 - y * .7) / 34 + .25 + (.12 if (y + x // 6) % 11 < 4 else 0); c = [(60, 20, 90), (120, 30, 110), (200, 60, 110), (250, 130, 90), (255, 200, 120)]
            v = max(0, min(3.99, light * 4)); i = int(v); px[318 + x, 66 + y] = c[min(4, i + ((v - i) * 16 > D[y % 4][x % 4]))]
for x in range(-58, 59):
    for w, c in ((0, (255, 230, 170)), (2, (200, 140, 150)), (4, (140, 90, 150))):
        import math
        e = 1 - (x / (58 - w)) ** 2
        if e >= 0:
            for s in (-1, 1):
                y = int(s * math.sqrt(e) * (11 - w)) + int(-x * .22)
                if s > 0 or abs(x) > 33: px[318 + x, 66 + y] = c
save(sky, "sky.png", 5)

K = {"w": (240, 244, 255, 255), "g": (150, 160, 190, 255), "d": (80, 86, 120, 255), "r": (255, 60, 80, 255), "b": (70, 200, 255, 255), "y": (255, 220, 70, 255), "o": (255, 130, 40, 255), "G": (90, 240, 120, 255), "p": (190, 110, 255, 255), "k": (24, 20, 40, 255)}
ship = ["......................", "....rr................", "....rrr...............", "....rwwr..............", "....gwwwwwwww.........", "..ddgwwwwwbbwww.......", "..ddgwwwwwbbbwwwwr....", "..ddgggggggggggggrr...", "..ddggggggggggggr.....", "....grrg..............", "....rrr...............", "....rr................"]
flames = [["oo", "yo", "yo", "oo"], ["oyo", "oyy", "oyy", ".yo"], [".o", "oy", "yy", "oo"]]
frames = []
for f in flames:
    im = Image.new("RGBA", (28, 12)); im.paste(art(ship, K), (5, 0)); fl = art(f, K); im.paste(fl, (7 - fl.width, 5)); frames.append(im)
save(stack(frames), "ship.png")
ufo = [".......bbbb.......", ".....bbwwbbb......", "....bbwwbbbbb.....", "..gggggggggggggg..", ".wwwwwwwwwwwwwwww.", "gg%sgg", "..dddddddddddddd..", "....dd......dd...."]
save(stack([art([r % ("".join("yr"[(k + n) % 2] * 2 for k in range(7))) if "%" in r else r for r in ufo], K) for n in (0, 1)]), "ufo.png")
inv = [["....pppp....", "..pppppppp..", ".pppwwwwppp.", ".ppwwkkwwpp.", ".ppwwkkwwpp.", ".pppwwwwppp.", ".pppppppppp.", ".pp.pp.pp.p.", ".p..p...p.p.", "....p......."], ["............", "....pppp....", "..pppppppp..", ".pppwwwwppp.", ".ppwwwkkwpp.", ".ppwwwkkwpp.", ".pppwwwwppp.", ".pppppppppp.", ".p.pp.pp.pp.", ".p.p...p..p."]]
def fleet(im): 
    a = Image.new("RGBA", (5 * 17, 10))
    for k in range(5): a.paste(im, (k * 17, 0))
    return a
save(stack([fleet(art(i, K)) for i in inv]), "jellies.png")

# app pictures: game cartridges, 80 x 45 big dots
def cart(name, body, dark, symbol, k):
    im = Image.new("RGBA", (80, 45)); q = ImageDraw.Draw(im)
    q.rounded_rectangle((2, 1, 77, 44), 3, fill=dark); q.rounded_rectangle((2, 1, 77, 41), 3, fill=body)
    for x in range(6, 74, 4): q.line((x, 3, x, 5), fill=dark)
    q.rectangle((9, 8, 70, 38), fill=(20, 16, 36)); q.rectangle((10, 9, 69, 37), outline=dark)
    s = art(symbol, K).resize((len(symbol[0]) * k, len(symbol) * k), 0); im.paste(s, (40 - s.width // 2, 23 - s.height // 2), s); save(im, name, 8)
play = ["rrrrrrrrrrr", "rrrrwrrrrrr", "rrrrwwrrrrr", "rrrrwwwrrrr", "rrrrwwrrrrr", "rrrrwrrrrrr", "rrrrrrrrrrr"]
film = ["wkwkwkwkwkw", "wwwwwwwwwww", "wrrrrrrrrrw", "wrrrwrrrrrw", "wrrrwwrrrrw", "wrrrwrrrrrw", "wrrrrrrrrrw", "wwwwwwwwwww", "wkwkwkwkwkw"]
gem = ["....b....", "...bbb...", "..bbwbb..", ".bbbwwbb.", "bbbbwwwbb", ".bbbwwbb.", "..bbwbb..", "...bbb...", "....b...."]
fin = [".....b.....", "....bbb....", "....b.b....", "...bb.bb...", "...b.b.b...", "..bb.b.bb..", "..b.bbb.b..", ".bb.bbb.bb.", ".bbbbbbbbb."]
tv = ["..g.....g..", "...g...g...", "....g.g....", "ggggggggggg", "gbbbbbbbg.g", "gbwbbbbbgyg", "gbbbbbbbg.g", "gbbbbbbbgyg", "ggggggggggg", "..d.....d.."]
note = ["...GGGGGG", "...GGGGGG", "...G....G", "...G....G", "...G....G", ".GGG..GGG", "GGGG.GGGG", "GGGG.GGGG", ".GG...GG."]
cart("youtube.png", (190, 40, 60), (110, 20, 44), play, 3); cart("films.png", (150, 34, 46), (84, 16, 34), film, 2); cart("stremio.png", (92, 70, 190), (54, 38, 120), gem, 3)
cart("jellyfin.png", (40, 110, 170), (22, 62, 110), fin, 3); cart("tv.png", (90, 96, 130), (50, 54, 84), tv, 2); cart("music.png", (40, 130, 80), (20, 80, 54), note, 3)

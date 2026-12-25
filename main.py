"""Wordless picture: a proud cat beside the flowerpot it definitely knocked over."""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2  # supersample, then downscale to 1024x1024
W = 1024 * S


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def main():
    random.seed(7)
    img = Image.new("RGB", (W, W), (250, 238, 214))
    d = ImageDraw.Draw(img, "RGBA")

    # wall / floor
    d.rectangle(box(0, 0, 1024, 700), fill=(250, 238, 214))
    d.rectangle(box(0, 700, 1024, 1024), fill=(196, 141, 96))
    for y in range(730, 1024, 58):
        d.line([sc(0), sc(y), sc(1024), sc(y)], fill=(176, 122, 80), width=sc(3))
    d.rectangle(box(0, 688, 1024, 706), fill=(232, 214, 182))

    # window light patch + picture frame, crooked
    d.polygon([(sc(90), sc(90)), (sc(360), sc(90)), (sc(300), sc(690)), (sc(40), sc(690))],
              fill=(255, 248, 224, 110))
    frame = [(700, 110), (930, 140), (905, 330), (678, 300)]
    d.polygon([(sc(x), sc(y)) for x, y in frame], fill=(255, 252, 240), outline=(140, 96, 60), width=sc(10))
    d.ellipse(box(748, 168, 838, 258), fill=(255, 205, 92))
    d.polygon([(sc(700), sc(292)), (sc(790), sc(215)), (sc(900), sc(312))], fill=(150, 190, 140))

    # rug
    d.ellipse(box(90, 720, 950, 985), fill=(176, 84, 78))
    d.ellipse(box(140, 745, 900, 960), fill=(205, 112, 100))
    d.ellipse(box(210, 772, 830, 935), fill=(232, 150, 128))

    # ---- spilled soil trail (under everything else on the rug) ----
    soil = (92, 62, 40)
    soil_dark = (70, 45, 28)
    # main mound spilling from the pot toward lower right
    for cx, cy, r in [(700, 845, 120), (790, 875, 95), (640, 880, 80), (860, 845, 60), (745, 905, 85)]:
        d.ellipse(box(cx - r, cy - r * 0.42, cx + r, cy + r * 0.42), fill=soil)
    for _ in range(130):
        x = random.gauss(750, 130)
        y = random.gauss(865, 42)
        r = random.uniform(3, 10)
        d.ellipse(box(x - r, y - r * 0.6, x + r, y + r * 0.6),
                  fill=soil_dark if random.random() < 0.5 else (118, 84, 52))
    # soil paw prints leading from the mess straight to the cat
    for cx, cy, ang in [(615, 838, -0.5), (545, 862, -0.3), (478, 845, -0.45), (420, 868, -0.2)]:
        d.ellipse(box(cx - 17, cy - 13, cx + 17, cy + 13), fill=soil_dark)
        for dx, dy in [(-20, -16), (-7, -22), (7, -22), (20, -16)]:
            d.ellipse(box(cx + dx - 7, cy + dy - 7, cx + dx + 7, cy + dy + 7), fill=soil_dark)

    # ---- overturned flowerpot on its side, right of the cat ----
    # pot body (trapezoid rotated: rim on the right, base toward cat)
    pot = [(640, 700), (800, 655), (845, 800), (680, 850)]
    d.polygon([(sc(x), sc(y)) for x, y in pot], fill=(198, 96, 58), outline=(150, 66, 38), width=sc(5))
    # rim band
    rim = [(792, 640), (852, 652), (888, 812), (828, 822)]
    d.polygon([(sc(x), sc(y)) for x, y in rim], fill=(214, 112, 68), outline=(150, 66, 38), width=sc(5))
    # dark opening with soil inside
    d.ellipse(box(818, 662, 892, 812), fill=(64, 40, 24))
    d.ellipse(box(832, 690, 884, 790), fill=soil)
    # crack lines on the pot
    d.line([(sc(700), sc(720)), (sc(735), sc(765)), (sc(718), sc(805))], fill=(140, 60, 34), width=sc(4))
    d.line([(sc(735), sc(765)), (sc(775), sc(782))], fill=(140, 60, 34), width=sc(4))
    # a chipped shard beside it
    d.polygon([(sc(880), sc(880)), (sc(940), sc(862)), (sc(928), sc(905))],
              fill=(206, 104, 62), outline=(150, 66, 38), width=sc(4))

    # uprooted plant sprawled out of the pot
    stem = (74, 140, 74)
    leaf = (96, 172, 92)
    leaf_dark = (70, 138, 72)
    for ex, ey, bend in [(960, 700, 60), (945, 770, 40), (920, 640, 90), (975, 825, 20)]:
        pts = []
        for t in [i / 20 for i in range(21)]:
            x = 855 + (ex - 855) * t
            y = 735 + (ey - 735) * t - bend * math.sin(math.pi * t)
            pts.append((sc(x), sc(y)))
        d.line(pts, fill=stem, width=sc(7))
        # pointed leaves at the tip
        for sgn in (-1, 1):
            tip = (ex + sgn * 52, ey - 34)
            base = (ex, ey)
            mid1 = (ex + sgn * 30, ey - 40)
            mid2 = (ex + sgn * 34, ey + 2)
            d.polygon([(sc(x), sc(y)) for x, y in (base, mid1, tip, mid2)],
                      fill=leaf if sgn > 0 else leaf_dark)
            d.line([(sc(base[0]), sc(base[1])), (sc(tip[0]), sc(tip[1]))],
                   fill=stem, width=sc(3))
    # one fallen leaf near the cat
    d.ellipse(box(505, 905, 575, 938), fill=leaf_dark)
    d.line([(sc(512), sc(922)), (sc(568), sc(920))], fill=stem, width=sc(4))

    # ---- the cat: sitting tall, chest out, chin up, utterly serene ----
    fur = (244, 164, 76)
    fur_dark = (222, 132, 52)
    cream = (255, 240, 214)
    outline = (170, 98, 40)

    # tail curled around the front, tip flicking up
    d.arc(box(150, 690, 560, 940), start=300, end=150, fill=fur, width=sc(58))
    d.arc(box(150, 690, 560, 940), start=300, end=150, fill=fur_dark, width=sc(58))
    d.arc(box(168, 706, 542, 924), start=305, end=145, fill=fur, width=sc(44))
    for a in (330, 0, 30, 60):
        x = 355 + 185 * math.cos(math.radians(a))
        y = 815 + 108 * math.sin(math.radians(a))
        d.ellipse(box(x - 16, y - 10, x + 16, y + 10), fill=fur_dark)

    # body
    d.ellipse(box(235, 470, 560, 905), fill=fur, outline=outline, width=sc(5))
    # cream chest
    d.ellipse(box(310, 545, 490, 880), fill=cream)
    # side stripes
    for x, y in [(262, 600), (255, 665), (262, 730), (532, 600), (540, 665), (532, 730)]:
        d.line([(sc(x), sc(y)), (sc(x + (34 if x < 400 else -34)), sc(y + 14))],
               fill=fur_dark, width=sc(11))

    # front legs straight down, paws together (very proper)
    for x0 in (330, 420):
        d.rounded_rectangle(box(x0, 700, x0 + 52, 905), radius=sc(24), fill=fur, outline=outline, width=sc(4))
        d.ellipse(box(x0 - 6, 878, x0 + 58, 918), fill=cream, outline=outline, width=sc(4))
        for tx in (x0 + 14, x0 + 30):
            d.line([(sc(tx), sc(892)), (sc(tx), sc(908))], fill=outline, width=sc(3))
    # soil smudge on the right front paw -- the tell
    d.ellipse(box(428, 884, 478, 914), fill=(92, 62, 40, 190))

    # one paw raised onto the pot like a trophy (drawn over body/pot edge)
    d.line([(sc(520), sc(640)), (sc(655), sc(735))], fill=fur, width=sc(54))
    d.line([(sc(520), sc(640)), (sc(655), sc(735))], fill=outline, width=sc(58))
    d.line([(sc(520), sc(640)), (sc(655), sc(735))], fill=fur, width=sc(46))
    d.ellipse(box(622, 700, 700, 762), fill=cream, outline=outline, width=sc(4))
    for tx in (645, 665):
        d.line([(sc(tx), sc(716)), (sc(tx - 4), sc(736))], fill=outline, width=sc(3))
    d.ellipse(box(630, 724, 672, 754), fill=(92, 62, 40, 170))

    # ears
    for pts in [[(272, 330), (300, 168), (408, 268)], [(528, 330), (500, 168), (392, 268)]]:
        d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fur, outline=outline, width=sc(5))
    for pts in [[(300, 300), (314, 212), (372, 266)], [(500, 300), (486, 212), (428, 266)]]:
        d.polygon([(sc(x), sc(y)) for x, y in pts], fill=(250, 178, 168))

    # head, held high
    d.ellipse(box(238, 238, 562, 560), fill=fur, outline=outline, width=sc(5))
    # forehead stripes
    for x in (352, 400, 448):
        d.line([(sc(x), sc(252)), (sc(x), sc(300))], fill=fur_dark, width=sc(12))
    # cheek stripes
    for x, y, dx in [(258, 420, 42), (262, 468, 40), (542, 420, -42), (538, 468, -40)]:
        d.line([(sc(x), sc(y)), (sc(x + dx), sc(y + 8))], fill=fur_dark, width=sc(10))
    # cream muzzle
    d.ellipse(box(318, 428, 482, 545), fill=cream)

    # a leaf stuck on top of the head -- evidence, ignored
    d.ellipse(box(438, 196, 528, 244), fill=leaf)
    d.line([(sc(446), sc(232)), (sc(520), sc(208))], fill=stem, width=sc(4))

    # serene closed eyes, smug arcs
    d.arc(box(300, 372, 372, 428), start=15, end=165, fill=(60, 38, 24), width=sc(9))
    d.arc(box(428, 372, 500, 428), start=15, end=165, fill=(60, 38, 24), width=sc(9))
    # raised proud brows
    d.arc(box(302, 338, 370, 386), start=200, end=330, fill=fur_dark, width=sc(7))
    d.arc(box(430, 338, 498, 386), start=210, end=340, fill=fur_dark, width=sc(7))

    # nose + smug little smile
    d.polygon([(sc(382), sc(458)), (sc(418), sc(458)), (sc(400), sc(478))], fill=(238, 120, 128))
    d.arc(box(356, 452, 402, 500), start=20, end=130, fill=(60, 38, 24), width=sc(6))
    d.arc(box(398, 452, 444, 500), start=50, end=160, fill=(60, 38, 24), width=sc(6))

    # blush of pride
    d.ellipse(box(282, 452, 338, 486), fill=(250, 160, 140, 150))
    d.ellipse(box(462, 452, 518, 486), fill=(250, 160, 140, 150))

    # whiskers
    for y0, y1 in [(462, 448), (478, 478), (494, 508)]:
        d.line([(sc(330), sc(y0)), (sc(222), sc(y1))], fill=(255, 255, 255), width=sc(5))
        d.line([(sc(470), sc(y0)), (sc(578), sc(y1))], fill=(255, 255, 255), width=sc(5))

    # sparkle of innocence beside the head
    for cx, cy, r in [(612, 300, 26), (180, 250, 18)]:
        d.polygon([(sc(cx), sc(cy - r)), (sc(cx + r * 0.28), sc(cy - r * 0.28)),
                   (sc(cx + r), sc(cy)), (sc(cx + r * 0.28), sc(cy + r * 0.28)),
                   (sc(cx), sc(cy + r)), (sc(cx - r * 0.28), sc(cy + r * 0.28)),
                   (sc(cx - r), sc(cy)), (sc(cx - r * 0.28), sc(cy - r * 0.28))],
                  fill=(255, 214, 96))

    # fresh soil paw prints across the front of the rug, ending at the cat
    for cx, cy in [(600, 928), (520, 948), (448, 930)]:
        d.ellipse(box(cx - 16, cy - 12, cx + 16, cy + 12), fill=soil_dark)
        for dx, dy in [(-19, -15), (-6, -21), (6, -21), (19, -15)]:
            d.ellipse(box(cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6), fill=soil_dark)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = img.resize((1024, 1024), Image.LANCZOS)
    path = os.path.join(out_dir, "entry.png")
    img.save(path)
    print(f"wrote {path} {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()

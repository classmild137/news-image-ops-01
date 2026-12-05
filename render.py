#!/usr/bin/env python3
"""Render the news-image-ops front page (1024x1024 PNG) with PIL.

A hand-drawn newspaper front page for Sunday 6 December 2026. Every word
and shape below is authored in this session; the PNG is rendered locally
and shipped in the repo, where main.py copies it to /output/entry.png.

Story slate (each fact checked against live news sources on 6 Dec 2026):
  Hero  Fort Hood: the Army executes Nidal Hasan by firing squad at
        1 p.m. on Saturday at Fort Hood, Texas - first US military
        execution since 1961, first firing squad since WWII. The
        Supreme Court clears the way on Friday; about 70 witnesses,
        kin of the 13 killed in the 2009 attack, look on.
        (AP / Reuters, 6 Dec 2026)
  Mine  Reko Diq: army commandos end the siege at Barrick's copper-
        gold mine camp in Balochistan. Eight dead, three of them
        foreign workers; all seven attackers killed; more than
        1,000 employees evacuated. (The News / AP, 6 Dec 2026)
  Jet   A US F-16 goes down near the Strait of Hormuz; the pilot
        ejects and is pulled from the sea by an unmanned drone boat,
        in good condition. Cause still unclear - possibly a missile.
        (CBS News / Reuters, 6 Dec 2026)
  Vote  The Gambia votes for president: Adama Barrow seeks a third
        term; 1.1 million voters drop marbles into drums. Results
        expected on Sunday night. (Reuters, 6 Dec 2026)
  Fire  A lorry catches fire in the Jikeng tunnel in Fujian, China,
        trapping vehicles in smoke: 26 killed, 22 at the scene and
        four more in hospital. (Xinhua / AP, 6 Dec 2026)
  Coin  Bitcoin falls below $50,000, its lowest since August 2024,
        as crypto fear hits a record low after a week of selling.
        (Decrypt / The Block, 6 Dec 2026)
  Israel Eisenkot's bid to form a government hinges on two ultra-
        Orthodox rabbis as a Sunday deadline looms; Netanyahu's
        bloc is still short of a majority. (AP, 6 Dec 2026)
  Briefs Bolton jailed six months (BBC); US payrolls fall 6,000 in
        November, jobless rate 4.0% (BLS); Gaza force could enter
        within a month (AP); Kim ends China state visit (KCNA).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 26
CW = W - 2 * M
PAPER = (250, 246, 236)
INK = (20, 20, 20)
RED = (178, 28, 34)
NAVY = (28, 54, 92)
MUTED = (98, 90, 78)
GOLD = (198, 132, 52)
CREAM = (238, 230, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(path, text, max_w, start, minimum=10):
    size = start
    while size > minimum and font(path, size).getlength(text) > max_w:
        size -= 1
    return font(path, size)


def wrap(f, text, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if f.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, f, text, max_w, max_lines, fill=INK, leading=None):
    """Draw wrapped text, at most max_lines; returns y after last line."""
    lh = leading or int(f.size * 1.28)
    lines = wrap(f, text, max_w)[:max_lines]
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def rule(d, x0, x1, y, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def gradient(d, box, top, bottom):
    x0, y0, x1, y1 = (int(v) for v in box)
    steps = max(1, y1 - y0)
    for i in range(steps):
        t = i / steps
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=col)


def us_flag(d, x, y, w, h):
    """A small US flag: red/white stripes and a blue canton with dots."""
    stripe = h / 13.0
    for i in range(13):
        col = (178, 34, 52) if i % 2 == 0 else (245, 245, 245)
        d.rectangle([x, y + i * stripe, x + w, y + (i + 1) * stripe], fill=col)
    cw, ch = w * 0.4, stripe * 7
    d.rectangle([x, y, x + cw, y + ch], fill=(28, 54, 92))
    for r in range(4):
        for c in range(5):
            px = x + 6 + c * (cw - 10) / 4
            py = y + 5 + r * (ch - 9) / 3
            d.ellipse([px - 1.6, py - 1.6, px + 1.6, py + 1.6],
                      fill=(245, 245, 245))


def hero_scene(d, x, y, w, h):
    """Dawn over Fort Hood: orange horizon, flag at half-mast, base gate."""
    gradient(d, (x, y, x + w, y + h), (36, 52, 84), (232, 138, 66))
    d.ellipse([x + w - 118, y + 22, x + w - 58, y + 82], fill=(252, 214, 130))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(24, 24, 28))
    # base buildings silhouette
    d.rectangle([x + 18, y + h - 96, x + 96, y + h - 46], fill=(16, 16, 20))
    d.rectangle([x + 110, y + h - 82, x + 168, y + h - 46], fill=(16, 16, 20))
    for bx in (x + 30, x + 52, x + 74, x + 122, x + 144):
        d.rectangle([bx, y + h - 88, bx + 8, y + h - 76], fill=(232, 138, 66))
    # flag pole, flag at half-mast
    px = x + w - 210
    d.rectangle([px, y + 26, px + 5, y + h - 46], fill=(16, 16, 20))
    d.ellipse([px - 3, y + 20, px + 8, y + 31], fill=(198, 164, 60))
    us_flag(d, px + 5, y + 52, 92, 52)
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


def mine_scene(d, x, y, w, h):
    gradient(d, (x, y, x + w, y + h), (214, 164, 96), (146, 96, 58))
    d.polygon([(x, y + h), (x + w * 0.32, y + h * 0.42), (x + w * 0.62, y + h),
               ], fill=(96, 64, 40))
    d.polygon([(x + w * 0.5, y + h), (x + w * 0.82, y + h * 0.55),
               (x + w, y + h)], fill=(80, 52, 34))
    # headframe
    hx = x + w * 0.30
    d.line([(hx - 26, y + h), (hx + 6, y + 12)], fill=(24, 20, 16), width=5)
    d.line([(hx + 34, y + h), (hx + 6, y + 12)], fill=(24, 20, 16), width=5)
    d.line([(hx - 14, y + h * 0.55), (hx + 26, y + h * 0.55)],
           fill=(24, 20, 16), width=4)
    d.ellipse([hx - 2, y + 6, hx + 16, y + 24], outline=(24, 20, 16), width=4)
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(52, 36, 24))
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


def jet_scene(d, x, y, w, h):
    gradient(d, (x, y, x + w, y + h * 0.62), (96, 148, 196), (196, 222, 238))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(24, 74, 110))
    d.line([(x, y + h * 0.62), (x + w, y + h * 0.62)], fill=(255, 255, 255),
           width=2)
    # jet silhouette
    jx, jy = x + w * 0.42, y + h * 0.30
    d.polygon([(jx - 58, jy + 8), (jx + 46, jy), (jx + 62, jy + 6),
               (jx + 46, jy + 12), (jx - 58, jy + 16)], fill=(32, 32, 38))
    d.polygon([(jx - 6, jy + 2), (jx + 14, jy - 18), (jx + 26, jy + 4)],
              fill=(32, 32, 38))
    d.polygon([(jx - 10, jy + 12), (jx + 8, jy + 30), (jx + 20, jy + 12)],
              fill=(32, 32, 38))
    # drone boat with wake
    bx, by = x + w * 0.62, y + h * 0.80
    d.polygon([(bx - 34, by), (bx + 34, by), (bx + 24, by + 10),
               (bx - 24, by + 10)], fill=(230, 230, 230))
    d.rectangle([bx - 4, by - 12, bx + 4, by], fill=(230, 230, 230))
    d.line([(bx - 46, by + 12), (bx - 70, by + 16)], fill=(255, 255, 255),
           width=2)
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


def gambia_scene(d, x, y, w, h):
    gradient(d, (x, y, x + w, y + h), (238, 214, 160), (206, 148, 72))
    # ballot drum with candidate colours
    dx, dy, dw, dh = x + w * 0.30, y + h * 0.24, w * 0.40, h * 0.64
    d.rounded_rectangle([dx, dy, dx + dw, dy + dh], radius=8,
                        fill=(38, 84, 48))
    d.rectangle([dx, dy, dx + dw, dy + dh * 0.28], fill=(178, 28, 34))
    d.rectangle([dx, dy + dh * 0.28, dx + dw, dy + dh * 0.52],
                fill=(28, 54, 92))
    # one marble resting on the drum's rim
    mx, my = dx + dw * 0.5, dy - 2
    d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(245, 245, 245),
              outline=(20, 20, 20), width=2)
    # two marbles at the drum's foot
    for mx, col in ((dx + dw * 0.16, (178, 28, 34)),
                    (dx + dw * 0.86, (198, 132, 52))):
        my = dy + dh + 5
        d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=col,
                  outline=(20, 20, 20), width=1)
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


def tunnel_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(32, 30, 28))
    # tunnel mouth with fire glow
    d.pieslice([x + w * 0.18, y + h * 0.08, x + w * 0.82, y + h * 1.05],
               180, 360, fill=(64, 58, 52))
    d.pieslice([x + w * 0.30, y + h * 0.22, x + w * 0.70, y + h * 1.0],
               180, 360, fill=(232, 110, 30))
    d.pieslice([x + w * 0.38, y + h * 0.38, x + w * 0.62, y + h * 0.95],
               180, 360, fill=(252, 196, 60))
    # road
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.58, y + h),
               (x + w * 0.66, y + h * 0.62), (x + w * 0.34, y + h * 0.62)],
              fill=(52, 50, 46))
    d.line([(x + w * 0.5, y + h), (x + w * 0.5, y + h * 0.62)],
           fill=(250, 220, 90), width=3)
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


def bitcoin_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 52))
    # falling chart
    pts = [(x + 12, y + 26), (x + w * 0.30, y + 34), (x + w * 0.48, y + 22),
           (x + w * 0.66, y + 48), (x + w - 14, y + h * 0.62)]
    d.line(pts, fill=(232, 84, 84), width=4)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(232, 84, 84))
    # gold coin with B
    cx, cy, r = x + w * 0.30, y + h * 0.66, 30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(198, 132, 52),
              outline=(232, 196, 110), width=3)
    bf = font(SANS_B, 34)
    d.text((cx - 11, cy - 18), "B", font=bf, fill=(255, 244, 214))
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


def israel_scene(d, x, y, w, h):
    gradient(d, (x, y, x + w, y + h), (150, 186, 220), (226, 232, 238))
    bx, by = x + w * 0.16, y + h * 0.42
    bw, bh = w * 0.68, h * 0.46
    d.rectangle([bx, by, bx + bw, by + bh], fill=(238, 232, 218))
    d.rectangle([bx, by - 6, bx + bw, by + 2], fill=(28, 54, 92))
    # dome
    d.pieslice([bx + bw * 0.32, by - h * 0.30, bx + bw * 0.68, by + h * 0.12],
               180, 360, fill=(28, 54, 92))
    d.rectangle([bx + bw * 0.47, by - h * 0.38, bx + bw * 0.53, by - h * 0.28],
                fill=(28, 54, 92))
    for i in range(5):
        cx = bx + bw * (0.12 + i * 0.19)
        d.rectangle([cx, by + bh * 0.18, cx + 7, by + bh * 0.86],
                    fill=(28, 54, 92))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(120, 128, 118))
    d.rectangle([x, y, x + w, y + h], outline=(20, 20, 20), width=2)


SCENES = {
    "mine": mine_scene,
    "jet": jet_scene,
    "gambia": gambia_scene,
    "tunnel": tunnel_scene,
    "bitcoin": bitcoin_scene,
    "israel": israel_scene,
}

TILES = [
    ("mine", "SIEGE ENDS AT REKO DIQ",
     "Eight dead as commandos end the siege at Barrick's mine in "
     "Balochistan; over 1,000 evacuated, all seven attackers killed.",
     "The News / AP"),
    ("jet", "JET DOWN OVER HORMUZ",
     "A US F-16 goes down near the Strait of Hormuz; the pilot ejects and "
     "is pulled from the sea by an unmanned drone boat.",
     "CBS News / Reuters"),
    ("gambia", "GAMBIA VOTES WITH MARBLES",
     "Barrow seeks a third term as Gambians vote for president; 1.1 "
     "million drop marbles into drums. Results due Sunday night.",
     "Reuters"),
    ("tunnel", "26 KILLED IN TUNNEL FIRE",
     "A lorry catches fire in the Jikeng tunnel in Fujian, China, trapping "
     "vehicles in smoke; 26 die, 22 at the scene.",
     "Xinhua / AP"),
    ("bitcoin", "BITCOIN BELOW $50,000",
     "Bitcoin falls under $50,000, its lowest since August 2024, as crypto "
     "fear hits a record low after heavy selling.",
     "Decrypt / The Block"),
    ("israel", "ISRAEL'S SUNDAY DEADLINE",
     "Eisenkot's bid to form a government hinges on two rabbis as a Sunday "
     "deadline looms; Netanyahu's bloc is short.",
     "AP"),
]

BRIEFS = [
    ("BOLTON JAILED", "Ex-Trump adviser John Bolton is jailed for six months "
     "for mishandling classified material. (BBC)"),
    ("JOBS SHOCK", "US payrolls fall 6,000 in November; the jobless rate "
     "is 4.0%. (BLS)"),
    ("GAZA FORCE", "An international force could enter Gaza within a month, "
     "the Board of Peace head says. (AP)"),
    ("KIM IN BEIJING", "Kim Jong Un ends his state visit to China after a "
     "summit with Xi Jinping. (KCNA)"),
]


def draw_tile(d, x, y, w, h, key, head, sub, source):
    SCENES[key](d, x, y, w, 58)
    ty = y + 66
    hf = fit(SERIF_B, head, w, 24)
    lines = wrap(hf, head, w)[:2]
    for line in lines:
        d.text((x, ty), line, font=hf, fill=INK)
        ty += int(hf.size * 1.14)
    ty += 2
    ty = para(d, x, ty, font(SANS, 14), sub, w, 4, leading=18)
    cf = font(SANS, 12)
    d.text((x, y + h - 18), source + "  ·  6 December 2026", font=cf,
           fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    rule(d, M, W - M, 16, 3)
    name = "THE SUNDAY LEDGER"
    nf = fit(SERIF_B, name, CW, 96)
    d.text(((W - nf.getlength(name)) / 2, 24), name, font=nf, fill=INK)
    rule(d, M, W - M, 128, 5)
    rule(d, M, W - M, 134, 1)
    mf = font(SANS_B, 17)
    left = "SUNDAY, 6 DECEMBER 2026"
    mid = "WORLD NEWS IN ONE PAGE"
    right = "No. 340"
    d.text((M, 140), left, font=mf, fill=INK)
    d.text(((W - mf.getlength(mid)) / 2, 140), mid, font=mf, fill=RED)
    d.text((W - M - mf.getlength(right), 140), right, font=mf, fill=INK)
    rule(d, M, W - M, 168, 2)

    # ---- hero ----
    y = 180
    kf = font(SANS_B, 16)
    d.text((M, y), "THE LEAD  —  UNITED STATES", font=kf, fill=RED)
    y += 26
    hf = fit(SERIF_B, "FIRING SQUAD AT FORT HOOD", CW, 62)
    d.text((M, y), "FIRING SQUAD AT FORT HOOD", font=hf, fill=INK)
    y += int(hf.size * 1.12) + 6
    hero_scene(d, M, y, CW, 118)
    y += 118 + 8
    sub = ("The Army executes Nidal Hasan by firing squad at Fort Hood, "
           "Texas — the first US military execution since 1961. The Supreme "
           "Court clears the way; about 70 witnesses look on.")
    y = para(d, M, y, font(SERIF, 19), sub, CW, 2, leading=25)
    y += 2
    cf = font(SANS, 14)
    d.text((M, y), "AP / Reuters  ·  6 December 2026", font=cf, fill=MUTED)
    y += 22
    rule(d, M, W - M, y, 2)
    y += 12

    # ---- tiles: 2 rows x 3 cols ----
    gap = 14
    tw = (CW - 2 * gap) // 3
    th = 188
    for row in range(2):
        for col in range(3):
            idx = row * 3 + col
            tx = M + col * (tw + gap)
            ty = y + row * (th + 10)
            key, head, sub, source = TILES[idx]
            draw_tile(d, tx, ty, tw, th, key, head, sub, source)
            if col < 2:
                d.line([(tx + tw + gap // 2, ty + 4),
                        (tx + tw + gap // 2, ty + th - 4)],
                       fill=(200, 192, 176), width=1)
        if row == 0:
            d.line([(M, y + th + 5), (W - M, y + th + 5)],
                   fill=(200, 192, 176), width=1)
    y += 2 * th + 10 + 12

    # ---- footer briefs ----
    rule(d, M, W - M, y, 2)
    y += 8
    d.text((M, y), "ALSO TODAY", font=font(SANS_B, 15), fill=RED)
    y += 24
    bw = (CW - gap) // 2
    bf = font(SANS, 14)
    for i, (h, t) in enumerate(BRIEFS):
        bx = M + (i % 2) * (bw + gap)
        by = y + (i // 2) * 40
        para(d, bx, by, bf, h + " — " + t, bw, 2, leading=17)
    y += 84
    rule(d, M, W - M, y, 1, fill=MUTED)
    y += 8
    ff = font(SANS, 12)
    foot = ("Compiled from AP, Reuters, BBC, CBS News, Xinhua, The News and "
            "Decrypt  ·  Sunday 6 December 2026  ·  All stories sourced and "
            "dated on the page.")
    d.text((M, y), foot, font=ff, fill=MUTED)
    assert y + 16 <= H, "layout overflow: footer ends at %d" % (y + 16)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG", optimize=True)
    print("render.py: wrote %s (%d bytes)" % (out, os.path.getsize(out)))
    return out


if __name__ == "__main__":
    render()

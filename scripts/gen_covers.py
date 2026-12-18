# -*- coding: utf-8 -*-
"""
Generate topic-matched images for 85es.com.

Why: Google's Article structured data guidelines require the `image` property to
point to an image that is relevant to the article (not a generic logo/caption)
and that is visible on the page. A single game wordmark reused on ten
different guides is not relevant to each article's topic.

What this produces:
  static/images/covers/<slug>.png    one per content page, with a topic icon
  static/images/hubs/<game>.png      one per game, for homepage game cards
  static/images/sections/<sec>.png   one per section, for section og:image
  static/images/logo.png             site logo
  static/images/og-default.png       default social share image

Design rules:
  - Never print the full article headline on the image. The same file is used as
    a thumbnail across the homepage and listing pages; a printed headline would
    collide with the card title and become unreadable at small sizes.
  - Instead: a short topic label (2-3 words) + a large geometric topic icon.
  - The icon is what makes each cover distinguishable in a 168px thumbnail.

Usage:
    python scripts/gen_covers.py            # generate missing images only
    python scripts/gen_covers.py --force   # regenerate everything

Run after adding new articles (the daily automation calls this). New articles
are matched to a topic by slug/title/tags keywords; unmatched ones fall back to
a section-appropriate icon, so the daily workflow needs no extra steps.
"""
import os
import re
import sys
import glob
import math
import hashlib

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
STATIC_IMG = os.path.join(ROOT, "static", "images")
OUT_DIR = os.path.join(STATIC_IMG, "covers")
HUB_DIR = os.path.join(STATIC_IMG, "hubs")
SEC_DIR = os.path.join(STATIC_IMG, "sections")
for d in (OUT_DIR, HUB_DIR, SEC_DIR):
    os.makedirs(d, exist_ok=True)

W, H = 1200, 675  # 16:9, one of Google's recommended aspect ratios
FONT_BOLD = "C:/Windows/Fonts/segoeuib.ttf"
FONT_REG = "C:/Windows/Fonts/segoeui.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = FONT_REG = "C:/Windows/Fonts/arial.ttf"

BLUE = (59, 130, 246)
LIGHT = (147, 197, 253)
WHITE = (226, 238, 255)
ACCENT = (249, 115, 22)
DECO = (32, 62, 108)
BG_TOP = (11, 27, 52)


def font(path, size):
    return ImageFont.truetype(path, size) if os.path.exists(path) else ImageFont.load_default()


def parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        mm = re.match(r'^(\w+):\s*(.*)$', line.strip())
        if mm:
            fm[mm.group(1)] = mm.group(2).strip()
    return fm


def quoted(value):
    return re.findall(r'"([^"]+)"', value or "")


def wrap_text(draw, text, fnt, max_width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------------------
# Topic icons. Each draws inside a 380x380 box centred on (cx, cy).
# ---------------------------------------------------------------------------
def ic_plane(d, cx, cy):
    d.polygon([(cx, cy - 175), (cx + 26, cy - 45), (cx + 26, cy + 105),
               (cx - 26, cy + 105), (cx - 26, cy - 45)], fill=LIGHT)
    d.polygon([(cx - 26, cy - 35), (cx - 190, cy + 65), (cx - 190, cy + 100),
               (cx - 26, cy + 55)], fill=LIGHT)
    d.polygon([(cx + 26, cy - 35), (cx + 190, cy + 65), (cx + 190, cy + 100),
               (cx + 26, cy + 55)], fill=LIGHT)
    d.polygon([(cx - 26, cy + 78), (cx - 95, cy + 145), (cx - 95, cy + 172),
               (cx - 26, cy + 128)], fill=ACCENT)
    d.polygon([(cx + 26, cy + 78), (cx + 95, cy + 145), (cx + 95, cy + 172),
               (cx + 26, cy + 128)], fill=ACCENT)
    d.ellipse([cx - 13, cy - 142, cx + 13, cy - 116], fill=BG_TOP)


def ic_money(d, cx, cy):
    d.ellipse([cx - 155, cy - 155, cx + 155, cy + 155], outline=LIGHT, width=16)
    d.ellipse([cx - 122, cy - 122, cx + 122, cy + 122], outline=DECO, width=8)
    f = font(FONT_BOLD, 180)
    t = "$"
    d.text((cx - d.textlength(t, font=f) / 2, cy - 110), t, font=f, fill=ACCENT)


def ic_trophy(d, cx, cy):
    d.polygon([(cx - 95, cy - 140), (cx + 95, cy - 140),
               (cx + 70, cy + 20), (cx - 70, cy + 20)], fill=LIGHT)
    d.ellipse([cx - 138, cy - 100, cx - 58, cy + 30], outline=LIGHT, width=14)
    d.ellipse([cx + 58, cy - 100, cx + 138, cy + 30], outline=LIGHT, width=14)
    d.rectangle([cx - 18, cy + 18, cx + 18, cy + 92], fill=LIGHT)
    d.rounded_rectangle([cx - 92, cy + 92, cx + 92, cy + 134], radius=10, fill=ACCENT)


def ic_checklist(d, cx, cy):
    d.rounded_rectangle([cx - 122, cy - 160, cx + 122, cy + 160],
                        radius=18, outline=LIGHT, width=14)
    d.rounded_rectangle([cx - 44, cy - 186, cx + 44, cy - 146], radius=8, fill=ACCENT)
    for i in range(3):
        y = cy - 90 + i * 82
        d.line([(cx - 80, y), (cx - 60, y + 20), (cx - 30, y - 18)],
               fill=ACCENT, width=12, joint="curve")
        d.line([(cx - 4, y + 4), (cx + 80, y + 4)], fill=LIGHT, width=12)


def ic_fog(d, cx, cy):
    d.ellipse([cx - 145, cy - 115, cx - 15, cy - 15], fill=LIGHT)
    d.ellipse([cx - 75, cy - 160, cx + 85, cy - 25], fill=LIGHT)
    d.ellipse([cx + 25, cy - 120, cx + 155, cy - 20], fill=LIGHT)
    d.rounded_rectangle([cx - 145, cy - 62, cx + 155, cy + 12], radius=28, fill=LIGHT)
    for i in range(5):
        y = cy + 55 + i * 34
        d.line([(cx - 150, y), (cx + 150, y)], fill=BLUE, width=9)


def ic_radar(d, cx, cy):
    for r in (60, 112, 164):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=LIGHT, width=10)
    d.line([(cx, cy), (cx + 150, cy - 92)], fill=ACCENT, width=14)
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=ACCENT)
    for dx, dy in ((-78, -66), (66, 44), (28, -98)):
        d.ellipse([cx + dx - 11, cy + dy - 11, cx + dx + 11, cy + dy + 11], fill=WHITE)


def ic_gamepad(d, cx, cy):
    d.rounded_rectangle([cx - 172, cy - 92, cx + 172, cy + 102],
                        radius=62, outline=LIGHT, width=14)
    d.rectangle([cx - 128, cy - 6, cx - 46, cy + 16], fill=ACCENT)
    d.rectangle([cx - 98, cy - 36, cx - 76, cy + 46], fill=ACCENT)
    for dx, dy in ((72, -32), (122, 8), (72, 48), (30, 8)):
        d.ellipse([cx + dx - 14, cy + dy - 14, cx + dx + 14, cy + dy + 14], fill=ACCENT)


def ic_car(d, cx, cy):
    d.rounded_rectangle([cx - 172, cy - 18, cx + 172, cy + 82], radius=26, fill=LIGHT)
    d.polygon([(cx - 112, cy - 18), (cx - 70, cy - 96),
               (cx + 78, cy - 96), (cx + 126, cy - 18)], fill=LIGHT)
    d.polygon([(cx - 96, cy - 30), (cx - 66, cy - 80),
               (cx - 8, cy - 80), (cx - 8, cy - 30)], fill=BG_TOP)
    d.polygon([(cx + 10, cy - 80), (cx + 68, cy - 80),
               (cx + 104, cy - 30), (cx + 10, cy - 30)], fill=BG_TOP)
    d.ellipse([cx - 128, cy + 52, cx - 54, cy + 126], fill=ACCENT)
    d.ellipse([cx + 54, cy + 52, cx + 128, cy + 126], fill=ACCENT)


def ic_spray(d, cx, cy):
    d.rounded_rectangle([cx - 66, cy - 52, cx + 56, cy + 152], radius=14, fill=LIGHT)
    d.rectangle([cx - 38, cy - 92, cx + 30, cy - 52], fill=ACCENT)
    d.ellipse([cx - 24, cy - 120, cx + 18, cy - 92], fill=WHITE)
    for i, (dx, dy, r) in enumerate(((122, -96, 15), (168, -36, 10),
                                     (132, 26, 17), (180, 76, 9), (98, 92, 12))):
        d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                  fill=ACCENT if i % 2 == 0 else WHITE)


def ic_sword(d, cx, cy):
    d.polygon([(cx - 22, cy - 150), (cx + 22, cy - 150),
               (cx + 18, cy + 48), (cx - 18, cy + 48)], fill=LIGHT)
    d.polygon([(cx - 22, cy - 150), (cx, cy - 196), (cx + 22, cy - 150)], fill=WHITE)
    d.rounded_rectangle([cx - 96, cy + 44, cx + 96, cy + 70], radius=8, fill=ACCENT)
    d.rectangle([cx - 16, cy + 70, cx + 16, cy + 148], fill=LIGHT)
    d.ellipse([cx - 26, cy + 142, cx + 26, cy + 176], fill=ACCENT)


def ic_shield(d, cx, cy):
    d.polygon([(cx, cy - 168), (cx + 140, cy - 110), (cx + 124, cy + 52),
               (cx, cy + 168), (cx - 124, cy + 52), (cx - 140, cy - 110)], fill=LIGHT)
    d.line([(cx - 62, cy - 6), (cx - 16, cy + 46), (cx + 72, cy - 58)],
           fill=BG_TOP, width=18, joint="curve")


def ic_star(d, cx, cy):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = 168 if i % 2 == 0 else 74
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=LIGHT)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=ACCENT)


def ic_doc(d, cx, cy):
    d.rounded_rectangle([cx - 116, cy - 162, cx + 116, cy + 162],
                        radius=12, outline=LIGHT, width=14)
    d.polygon([(cx + 52, cy - 162), (cx + 116, cy - 98),
               (cx + 52, cy - 98)], fill=ACCENT)
    for i in range(5):
        y = cy - 62 + i * 46
        d.line([(cx - 72, y), (cx + 72, y)], fill=WHITE if i < 4 else ACCENT, width=10)


def ic_envelope(d, cx, cy):
    d.rounded_rectangle([cx - 168, cy - 106, cx + 168, cy + 106],
                        radius=14, outline=LIGHT, width=14)
    d.line([(cx - 166, cy - 100), (cx, cy + 16), (cx + 166, cy - 100)],
           fill=ACCENT, width=14, joint="curve")


def ic_info(d, cx, cy):
    d.ellipse([cx - 160, cy - 160, cx + 160, cy + 160], outline=LIGHT, width=16)
    d.rounded_rectangle([cx - 17, cy - 104, cx + 17, cy - 40], radius=8, fill=ACCENT)
    d.rounded_rectangle([cx - 17, cy - 16, cx + 17, cy + 108], radius=8, fill=ACCENT)


def ic_gear(d, cx, cy):
    d.ellipse([cx - 96, cy - 96, cx + 96, cy + 96], outline=LIGHT, width=16)
    d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=BG_TOP)
    for i in range(8):
        a = i * math.pi / 4
        d.line([(cx + 112 * math.cos(a), cy + 112 * math.sin(a)),
                (cx + 158 * math.cos(a), cy + 158 * math.sin(a))],
               fill=ACCENT, width=22)


def ic_compass(d, cx, cy):
    d.ellipse([cx - 162, cy - 162, cx + 162, cy + 162], outline=LIGHT, width=16)
    d.polygon([(cx, cy - 126), (cx - 42, cy + 18), (cx, cy),
               (cx + 42, cy + 18)], fill=ACCENT)
    d.polygon([(cx, cy + 126), (cx - 42, cy - 18), (cx, cy),
               (cx + 42, cy - 18)], fill=WHITE)
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=BG_TOP)


def ic_vault(d, cx, cy):
    d.rounded_rectangle([cx - 160, cy - 172, cx + 160, cy + 172],
                        radius=20, outline=LIGHT, width=14)
    d.ellipse([cx - 108, cy - 108, cx + 108, cy + 108], outline=LIGHT, width=14)
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], outline=ACCENT, width=14)
    for i in range(8):
        a = i * math.pi / 4
        d.line([(cx + 54 * math.cos(a), cy + 54 * math.sin(a)),
                (cx + 92 * math.cos(a), cy + 92 * math.sin(a))],
               fill=ACCENT, width=9)
    d.line([(cx + 118, cy - 42), (cx + 150, cy - 42),
            (cx + 150, cy + 58), (cx + 118, cy + 58)],
           fill=LIGHT, width=12, joint="curve")
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=ACCENT)


def ic_meditation(d, cx, cy):
    for r in (126, 168):
        d.arc([cx - r, cy - 168, cx + r, cy + 96], 195, 345, fill=DECO, width=9)
    d.ellipse([cx - 27, cy - 154, cx + 27, cy - 100], fill=LIGHT)
    d.polygon([(cx, cy - 92), (cx + 72, cy + 28), (cx - 72, cy + 28)], fill=LIGHT)
    d.rounded_rectangle([cx - 112, cy + 24, cx + 112, cy + 66],
                        radius=20, fill=ACCENT)
    for dx in (-82, 82):
        d.ellipse([cx + dx - 17, cy - 12, cx + dx + 17, cy + 22], fill=WHITE)


ICONS = {
    "plane": ic_plane, "money": ic_money, "trophy": ic_trophy,
    "checklist": ic_checklist, "fog": ic_fog, "radar": ic_radar,
    "gamepad": ic_gamepad, "car": ic_car, "spray": ic_spray,
    "sword": ic_sword, "shield": ic_shield, "star": ic_star,
    "doc": ic_doc, "envelope": ic_envelope, "info": ic_info,
    "gear": ic_gear, "compass": ic_compass, "vault": ic_vault,
    "meditation": ic_meditation,
}

# Order matters: specific topics first, generic ones last.
THEMES = [
    (("100-percent", "checklist", "completion"), "checklist", "100% CHECKLIST"),
    (("all-locations", "locations", "map"), "fog", "ALL LOCATIONS"),
    (("collectible", "snow-globe", "unique-weapon"), "vault", "COLLECTIBLES"),
    (("all-endings", "ending"), "star", "ALL ENDINGS"),
    (("achievement", "trophy"), "trophy", "ACHIEVEMENTS"),
    (("fragment", "wreck", "prawn"), "gear", "FRAGMENTS"),
    (("base", "settlement", "outpost"), "shield", "BASE GUIDE"),
    (("survival", "cold", "condition", "cure"), "meditation", "SURVIVAL"),
    (("quest", "companion", "faction", "choice"), "compass", "QUEST GUIDE"),
    (("weapon", "perk", "build", "gear"), "sword", "GEAR & BUILD"),
    (("skill-check", "perks"), "star", "SKILLS"),
    (("beginner", "early-game", "start", "getting-started"), "compass", "START HERE"),
    (("troubleshoot", "fix", "not-working", "missing"), "gear", "TROUBLESHOOTING"),
    (("best-region", "best-start", "best-base", "best-"), "star", "BEST PICKS"),
    (("leviathan", "threat", "boss", "creature"), "shield", "THREATS"),
    (("verification-log", "verification"), "doc", "VERIFICATION LOG"),
    (("about", "editorial"), "info", "ABOUT US"),
    (("privacy",), "shield", "PRIVACY"),
    (("terms",), "doc", "TERMS"),
    (("contact",), "envelope", "CONTACT"),
]

SECTION_FALLBACK = {
    "guides": ("compass", "GAME GUIDE"),
    "tools": ("checklist", "TOOL"),
    "best": ("star", "BEST PICKS"),
    "games": ("gamepad", "ALL GAMES"),
    "resources": ("doc", "RESOURCE"),
}

SECTION_COVERS = [
    ("guides", "GAME GUIDES", "compass"),
    ("tools", "CHECKLISTS & TOOLS", "checklist"),
    ("best", "BEST-OF GUIDES", "star"),
    ("games", "ALL GAMES", "gamepad"),
    ("resources", "RESOURCES", "doc"),
]


def pick_theme(slug, title, tags, section):
    # Two passes: the slug describes the page itself and is authoritative.
    # Title/tags are only a fallback, otherwise a generic tag like "Money"
    # would hijack a vehicles guide and give it the wrong image.
    for keys, icon, label in THEMES:
        if any(k in slug.lower() for k in keys):
            return icon, label
    hay = " ".join([title, " ".join(tags)]).lower()
    for keys, icon, label in THEMES:
        if any(k in hay for k in keys):
            return icon, label
    return SECTION_FALLBACK.get(section, ("info", "85ES"))


# Homepage game hub cards get an icon that fits the game, not one shared icon.
GAME_ICONS = {
    "fallout: new vegas": "car",
    "the long dark": "meditation",
    "subnautica": "gear",
}


def motif(d, style):
    """Faint background geometry, kept behind the icon."""
    if style == 0:
        cx, cy = W - 250, H // 2
        for r in (120, 210, 300, 390):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=DECO, width=7)
    elif style == 1:
        for i in range(W - 720, W + 120, 62):
            d.line([(i, H), (i - 380, H - 420)], fill=DECO, width=5)
    elif style == 2:
        for x in range(W - 640, W - 40, 76):
            for y in range(90, H - 60, 76):
                d.ellipse([x, y, x + 15, y + 15], fill=DECO)
    else:
        for i in range(6):
            x = W - 660 + i * 98
            h = 90 + i * 62
            d.rectangle([x, H - 120 - h, x + 74, H - 120], outline=DECO, width=7)


def render_cover(tag, label, icon_key, style, out_path):
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        c = (int(11 + 16 * t), int(27 + 31 * t), int(52 + 47 * t))
        for x in range(W):
            px[x, y] = c
    d = ImageDraw.Draw(img)

    motif(d, style)
    d.rectangle([0, 0, 10, H], fill=BLUE)

    # small tag (game / section / site)
    tag = (tag or "85ES").upper()
    tf = font(FONT_BOLD, 24)
    tw = d.textlength(tag, font=tf)
    d.rounded_rectangle([72, 72, 72 + tw + 36, 124], radius=8, fill=BLUE)
    d.text((90, 84), tag, font=tf, fill=(255, 255, 255))

    # short topic label, never the full headline
    max_w = 620
    size = 52
    while size >= 30:
        f = font(FONT_BOLD, size)
        lines = wrap_text(d, label.upper(), f, max_w)
        if len(lines) <= 2:
            break
        size -= 4
    y = 226
    for line in lines[:2]:
        d.text((72, y), line, font=f, fill=WHITE)
        y += int(size * 1.24)

    d.rectangle([72, min(y + 28, H - 140), 192, min(y + 33, H - 135)], fill=BLUE)

    # large topic icon
    ICONS.get(icon_key, ic_compass)(d, W - 250, H // 2)

    # footer brand
    d.text((72, H - 84), "85es.com", font=font(FONT_BOLD, 30), fill=LIGHT)
    d.text((72, H - 48), "CLASSIC GAME GUIDES  &  CHECKLISTS",
           font=font(FONT_REG, 18), fill=(100, 130, 170))

    img.save(out_path, "PNG", optimize=True)
    return out_path


def make_logo(out_path):
    S = 512
    img = Image.new("RGB", (S, S), BG_TOP)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S, S], radius=96, fill=(18, 41, 74))
    d.rectangle([0, 0, 8, S], fill=BLUE)
    f = font(FONT_BOLD, 210)
    txt = "UC"
    d.text(((S - d.textlength(txt, font=f)) / 2, 110), txt, font=f, fill=(255, 255, 255))
    f2 = font(FONT_BOLD, 40)
    t2 = "85es.com"
    d.text(((S - d.textlength(t2, font=f2)) / 2, 360), t2, font=f2, fill=LIGHT)
    img.save(out_path, "PNG", optimize=True)


def make_og_default(out_path):
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / (H - 1)
        c = (int(11 + 16 * t), int(27 + 31 * t), int(52 + 47 * t))
        for x in range(W):
            px[x, y] = c

    d = ImageDraw.Draw(img)
    title = "85ES"
    f = font(FONT_BOLD, 118)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 170), title, font=f, fill=WHITE)

    mid = W // 2
    d.rectangle([mid - 70, 322, mid + 70, 330], fill=BLUE)

    sub = "CLASSIC GAME GUIDES  &  CHECKLISTS"
    f2 = font(FONT_REG, 42)
    tw2 = d.textlength(sub, font=f2)
    d.text(((W - tw2) / 2, 370), sub, font=f2, fill=LIGHT)

    img.save(out_path, "PNG", optimize=True)


def game_slug(game):
    s = game.lower().replace("'", "").replace(":", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def main():
    force = "--force" in sys.argv
    files = [f for f in glob.glob(os.path.join(CONTENT, "**", "*.md"), recursive=True)
             if not os.path.basename(f).startswith("_index")]

    made, games = 0, {}
    for fp in files:
        slug = os.path.splitext(os.path.basename(fp))[0]
        out = os.path.join(OUT_DIR, slug + ".png")
        # 已有真实游戏截图素材的文章：正文用对应截图，不再生成图标封面
        if os.path.isdir(os.path.join(STATIC_IMG, "screenshots", slug)):
            continue
        with open(fp, encoding="utf-8") as f:
            fm = parse_frontmatter(f.read())
        title = (quoted(fm.get("title")) or [slug.replace("-", " ").title()])[0]
        tags = quoted(fm.get("tags"))
        gl = quoted(fm.get("games"))
        game = gl[0] if gl else None
        rel = os.path.relpath(fp, CONTENT).replace("\\", "/")
        section = rel.split("/")[0] if "/" in rel else "page"
        if game:
            games[game] = game_slug(game)
        if os.path.exists(out) and not force:
            continue
        icon, label = pick_theme(slug, title, tags, section)
        style = int(hashlib.md5(slug.encode("utf-8")).hexdigest()[:2], 16) % 4
        tag = game or (section if section != "page" else "85ES")
        render_cover(tag, label, icon, style, out)
        made += 1

    # homepage game hub cards: one image per game, showing the game wordmark
    for game, gslug in games.items():
        out = os.path.join(HUB_DIR, gslug + ".png")
        if os.path.exists(out) and not force:
            continue
        style = int(hashlib.md5(gslug.encode("utf-8")).hexdigest()[:2], 16) % 4
        render_cover("GAME HUB", game, GAME_ICONS.get(game.lower(), "gamepad"), style, out)

    # section og:image
    for sec, label, icon in SECTION_COVERS:
        out = os.path.join(SEC_DIR, sec + ".png")
        if os.path.exists(out) and not force:
            continue
        style = int(hashlib.md5(sec.encode("utf-8")).hexdigest()[:2], 16) % 4
        render_cover("85ES", label, icon, style, out)

    logo = os.path.join(STATIC_IMG, "logo.png")
    if force or not os.path.exists(logo):
        make_logo(logo)

    og_default = os.path.join(STATIC_IMG, "og-default.png")
    if force or not os.path.exists(og_default):
        make_og_default(og_default)

    print("article covers regenerated:", made, "| total:", len(files))
    print("game hub covers:", len(games), "| section covers:", len(SECTION_COVERS))


if __name__ == "__main__":
    main()

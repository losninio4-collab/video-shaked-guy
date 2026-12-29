"""Draws the pictures that go above the video.

assets/price_old.png, price_new.png: the price tag. The prices are part of the story, not real data.
lyrics.srt -> assets/caption_NN.png + the caption rows of text_layers.json.
assets/title.png: the opening title, text = the film name in brief.md. Its motion is data in text_layers.json.
lyrics.srt is created once from lyrics.txt and song_structure.json. After that, edit its times by hand.
"""
import json
import re
from pathlib import Path

from bidi import get_display
from PIL import Image, ImageDraw, ImageFilter, ImageFont

K = 2  # drawn at twice the size used in the film
font = lambda s: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", s * K)
Path("assets").mkdir(exist_ok=True)


def tag(name, price, old=None):
    """A cardboard price tag on a string; a new price stands under the old one, which is crossed out."""
    w, h = 330 * K, 300 * K
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line((w / 2, 0, w / 2, 70 * K), fill=(225, 215, 195, 255), width=3 * K)
    d.rounded_rectangle((8 * K, 48 * K, w - 8 * K, h - 8 * K), 16 * K, fill=(246, 238, 220, 255), outline=(120, 90, 60, 255), width=4 * K)
    d.ellipse((w / 2 - 9 * K, 58 * K, w / 2 + 9 * K, 76 * K), fill=(90, 70, 50, 255))
    ink, red = (45, 35, 30, 255), (200, 30, 30, 255)
    if old:
        d.text((w / 2, 116 * K), old, font=font(48), fill=ink, anchor="mm")
        d.line((w / 2 - 85 * K, 128 * K, w / 2 + 85 * K, 104 * K), fill=red, width=6 * K)
        d.text((w / 2, 212 * K), price, font=font(84), fill=red, anchor="mm")
    else:
        d.text((w / 2, 176 * K), price, font=font(92), fill=ink, anchor="mm")
    im.save(f"assets/{name}.png")


tag("price_old", "₪900")
tag("price_new", "₪1,200", "₪900")



def card(name, top, big, color):
    """A small page: a calendar month, or the money counted so far."""
    w, h = 240 * K, 250 * K
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4 * K, 4 * K, w - 4 * K, h - 4 * K), 18 * K, fill=(250, 248, 242, 255), outline=(60, 50, 45, 255), width=4 * K)
    d.rounded_rectangle((4 * K, 4 * K, w - 4 * K, 76 * K), 18 * K, fill=color)
    d.text((w / 2, 40 * K), get_display(top, base_dir="R"), font=font(40), fill="white", anchor="mm")
    d.text((w / 2, 162 * K), big, font=font(100 if len(big) < 3 else 80), fill=(45, 35, 30, 255), anchor="mm")
    im.save(f"assets/{name}.png")


def window():
    """The shop window: a wooden frame and light reflected on the glass."""
    w, h = 1280 * K, 720 * K
    shine = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(shine)
    for x, t, a in ((180, 150, 46), (380, 40, 34), (900, 220, 40), (1170, 50, 30)):
        d.polygon([((x + 200) * K, 0), ((x + 200 + t) * K, 0), ((x - 200 + t) * K, h), ((x - 200) * K, h)], fill=a)
    im = Image.new("RGBA", (w, h), (255, 250, 235, 0))
    im.putalpha(shine.filter(ImageFilter.GaussianBlur(6 * K)))
    d = ImageDraw.Draw(im)
    wood, dark = (84, 52, 32, 255), (48, 28, 18, 255)
    for box in ((0, 0, w, 26 * K), (0, h - 26 * K, w, h), (0, 0, 34 * K, h), (w - 34 * K, 0, w, h)):
        d.rectangle(box, fill=wood)
    d.rectangle((34 * K, 26 * K, w - 34 * K, h - 26 * K), outline=dark, width=5 * K)
    im.save("assets/window.png")


for n in range(1, 7):
    card(f"month_{n}", "חודש", str(n), (190, 60, 50, 255))
for n in (300, 600, 900):
    card(f"count_{n}", "ספרתי", f"₪{n}", (40, 120, 80, 255))
window()
RLM = "\u200f"  # keeps punctuation on the correct side in a right-to-left line
srt = Path("lyrics.srt")
if not srt.exists():
    words = [x.strip() for x in Path("lyrics.txt").read_text(encoding="utf-8").splitlines() if x.strip() and x[0] != "["]
    times = json.loads(Path("song_structure.json").read_text())["lines"]
    if len(words) != len(times):
        raise SystemExit(f"{len(words)} lyric lines, {len(times)} timed lines")

    def stamp(s):
        ms = round(s * 1000)
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    srt.write_text("\n".join(f"{i}\n{stamp(l['start'])} --> {stamp(l['end'])}\n{RLM}{w}{RLM}\n"
                             for i, (w, l) in enumerate(zip(words, times), 1)), encoding="utf-8")

sec = lambda s: sum(float(x) * m for x, m in zip(s.replace(",", ".").split(":"), (3600, 60, 1)))
FW, FH, BASE = 1280, 720, 672  # film size, bottom edge of the caption box
rows = []
for block in re.split(r"\n\s*\n", srt.read_text(encoding="utf-8").strip()):
    num, when, text = block.split("\n", 2)
    a, b = map(sec, when.split(" --> "))
    text = text.replace(RLM, "").strip()
    f, shown = font(44), get_display(text, base_dir="R")
    x0, y0, x1, y1 = f.getbbox(shown, anchor="ls", stroke_width=3 * K)
    w, h = (x1 - x0) + 44 * K, 68 * K
    im = Image.new("RGBA", (w + w % 2, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, h - 1), 14 * K, fill=(0, 0, 0, 130))
    d.text((im.width / 2, h / 2), shown, font=f, fill="white", anchor="mm", stroke_width=3 * K, stroke_fill="black")
    name = f"assets/caption_{int(num):02d}.png"
    im.save(name)
    size = [im.width // K, h // K]
    if size[0] > FW * 0.9:
        raise SystemExit(f"caption {num} is too wide: {size[0]}")
    rows.append(dict(id=f"caption_{int(num):02d}", kind="caption", file=name, x=(FW - size[0]) // 2, y=BASE - size[1],
                     size=size, opacity=1, start=a, end=b, out="cut", why=text) | {"in": "cut"})
P = Path("text_layers.json")



def title(text, file, size):
    f, shown = font(size), get_display(text, base_dir="R")
    x0, _, x1, _ = f.getbbox(shown, anchor="mm")
    w, h = (x1 - x0) + 80 * K, 190 * K
    shadow = Image.new("RGBA", (w + w % 2, h), (0, 0, 0, 0))
    at = (shadow.width / 2, 78 * K)
    ImageDraw.Draw(shadow).text(at, shown, font=f, fill=(0, 0, 0, 230), anchor="mm", stroke_width=8 * K, stroke_fill=(0, 0, 0, 230))
    im = shadow.filter(ImageFilter.GaussianBlur(9 * K))
    d = ImageDraw.Draw(im)
    d.text(at, shown, font=f, fill="white", anchor="mm", stroke_width=3 * K, stroke_fill=(20, 20, 20, 255))
    d.rounded_rectangle((im.width / 2 - 150 * K, 152 * K, im.width / 2 + 150 * K, 160 * K), 4 * K, fill=(245, 158, 11, 255))
    im.save(file)
    if im.width // K > FW * 0.95:
        raise SystemExit(f"title is too wide: {im.width // K}")
    return dict(file=file, x=(FW - im.width // K) // 2, y=250, size=[im.width // K, h // K], opacity=1, why=text)


name = re.search(r"\*\*שם:\*\*\s*(.+)", Path("brief.md").read_text(encoding="utf-8")).group(1).strip()
opening = title(name, "assets/title.png", 104)
keep = [l for l in json.loads(P.read_text(encoding="utf-8"))["layers"] if l.get("kind") != "caption"] if P.exists() else []
if not any(l.get("kind") == "title" for l in keep):  # first draft; after that edit text_layers.json by hand
    b = [0.0] + json.loads(Path("beats.json").read_text())["beats"][1:]
    b.append(json.loads(Path("beats.json").read_text())["duration"])

    def layer(id, name, a, z, why, move_in="cut", out="cut", **more):
        w, h = Image.open(f"assets/{name}.png").size
        row = dict(id=id, file=f"assets/{name}.png", x=110, y=0, size=[w // K, h // K], opacity=1, start=b[a], end=b[z], out=out, why=why)
        return row | {"in": move_in} | ({"in_s": 0.6} if move_in != "cut" else {}) | ({"out_s": 0.6} if out == "fade" else {}) | more
    glass = dict(x=0)
    keep = [layer("window", "window", 4, 18, "חלון הראווה", **glass),
            dict(id="title", kind="title", **opening, start=b[1], end=b[9], out="fade", out_s=0.6) | {"in": "slide_left", "in_s": 0.6},
            layer("window tag", "window", 22, 26, "חלון הראווה", **glass),
            layer("price", "price_old", 22, 26, "הפתק: 900", "slide_down"),
            *[layer(f"month {n}", f"month_{n}", a, z, "החודשים עוברים", x=930, y=60) for n, a, z in ((1, 35, 37), (2, 37, 39), (3, 39, 41), (4, 84, 86), (5, 86, 88), (6, 88, 90))],
            *[layer(f"count {n}", f"count_{n}", a, z, "סופרים על הדלפק", x=930, y=60) for n, a, z in ((300, 115, 117), (600, 117, 119), (900, 119, 121))],
            layer("window again", "window", 136, 148, "חזרה לחנות", **glass),
            layer("new price", "price_new", 136, 148, "המחיר החדש: מתקרב לאט", grow=1.45),
            layer("window end", "window", 148, 158, "הגיטרה נשארת מאחורי הזכוכית", **glass)]
P.write_text('{"layers": [\n' + ",\n".join(" " + json.dumps(l, ensure_ascii=False) for l in keep + rows) + "\n]}\n", encoding="utf-8")
print(f"assets: {len(keep)} layers, {len(rows)} captions, {rows[0]['start']}-{rows[-1]['end']} s")

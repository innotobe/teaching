"""The Optimiseus map with the Golden Path, version 2: the shortest route to Ithaca,
   Athena's Guidance (Ch. 2) and Troy (Ch. 3) -> The Underworld (Ch. 12) -> Scylla & Charybdis (merit function)
   -> Ithaca (Ch. 19), a note for the Shampoo / SOAP / Muon session on deck after the Sirens,
   and cards 1, 2, 7, 8, 9 of the bottom strip marked in gold.

   Reads   Nocedal/Optimiseus Map.jpg                  (not changed)
   Writes  Nocedal/Optimiseus Map - Golden Path v2.jpg
   Run from anywhere:  python3 "src/Optimiseus Map - Golden Path v2.py"
   Needs Pillow, numpy, scipy, and the FreeSerif and DejaVu Serif fonts."""
import os
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, "Nocedal", "Optimiseus Map.jpg")
OUT = os.path.join(REPO, "Nocedal", "Optimiseus Map - Golden Path v2.jpg")
S = 4                                             # supersampling
GOLD, EDGE = (255, 204, 36, 255), (84, 50, 8, 255)
PARCH, BROWN, INK = (248, 234, 200, 242), (112, 78, 36, 255), (60, 36, 10, 255)
SERIF_BI = "/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf"
SERIF_B = "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf"
SERIF_I = "/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"

base = Image.open(SRC).convert("RGBA")
W, H = base.size
sc = lambda p: (p[0] * S, p[1] * S)

def layer():
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def put(img, lay):
    return Image.alpha_composite(img.convert("RGBA"), lay.resize((W, H), Image.LANCZOS))

def spline(pts, n=40):                            # Catmull-Rom through the way points
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, (P[i - 1], P[i], P[i + 1], P[i + 2]))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float))
    return out

def stroke(d, points, width, color):
    r = width * S / 2
    for a, b in zip(points[:-1], points[1:]):
        d.line([sc(a), sc(b)], fill=color, width=int(width * S))
    for p in points:
        x, y = sc(p); d.ellipse([x - r, y - r, x + r, y + r], fill=color)

def arrow_head(d, tip, direction, length, width, color, grow=0):
    ux, uy = direction / np.linalg.norm(direction)
    nx, ny = -uy, ux
    tx, ty = tip[0] + ux * grow, tip[1] + uy * grow
    bx, by = tip[0] - ux * (length + grow * 0.6), tip[1] - uy * (length + grow * 0.6)
    hw = width / 2 + grow
    d.polygon([sc((tx, ty)), sc((bx + nx * hw, by + ny * hw)), sc((bx - nx * hw, by - ny * hw))], fill=color)

def route(d, way, head=24, start_mark=True):
    pts = spline(way)
    direction = pts[-1] - pts[-6]
    unit = direction / np.linalg.norm(direction)
    body = [p for p in pts if np.linalg.norm(p - pts[-1]) > head * 0.75] + [pts[-1] - unit * head * 0.75]
    stroke(d, body, 11, EDGE); arrow_head(d, pts[-1], direction, head, 22, EDGE, grow=2.5)
    stroke(d, body, 6.5, GOLD); arrow_head(d, pts[-1], direction, head, 22, GOLD)
    if start_mark:
        x, y = sc(pts[0])
        for r, col in ((7 * S, EDGE), (4.5 * S, GOLD)):
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def ring(d, c, radius=21):
    x, y = sc(c)
    for rad, wd, col in ((radius + 2.2, 8.4, EDGE), (radius, 4.0, GOLD)):
        r = rad * S
        d.ellipse([x - r, y - r, x + r, y + r], outline=col, width=int(wd * S))

def note(d, box, lines):
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=6 * S, fill=PARCH, outline=BROWN, width=int(1.6 * S))
    for (x, y, text, font, size, color) in lines:
        d.text((x * S, y * S), text, font=ImageFont.truetype(font, int(size * S)), fill=color)

STOPS = [(42, 246), (236, 232), (873, 592), (1241, 390), (1207, 576)]      # badges 1, 2, 8, 7, 9 on the map
CARDS = {1: (13, 695, 164, 910), 2: (169, 695, 295, 910), 7: (937, 695, 1099, 910),
         8: (1103, 695, 1267, 910), 9: (1272, 695, 1426, 910)}             # cards of the Golden Path in the bottom strip
CARD_BADGES = {1: (36, 714), 2: (190, 714), 7: (956, 714), 8: (1122, 714), 9: (1291, 714)}

# ---- leg 1: from badge 2 (Troy), out through the harbour, then straight across to the Underworld
lay, d = layer()
route(d, [(252, 247), (272, 284), (298, 334), (326, 384), (352, 416), (392, 432), (425, 446), (436, 462),
          (455, 480), (490, 489), (620, 489), (760, 489), (808, 485)], start_mark=False)
out = put(base, lay)

# ---- legs 2 and 3: the arrows Underworld -> Scylla & Charybdis -> Ithaca are repainted in gold
src = np.array(base.convert("RGB")).astype(int)
red = (src[..., 0] > 160) & (src[..., 1] < 90) & (src[..., 2] < 100)
region = np.zeros_like(red); region[380:590, 930:1259] = True
region[500:590, 1226:1259] = False                                        # the town of Ithaca: red flags and roofs
red = ndi.binary_closing(red & region, iterations=1)
lab, n = ndi.label(red)
sizes = ndi.sum(red, lab, range(1, n + 1))
red = np.isin(lab, [i + 1 for i, a in enumerate(sizes) if a >= 3])
yy, xx = np.mgrid[0:H, 0:W]
badge = np.zeros_like(red)
for cx, cy in STOPS:
    badge |= (xx - cx) ** 2 + (yy - cy) ** 2 <= 17.5 ** 2
red &= ~badge
disk = (np.mgrid[-6:7, -6:7] ** 2).sum(0) <= 36
path = ndi.binary_closing(np.pad(red, 12), structure=disk)[12:-12, 12:-12]  # join the dashes
dist = ndi.distance_transform_edt(~path)
arr = np.array(out.convert("RGB")).astype(float)
keep = region & ~badge
for alpha, color in ((np.clip(5.2 - dist, 0, 1) * keep, EDGE[:3]), (np.clip(2.6 - dist, 0, 1) * keep, GOLD[:3])):
    for c in range(3):
        arr[..., c] = arr[..., c] * (1 - alpha) + color[c] * alpha
out = Image.fromarray(arr.clip(0, 255).astype("uint8"))

# ---- the four stops, the legend, and the note for the session on deck
lay, d = layer()
for c in STOPS:
    ring(d, c)
note(d, (258, 639, 590, 688), [
    (306, 644, "The Golden Path to Ithaca", SERIF_BI, 17, INK),
    (270, 668, "Ch. 2, 3  →  Ch. 12  →  merit function  →  Ch. 19", DEJAVU, 11.5, (150, 20, 20, 255))])
for k, (x0, y0, x1, y1) in CARDS.items():                          # gold cards in the bottom strip
    box = [(x0 - 3) * S, (y0 - 3) * S, (x1 + 3) * S, (y1 + 3) * S]      # the frame sits on the card border, not on the text
    d.rounded_rectangle(box, radius=6 * S, fill=(255, 212, 60, 44))
    d.rounded_rectangle(box, radius=6 * S, outline=EDGE, width=int(5.4 * S))
    inner = [box[0] + 1.2 * S, box[1] + 1.2 * S, box[2] - 1.2 * S, box[3] - 1.2 * S]
    d.rounded_rectangle(inner, radius=5 * S, outline=GOLD, width=int(3.0 * S))
    ring(d, CARD_BADGES[k], radius=15.5)
seg = [np.array((270.0, 655.0)), np.array((298.0, 655.0))]
stroke(d, seg, 9, EDGE); stroke(d, seg, 5, GOLD)
note(d, (1203, 207, 1362, 246), [
    (1211, 209, "Untied, on deck:", SERIF_I, 13.5, INK),
    (1211, 225, "Shampoo · SOAP · Muon", SERIF_B, 13.5, (150, 20, 20, 255))])
out = put(out, lay).convert("RGB")

out.save(OUT, quality=95)
print("saved", OUT, out.size)

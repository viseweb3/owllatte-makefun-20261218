"""A sleepy owl barista's first latte art: one hilariously crooked heart.
Drawn with Pillow; no text anywhere in the picture."""

from PIL import Image, ImageDraw
import math, os

S = 2  # supersample, downscale to 1024

class D:
    """Draw in 1024-space on a 2048 canvas."""
    def __init__(self, img):
        self.d = ImageDraw.Draw(img, "RGBA")
    def _b(self, box):
        return [v * S for v in box]
    def _p(self, pts):
        return [(x * S, y * S) for x, y in pts]
    def ellipse(self, box, **kw):
        self.d.ellipse(self._b(box), **kw)
    def circle(self, cx, cy, r, **kw):
        self.ellipse([cx - r, cy - r, cx + r, cy + r], **kw)
    def rect(self, box, **kw):
        self.d.rectangle(self._b(box), **kw)
    def rrect(self, box, rad, **kw):
        self.d.rounded_rectangle(self._b(box), radius=rad * S, **kw)
    def poly(self, pts, **kw):
        self.d.polygon(self._p(pts), **kw)
    def line(self, pts, fill, width=6, joint="curve"):
        self.d.line(self._p(pts), fill=fill, width=int(width * S), joint=joint)
    def arc(self, box, a0, a1, fill, width=6):
        self.d.arc(self._b(box), a0, a1, fill=fill, width=int(width * S))
    def pieslice(self, box, a0, a1, **kw):
        self.d.pieslice(self._b(box), a0, a1, **kw)
    def curve(self, pts, fill, width=6):
        """Smooth curve through points (Catmull-Rom)."""
        p = [pts[0]] + list(pts) + [pts[-1]]
        out = []
        for i in range(len(p) - 3):
            for t in [j / 24 for j in range(24)]:
                x = 0.5 * ((2 * p[i+1][0]) + (-p[i][0] + p[i+2][0]) * t
                           + (2*p[i][0] - 5*p[i+1][0] + 4*p[i+2][0] - p[i+3][0]) * t*t
                           + (-p[i][0] + 3*p[i+1][0] - 3*p[i+2][0] + p[i+3][0]) * t*t*t)
                y = 0.5 * ((2 * p[i+1][1]) + (-p[i][1] + p[i+2][1]) * t
                           + (2*p[i][1] - 5*p[i+1][1] + 4*p[i+2][1] - p[i+3][1]) * t*t
                           + (-p[i][1] + 3*p[i+1][1] - 3*p[i+2][1] + p[i+3][1]) * t*t*t)
                out.append((x, y))
        out.append(pts[-1])
        self.line(out, fill, width)

def heart_pts(cx, cy, size, rot_deg=0, squash=1.0):
    pts = []
    r = math.radians(rot_deg)
    for i in range(80):
        t = 2 * math.pi * i / 80
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        x, y = x * size / 16, -y * size / 16 * squash
        pts.append((cx + x * math.cos(r) - y * math.sin(r),
                    cy + x * math.sin(r) + y * math.cos(r)))
    return pts

def save(img):
    os.makedirs("/output", exist_ok=True)
    img.resize((1024, 1024), Image.LANCZOS).convert("RGB").save(
        "/output/entry.png", optimize=True)

INK = (74, 52, 44)
img = Image.new("RGB", (2048, 2048), (250, 230, 205))
d = D(img)

# cozy cafe wall, morning window, hanging lamps, shelf of cups
for i in range(26):
    d.rect([0, i * 28, 1024, i * 28 + 29], fill=(250 - i, 230 - i, 205 - i))
d.rrect([640, 70, 970, 430], 30, fill=(255, 248, 230), outline=INK, width=7 * S)
d.rect([658, 88, 952, 412], fill=(255, 224, 168))
d.circle(880, 160, 44, fill=(255, 205, 66), outline=(230, 160, 40), width=5 * S)
for a in range(0, 360, 45):
    r = math.radians(a)
    d.line([(880 + 56 * math.cos(r), 160 + 56 * math.sin(r)),
            (880 + 74 * math.cos(r), 160 + 74 * math.sin(r))], (240, 175, 50), 8)
d.ellipse([664, 300, 830, 356], fill=(255, 255, 255))
d.line([(805, 88), (805, 412)], INK, 6)
d.line([(658, 250), (952, 250)], INK, 6)
for lx in (170, 430):
    d.line([(lx, 0), (lx, 92)], INK, 6)
    d.poly([(lx - 58, 152), (lx + 58, 152), (lx + 26, 92), (lx - 26, 92)],
           fill=(84, 140, 140), outline=INK, width=6 * S)
    d.circle(lx, 168, 20, fill=(255, 226, 140), outline=INK, width=4 * S)
    d.circle(lx, 176, 66, fill=(255, 226, 140, 60))
d.rrect([60, 300, 470, 326], 10, fill=(150, 100, 70), outline=INK, width=5 * S)
for i, cx in enumerate((120, 215, 310, 405)):
    col = [(232, 110, 96), (110, 180, 200), (240, 190, 80), (150, 200, 150)][i]
    d.rrect([cx - 34, 252, cx + 34, 300], 10, fill=col, outline=INK, width=5 * S)
    d.arc([cx + 26, 258, cx + 58, 292], -80, 80, INK, 6)

# counter
d.rect([0, 760, 1024, 1024], fill=(168, 112, 76))
d.rect([0, 730, 1024, 778], fill=(196, 140, 96), outline=INK, width=6 * S)
for x in range(70, 1024, 130):
    d.line([(x, 790), (x, 1024)], (146, 94, 62), 6)

# --- the owl: tiny, ruffled, one eye shut, wearing a cafe apron ---
OWL = (146, 104, 78); OWLD = (112, 76, 54); CREAM = (255, 238, 214)
OX, OY = 360, 520
# ear tufts, one flopped right over
d.poly([(OX - 150, OY - 150), (OX - 196, OY - 268), (OX - 70, OY - 196)],
       fill=OWL, outline=INK, width=7 * S)
d.poly([(OX + 96, OY - 196), (OX + 216, OY - 238), (OX + 196, OY - 128)],
       fill=OWL, outline=INK, width=7 * S)
# body
d.ellipse([OX - 205, OY - 215, OX + 205, OY + 275], fill=OWL, outline=INK, width=8 * S)
for (x, y) in [(OX - 168, OY - 60), (OX + 160, OY - 90), (OX - 180, OY + 60), (OX + 178, OY + 30)]:
    d.arc([x - 26, y - 20, x + 26, y + 20], 20, 160, OWLD, 7)
# face disc
d.ellipse([OX - 158, OY - 190, OX + 158, OY + 62], fill=CREAM, outline=INK, width=5 * S)
# left eye shut in a sleepy arc, right eye half-mast, both drooping
d.arc([OX - 122, OY - 118, OX - 34, OY - 52], 15, 165, INK, 11)
d.circle(OX + 78, OY - 88, 42, fill=(255, 255, 255), outline=INK, width=6 * S)
d.circle(OX + 88, OY - 72, 19, fill=INK)
d.circle(OX + 95, OY - 80, 6, fill=(255, 255, 255))
d.pieslice([OX + 36, OY - 130, OX + 120, OY - 46], 180, 360, fill=CREAM)
d.line([(OX + 36, OY - 88), (OX + 120, OY - 88)], INK, 7)
for dx in (-78, 78):  # heavy lids / brow tufts sagging
    d.curve([(OX + dx - 52, OY - 140), (OX + dx, OY - 122), (OX + dx + 52, OY - 142)], OWLD, 12)
# tiny beak, mid-yawn
d.poly([(OX - 24, OY - 44), (OX + 24, OY - 44), (OX, OY - 8)],
       fill=(240, 160, 60), outline=INK, width=5 * S)
d.ellipse([OX - 20, OY - 2, OX + 20, OY + 34], fill=(150, 80, 80), outline=INK, width=4 * S)
d.circle(OX - 128, OY - 30, 26, fill=(250, 180, 150))
d.circle(OX + 128, OY - 30, 26, fill=(250, 180, 150))
# apron with pocket and a coffee splash
d.poly([(OX - 128, OY + 78), (OX + 128, OY + 78), (OX + 158, OY + 272), (OX - 158, OY + 272)],
       fill=(96, 150, 150), outline=INK, width=7 * S)
d.line([(OX - 92, OY + 78), (OX - 60, OY + 8)], (96, 150, 150), 20)
d.line([(OX + 92, OY + 78), (OX + 60, OY + 8)], (96, 150, 150), 20)
d.rrect([OX - 58, OY + 178, OX + 58, OY + 252], 14, fill=(80, 132, 132), outline=INK, width=5 * S)
d.circle(OX + 84, OY + 128, 17, fill=(120, 74, 44))
d.circle(OX + 108, OY + 152, 9, fill=(120, 74, 44))
# left wing braced on the counter, propping the owl up
d.curve([(OX - 188, OY + 60), (OX - 262, OY + 168), (OX - 238, OY + 252)], OWL, 74)
d.curve([(OX - 188, OY + 60), (OX - 262, OY + 168), (OX - 238, OY + 252)], INK, 4)
for i in range(3):
    d.line([(OX - 262 + i * 22, OY + 240), (OX - 268 + i * 22, OY + 272)], OWLD, 8)
# feet on the counter edge
for dx in (-70, 70):
    for tdx in (-24, 0, 24):
        d.line([(OX + dx, OY + 272), (OX + dx + tdx, OY + 300)], (240, 160, 60), 11)

# --- the mug, front and centre-right, coffee surface in full view ---
MX, MY = 712, 806
d.ellipse([MX - 218, MY + 118, MX + 218, MY + 168], fill=(0, 0, 0, 46))
d.arc([MX + 150, MY - 62, MX + 292, MY + 96], -78, 78, (214, 92, 84), 34)
d.arc([MX + 150, MY - 62, MX + 292, MY + 96], -78, 78, INK, 4)
d.poly([(MX - 196, MY - 92), (MX + 196, MY - 92), (MX + 158, MY + 132), (MX - 158, MY + 132)],
       fill=(226, 104, 94), outline=INK, width=8 * S)
d.ellipse([MX - 196, MY - 138, MX + 196, MY - 46], fill=(255, 244, 226), outline=INK, width=8 * S)
d.ellipse([MX - 172, MY - 126, MX + 172, MY - 58], fill=(150, 92, 54))
# the crooked heart: tilted hard, one lobe huge, dripping off-centre
d.poly(heart_pts(MX - 14, MY - 88, 92, rot_deg=26, squash=0.52), fill=(255, 240, 214))
d.circle(MX + 74, MY - 70, 17, fill=(255, 240, 214))
d.circle(MX + 104, MY - 80, 10, fill=(255, 240, 214))
d.curve([(MX - 66, MY - 58), (MX - 58, MY - 26), (MX - 66, MY + 4)], (255, 240, 214), 15)
# steam curls, one shaped suspiciously like a yawn
for (sx, ph) in [(MX - 96, 0), (MX + 6, 40), (MX + 104, 80)]:
    d.curve([(sx, MY - 168), (sx - 26, MY - 222), (sx + 22, MY - 272), (sx - 8, MY - 326)],
            (190, 200, 210), 11)
# saucer + spoon + spilt drops
d.ellipse([MX - 240, MY + 122, MX + 240, MY + 178], fill=(255, 244, 226), outline=INK, width=6 * S)
d.curve([(MX - 300, MY + 168), (MX - 196, MY + 150)], (180, 186, 196), 13)
d.ellipse([MX - 356, MY + 150, MX - 292, MY + 186], fill=(200, 206, 216), outline=INK, width=4 * S)
for (x, y, r) in [(MX - 262, MY + 96, 13), (MX + 248, MY + 116, 10), (MX - 210, MY + 128, 8)]:
    d.circle(x, y, r, fill=(150, 92, 54))

# --- right wing holding the milk pitcher, pouring a wobbly stream ---
PX, PY = 588, 470
d.curve([(OX + 182, OY + 30), (PX - 66, PY + 66), (PX - 44, PY + 22)], OWL, 70)
d.curve([(OX + 182, OY + 30), (PX - 66, PY + 66), (PX - 44, PY + 22)], INK, 4)
# stream first (behind pitcher lip, into the mug, off-centre like the heart)
d.curve([(PX + 88, PY + 34), (PX + 128, PY + 128), (MX - 30, MY - 104)], (255, 248, 232), 17)
d.curve([(PX + 88, PY + 34), (PX + 128, PY + 128), (MX - 30, MY - 104)], (226, 210, 188), 4)
for (x, y) in [(PX + 122, PY + 150), (MX - 78, MY - 138), (MX + 26, MY - 146)]:
    d.circle(x, y, 9, fill=(255, 248, 232), outline=(226, 210, 188), width=3 * S)
# pitcher, tilted at a sleepy angle
d.poly([(PX - 76, PY - 64), (PX + 66, PY - 96), (PX + 96, PY + 22),
        (PX + 44, PY + 96), (PX - 52, PY + 88), (PX - 88, PY + 6)],
       fill=(196, 204, 214), outline=INK, width=7 * S)
d.poly([(PX + 66, PY - 96), (PX + 118, PY - 60), (PX + 96, PY + 22)],
       fill=(196, 204, 214), outline=INK, width=7 * S)
d.ellipse([PX - 70, PY - 92, PX + 72, PY - 52], fill=(255, 248, 232), outline=INK, width=6 * S)
d.arc([PX - 128, PY - 56, PX - 40, PY + 52], 80, 285, (150, 160, 172), 20)
d.curve([(PX - 40, PY - 20), (PX - 6, PY + 44), (PX + 34, PY + 66)], (226, 232, 240), 12)
# wing feathers gripping the handle
for i in range(3):
    d.line([(PX - 96 + i * 16, PY + 6 + i * 20), (PX - 66 + i * 16, PY + 26 + i * 20)], OWLD, 10)

save(img)

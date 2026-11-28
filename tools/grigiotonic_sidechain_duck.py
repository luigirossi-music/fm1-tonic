#!/usr/bin/env python3
"""FM1 Tonic - Grigiotonic SIDECHAIN page: the minimalistic DUCK (drawing only, nothing in the firmware).
One blue silhouette, facing right, with feet. It bows when the gain reduction IMPULSE starts
(fixed bow, NOT proportional to the dB), then stands up again.
Usage (from the wip folder):  python3 tools/grigiotonic_sidechain_duck.py
Makes docs/grigiotonic_sidechain_duck_poses.png, _quiet.png and _ducking.png"""
import math, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SS = 4  # supersampling

def bez(p0, p1, p2, p3, n=60):
    out = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        out.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],
                    u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    return out

def lerp(a, b, t): return a + (b - a) * t
def ease(t): return t * t * (3 - 2 * t)

def duck_mask(bow, W, H, fx, fy, scale=1.0):
    """bow 0 = standing tall, 1 = fully bowed. fx,fy = feet position (px, y down).
    Returns (L mask, eye-layer RGBA-free mask of the white cut-outs, lines mask)."""
    s = SS * scale
    m = Image.new("L", (W * SS, H * SS), 0)
    d = ImageDraw.Draw(m)
    cut = Image.new("L", (W * SS, H * SS), 0)
    cd = ImageDraw.Draw(cut)
    wing = Image.new("L", (W * SS, H * SS), 0)
    wd = ImageDraw.Draw(wing)
    e = ease(bow)
    def P(x, y):                      # world (x right, y up, feet = 0,0) -> pixel
        return ((fx + x * scale) * SS, (fy - y * scale) * SS)
    # --- body: rotated about the hip, front goes down when bowing
    hip = (0, 44)
    tilt = math.radians(lerp(4, -17, e))          # negative = clockwise (front down)
    def R(x, y):
        dx, dy = x - hip[0], y - hip[1]
        c, sn = math.cos(tilt), math.sin(tilt)
        return (hip[0] + dx * c - dy * sn, hip[1] + dx * sn + dy * c)
    body = []
    for i in range(72):
        u = 2 * math.pi * i / 72
        x = 6 + 66 * math.cos(u)
        y = 64 + 42 * math.sin(u) * (1 + 0.10 * math.cos(u))
        body.append(R(x, y))
    d.polygon([P(*p) for p in body], fill=255)
    # wing: darker teardrop on the body, it LIFTS when the duck bows (startled)
    lift = math.radians(lerp(0, 26, e))
    wpts = []
    for i in range(48):
        u = 2 * math.pi * i / 48
        x = -2 + 42 * math.cos(u) + 14 * (1 + math.cos(u)) * 0
        y = 62 + 17 * math.sin(u) * (1 - 0.35 * math.cos(u))
        # rotate the wing about its front root (30,66) so the tip rises
        dx, dy = x - 30, y - 66
        c, sn = math.cos(lift), math.sin(lift)
        wpts.append(R(30 + dx * c - dy * sn, 66 + dx * sn + dy * c))
    wd.polygon([P(*q) for q in wpts], fill=255)
    tail = [R(-48, 84), R(-96, 100), R(-56, 56)]   # little pointed tail
    d.polygon([P(*p) for p in tail], fill=255)
    # --- legs and feet (stay on the ground)
    for lx in (-6, 20):
        d.line([P(lx, 38), P(lx + 1, 4)], fill=255, width=int(10 * s))
        d.polygon([P(lx - 6, 2), P(lx + 30, 2), P(lx + 2, 15)], fill=255)
    # --- neck
    base = R(50, 92)
    alpha = math.radians(lerp(80, -16, e))
    L = lerp(82, 74, e)
    head = (base[0] + L * math.cos(alpha), base[1] + L * math.sin(alpha))
    bt = math.radians(lerp(112, 20, e))            # tangent leaving the body (leans back = S shape)
    ht = math.radians(lerp(8, -30, e))             # direction the head looks
    p1 = (base[0] + 0.42 * L * math.cos(bt), base[1] + 0.42 * L * math.sin(bt))
    p2 = (head[0] - 0.40 * L * math.cos(ht), head[1] - 0.40 * L * math.sin(ht))
    pts = bez(base, p1, p2, head)
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        w = lerp(34, 19, i / (n - 1)) * 0.5
        px, py = P(x, y)
        d.ellipse([px - w * s, py - w * s, px + w * s, py + w * s], fill=255)
    # --- head + beak
    hx, hy = P(*head)
    ca, sa = math.cos(ht), math.sin(ht)
    hr = 16 * s
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=255)
    bk = [(head[0] + 6 * ca - 9 * sa, head[1] + 6 * sa + 9 * ca),
          (head[0] + 36 * ca - 2 * sa, head[1] + 36 * sa + 2 * ca),
          (head[0] + 34 * ca + 5 * sa, head[1] + 34 * sa - 5 * ca),
          (head[0] + 6 * ca + 8 * sa, head[1] + 6 * sa - 8 * ca)]
    d.polygon([P(*p) for p in bk], fill=255)
    # --- eye: big round eye with a pupil when standing, a closed determined line + brow when bowed
    ex, ey = head[0] + 3 * ca - 6 * sa, head[1] + 3 * sa + 6 * ca
    eyedark = Image.new("L", (W * SS, H * SS), 0)
    ed = ImageDraw.Draw(eyedark)
    if e < 0.5:
        r = 6.2 * s
        px, py = P(ex, ey)
        cd.ellipse([px - r, py - r, px + r, py + r], fill=255)
        r2 = 3.0 * s
        qx, qy = P(ex + 1.6, ey - 0.4)
        ed.ellipse([qx - r2, qy - r2, qx + r2, qy + r2], fill=255)
    else:
        # angry half-closed eye: lower half white + pupil, flat lid, slanted white brow above
        r = 6.4 * s
        px, py = P(ex, ey)
        cd.pieslice([px - r, py - r, px + r, py + r], 0, 180, fill=255)
        r2 = 3.0 * s
        qx, qy = P(ex + 1.8, ey - 1.8)
        ed.ellipse([qx - r2, qy - r2, qx + r2, qy + r2], fill=255)
        a, b = P(ex - 9, ey + 8), P(ex + 8, ey + 2)
        cd.line([a, b], fill=255, width=int(3.0 * s))
    # --- pecking lines (his drawing), only near the bottom of the bow
    lines = Image.new("L", (W * SS, H * SS), 0)
    ld = ImageDraw.Draw(lines)
    k = max(0.0, (e - 0.45) / 0.55)
    if k > 0:
        cx, cy = head[0] - 2 * sa * 0 + 0, head[1] + 2
        for ang, l0, l1 in ((128, 24, 46), (90, 25, 52), (52, 24, 46)):
            a = math.radians(ang)
            l1k = lerp(l0 + 4, l1, k)
            ld.line([P(cx + l0 * math.cos(a), cy + l0 * math.sin(a)),
                     P(cx + l1k * math.cos(a), cy + l1k * math.sin(a))], fill=255, width=int(5 * s))
    # head tuft: two little feathers on top that flop forward when bowed
    tf = math.radians(lerp(98, 150, e))
    for off, ln in ((-3, 20), (4, 15)):
        a0 = (head[0] + off, head[1] + 13)
        a1 = (a0[0] + ln * math.cos(tf + off * 0.02), a0[1] + ln * math.sin(tf + off * 0.02))
        d.line([P(*a0), P(*a1)], fill=255, width=int(5 * s))
    return m, cut, lines, wing, eyedark

def paint(img, bow, fx, fy, scale=1.0, ground=True):
    W, H = img.size
    m, cut, lines, wing, eyedark = duck_mask(bow, W, H, fx, fy, scale)
    # soft ground shadow
    if ground:
        sh = Image.new("L", (W * SS, H * SS), 0)
        sd = ImageDraw.Draw(sh)
        sd.ellipse([(fx - 70 * scale) * SS, (fy - 3 * scale) * SS, (fx + 80 * scale) * SS, (fy + 9 * scale) * SS], fill=90)
        sh = sh.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(4 * scale))
        img.paste((120, 120, 124), (0, 0), sh)
    # drop shadow of the duck (neumorphic)
    ds = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
    ds = ds.point(lambda v: int(v * 0.28))
    img.paste((110, 110, 118), (3, 5), ds)
    # blue vertical gradient fill, as the pads
    top, bot = (70, 200, 240), (28, 142, 220)
    grad = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(grad)
    y0, y1 = fy - 215 * scale, fy
    for y in range(H):
        t = min(1, max(0, (y - y0) / (y1 - y0)))
        gd.line([(0, y), (W, y)], fill=tuple(int(lerp(a, b, t)) for a, b in zip(top, bot)))
    img.paste(grad, (0, 0), m.resize((W, H), Image.LANCZOS))
    img.paste((18, 104, 190), (0, 0), wing.resize((W, H), Image.LANCZOS).point(lambda v: int(v * 0.55)))
    img.paste((235, 238, 240), (0, 0), cut.resize((W, H), Image.LANCZOS))
    img.paste((30, 40, 70), (0, 0), eyedark.resize((W, H), Image.LANCZOS))
    img.paste((150, 100, 225), (0, 0), lines.resize((W, H), Image.LANCZOS))  # impact lines: soft purple = the GR colour

def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    docs = os.path.join(here, "..", "docs")
    # 1) strip of poses
    frames = [("0 UP", 0.0), ("1", 0.25), ("2", 0.5), ("3", 0.75), ("4 BOW", 1.0)]
    W, H = 1750, 400
    strip = Image.new("RGB", (W, H), (200, 200, 200))
    d = ImageDraw.Draw(strip)
    for i, (name, b) in enumerate(frames):
        paint(strip, b, 150 + i * 340, 360, 1.25)
        d.text((60 + i * 340, 10), name, fill=(90, 90, 90), font=font(22))
    strip.save(os.path.join(docs, "grigiotonic_sidechain_duck_poses.png"))
    # 2) on the approved pictures, in the empty space right of the INPUT knob
    for src, out, bow in (("grigiotonic_sidechain_quiet_mockup.png", "grigiotonic_sidechain_duck_quiet.png", 0.0),
                          ("grigiotonic_sidechain_mockup.png", "grigiotonic_sidechain_duck_ducking.png", 1.0)):
        im = Image.open(os.path.join(docs, src)).convert("RGB")
        paint(im, bow, 655, 905, 1.2, ground=False)
        im.save(os.path.join(docs, out))

if __name__ == "__main__":
    main()

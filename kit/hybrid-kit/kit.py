# Hybrid editing kit: RGBA sprites drawn with Pillow, pasted onto RGB uint8 frames (OpenCV/numpy).
import math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
F = '/root/faceless-shorts/hybrid-kit/fonts/'
INK = (18, 10, 6)
clamp = lambda v, a=0.0, b=1.0: max(a, min(b, v))
lerp = lambda a, b, t: a + (b - a) * t
seg = lambda t, a, b: clamp((t - a) / ((b - a) or 1e-6))
eo = lambda t: 1 - (1 - t) ** 3
eio = lambda t: 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def eob(t):
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2
def hexc(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
_FC = {}
def font(name, size):
    k = (name, size)
    if k not in _FC: _FC[k] = ImageFont.truetype(F + name, size)
    return _FC[k]
_TC = {}
def txt(text, size, col, fname='Anton.ttf', stroke=6, scol=INK):
    k = (text, size, col, fname, stroke, scol)
    if k in _TC: return _TC[k]
    f = font(fname, size); b = f.getbbox(text, stroke_width=stroke); w, h = b[2] - b[0] + 8, b[3] - b[1] + 8
    im = Image.new('RGBA', (max(1, w), max(1, h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((4 - b[0], 4 - b[1]), text, font=f, fill=tuple(col) + (255,), stroke_width=stroke, stroke_fill=tuple(scol) + (255,))
    a = np.array(im); _TC[k] = a; return a
def label(text, size, col, bg=(14, 14, 22)):
    t = txt(text, size, col, 'Anton.ttf', 0); h, w = t.shape[:2]; pw, ph = w + size, h + size // 2
    im = Image.new('RGBA', (pw + 8, ph + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, pw + 3, ph + 3), radius=ph // 2, fill=bg + (235,), outline=tuple(col) + (255,), width=5)
    a = np.array(im); y0, x0 = (ph + 8 - h) // 2, (pw + 8 - w) // 2; _blend(a, t, x0, y0); return a
def _wrap(text, n):
    out, cur = [], ''
    for w in text.split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    if cur: out.append(cur)
    return out
def bubble(text, size, col, tail='down', wrap=16, fill=(255, 255, 255), tcol=INK):
    lines = _wrap(text, wrap); ts = [txt(l, size, tcol, 'Anton.ttf', 0) for l in lines]
    w = max(t.shape[1] for t in ts) + size * 1.2; lh = int(size * 1.15); h = lh * len(ts) + size * 0.8; w, h = int(w), int(h)
    th = int(size * 0.9) if tail != 'none' else 0
    im = Image.new('RGBA', (w + 12, h + th + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, w + 5, h + 5), radius=int(size * 0.6), fill=tuple(fill) + (255,), outline=INK + (255,), width=6)
    if tail == 'down': d.polygon([(w * 0.3, h), (w * 0.3 + th, h), (w * 0.22, h + th)], fill=tuple(fill) + (255,), outline=INK + (255,)); d.line([(w * 0.3 + 3, h + 4), (w * 0.3 + th - 3, h + 4)], fill=tuple(fill) + (255,), width=8)
    a = np.array(im); y = int(size * 0.4) + 6
    for t in ts: _blend(a, t, (w + 12 - t.shape[1]) // 2, y); y += lh
    return a
def _blend(dst, src, x, y):
    h, w = src.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32); d = dst[y0:y1, x0:x1].astype(np.float32); sa = s[..., 3:4] / 255.0
    d[..., :3] = s[..., :3] * sa + d[..., :3] * (1 - sa); d[..., 3:4] = np.maximum(d[..., 3:4], s[..., 3:4]); dst[y0:y1, x0:x1] = d.astype(np.uint8)
def paste(img, spr, x, y, k=1.0, alpha=1.0, anchor='c', rot=0):
    if k <= 0.01 or alpha <= 0.01: return
    s = spr
    if abs(k - 1) > 0.01 or rot:
        h, w = s.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, k)
        nw, nh = int(w * k * 1.0 + abs(math.sin(math.radians(rot))) * h * k) + 4, int(h * k + abs(math.sin(math.radians(rot))) * w * k) + 4
        M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2; s = cv2.warpAffine(s, M, (nw, nh), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    h, w = s.shape[:2]
    if anchor == 'tl': x0, y0 = int(x), int(y)
    else: x0, y0 = int(x - w / 2), int(y - h / 2)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    sub = s[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; a = (sub[..., 3:4].astype(np.float32) / 255.0) * clamp(alpha)
    roi = img[Y0:Y1, X0:X1]; roi[:] = (sub[..., :3] * a + roi * (1 - a)).astype(np.uint8)
def _p(p): return (int(p[0]), int(p[1]))
def line(img, a, b, col, th=6): cv2.line(img, _p(a), _p(b), col, int(th), cv2.LINE_AA)
def circ(img, c, r, fill=None, outline=INK, th=4):
    if fill is not None: cv2.circle(img, _p(c), int(r), fill, -1, cv2.LINE_AA)
    if outline is not None and th: cv2.circle(img, _p(c), int(r), outline, int(th), cv2.LINE_AA)
def ring(img, c, r, col, th=8):
    if r > 2: cv2.circle(img, _p(c), int(r), col, int(th), cv2.LINE_AA)
def rrect(img, x, y, w, h, r, fill=None, outline=INK, th=4):
    im = Image.new('RGBA', (int(w) + 2 * th + 4, int(h) + 2 * th + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((th + 2, th + 2, th + 2 + w, th + 2 + h), radius=int(r), fill=(tuple(fill) + (255,)) if fill is not None else None, outline=(tuple(outline) + (255,)) if outline is not None else None, width=int(th))
    paste(img, np.array(im), x - th - 2, y - th - 2, anchor='tl')
def poly(img, pts, fill=None, outline=INK, th=4):
    p = np.array([_p(q) for q in pts], np.int32)
    if fill is not None: cv2.fillPoly(img, [p], fill, cv2.LINE_AA)
    if outline is not None and th: cv2.polylines(img, [p], True, outline, int(th), cv2.LINE_AA)
def arrow(img, a, b, col, th=10, k=1.0):
    if k <= 0: return
    b2 = (lerp(a[0], b[0], k), lerp(a[1], b[1], k)); cv2.arrowedLine(img, _p(a), _p(b2), INK, int(th + 6), cv2.LINE_AA, tipLength=0.25); cv2.arrowedLine(img, _p(a), _p(b2), col, int(th), cv2.LINE_AA, tipLength=0.25)
def cross(img, c, s, col=(255, 60, 60), th=22, k=1.0):
    if k <= 0: return
    s *= k
    for (dx, dy) in [(1, 1), (1, -1)]:
        line(img, (c[0] - s * dx, c[1] - s * dy), (c[0] + s * dx, c[1] + s * dy), INK, th + 10); line(img, (c[0] - s * dx, c[1] - s * dy), (c[0] + s * dx, c[1] + s * dy), col, th)
def checkmark(img, c, s, col=(91, 227, 138), th=22, k=1.0):
    if k <= 0: return
    pts = [(c[0] - s, c[1]), (c[0] - s * 0.3, c[1] + s * 0.7), (c[0] + s, c[1] - s * 0.8)]
    for cc, tt in [(INK, th + 10), (col, th)]: cv2.polylines(img, [np.array([_p(p) for p in pts], np.int32)], False, cc, int(tt), cv2.LINE_AA)
def callout(img, lt, a, b, text, col, size=40):
    k = eo(seg(lt, 0, 0.35))
    if k <= 0: return
    b2 = (lerp(a[0], b[0], k), lerp(a[1], b[1], k)); line(img, a, b2, INK, 10); line(img, a, b2, col, 5); circ(img, a, 12, col, INK, 4)
    if k > 0.95: paste(img, label(text, size, col), b[0], b[1], eob(seg(lt, 0.3, 0.6)))

"""Shared helpers for the Phase 1 deck modules."""
import random
from lib2 import *  # noqa: F401,F403  (templates + primitives)
from lib2 import t_overview, t_anti, para, wrap, warn, LH, C, col

S = lambda **k: k  # slide dict helper


def ov(hl, q, topics, cols=3, compact=False):
    return lambda: t_overview(hl, q, topics, cols=cols, compact=compact)


def anti(items):
    return lambda: t_anti(items)


def card(x, y, w, h, c, title, body, cls='tr', badge=None):
    """A white card with a coloured edge, a bold title and wrapped body text."""
    g = [rect(x, y, w, h, c, fill='#ffffff'), rect(x, y, 6, h, c, rx=2, fill=col(c))]
    yy = y + 12
    if badge:
        sv, _ = chip(x + 18, yy, badge, c)
        g.append(sv)
        yy += 30
    p, yy = para(x + 18, yy, title, w - 32, 'tb')
    g.append(p)
    yy += 4
    for b in (body if isinstance(body, list) else [body]):
        o, yy = (item(x + 18, yy, b, w - 32, cls) if b[:1] in '✓✗⚠→•★$' else para(x + 18, yy, b, w - 32, cls))
        g.append(o)
        yy += 5
    if yy > y + h + 2:
        warn(f'card overflow {title!r} {yy:.0f}>{y + h:.0f}')
    return ''.join(g)


def banner(title, text, c='purple', y=430, h=90):
    return t_banner(title, text, c, y=y, h=h)


def note(x, y, s, c='gray', cls='ts', a='s'):
    return T(x, y, s, cls, a, c)


def scatter(cx, cy, n, spread, seed, c, r=4.5, fill=None):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        out.append(circ(round(cx + rnd.gauss(0, spread), 1), round(cy + rnd.gauss(0, spread * 0.8), 1), r, c, fill=fill or col(c), sw=1))
    return ''.join(out)

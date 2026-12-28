"""Reusable diagram templates for the RAG course deck (viewBox 840x540)."""
import math
from build_deck import (C, LH, e, col, rect, T, box, arrow, line, poly, pathA, lab, chip, chips, cyl,
                        diamond, circ, star, shorten, svg, text_block)

LH.update({'tr': 15.5})
CW = {'t': 6.9, 'tb': 7.7, 'ts': 5.9, 'tr': 6.45, 'tm': 6.6, 'tmx': 6.0, 'th': 8.2, 'tbig': 9.4}
WARN = []
CUR = ['']


def warn(msg):
    WARN.append(f'[{CUR[0]}] {msg}')


def tw(s, cls):
    return len(s) * CW[cls]


def wrap(s, maxw, cls):
    if tw(s, cls) <= maxw:
        return [s]
    words, out, cur = s.split(' '), [], ''
    for w in words:
        cand = (cur + ' ' + w).strip()
        if tw(cand, cls) <= maxw or not cur:
            cur = cand
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    for l in out:
        if tw(l, cls) > maxw + 2:
            warn(f'word too long for {maxw}px: {l!r}')
    return out


def para(x, y, s, w, cls='tr', c=None, a='s', lh=None):
    """Wrapped paragraph; y is the TOP. returns (svg, bottom_y)."""
    lh = lh or LH[cls]
    out = []
    for l in wrap(s, w, cls):
        out.append(T(x, y + lh * 0.74, l, cls, a, c))
        y += lh
    return ''.join(out), y


MARKC = {'✓': 'green', '✗': 'red', '⚠': 'amber', '→': 'teal', '•': 'gray', '★': 'amber'}


def item(x, y, s, w, cls='tr'):
    """Bulleted item; leading mark char gets colour. '$' prefix = mono line."""
    if s.startswith('$'):
        o, y2 = para(x, y, s[1:].strip(), w, 'tmx', 'ink')
        return o, y2
    m = s[0] if s and s[0] in MARKC else '•'
    body = s[1:].strip() if s and s[0] in MARKC else s
    o = T(x, y + LH[cls] * 0.74, m, cls, 's', MARKC[m])
    p, y2 = para(x + 16, y, body, w - 16, cls)
    return o + p, y2


def boxw(x, y, w, h, c, title, sub=None, fill=None, dash=False, tcls='tb', scls='ts', tcol=None):
    lines = [(l, tcls, tcol) for l in wrap(title, w - 16, tcls)]
    if sub:
        lines += [(l, scls, None) for l in wrap(sub, w - 16, scls)]
    need = sum(LH[c2] for _, c2, _ in lines) + 8
    if need > h:
        warn(f'box overflow {title!r}: need {need} have {h}')
    return box(x, y, w, h, c, lines, fill=fill, dash=dash)


# ------------------------------------------------------------------ templates
def t_flow(steps, details=None, banner=None, top=14, box_h=86, dbottom=None):
    g = []
    n = len(steps)
    gap = 30 if n <= 5 else 22
    w = (820 - gap * (n - 1)) / n
    bottom = dbottom or (520 if not banner else 412)
    for i, st in enumerate(steps):
        title, sub, c = st
        x = 10 + i * (w + gap)
        g.append(boxw(x, top, w, box_h, c, title, sub))
        if i:
            g.append(arrow(round(x - gap, 1), top + box_h / 2, round(x, 1), top + box_h / 2, c))
        if details and details[i]:
            cy = top + box_h + 24
            g.append(line(round(x + w / 2, 1), top + box_h, round(x + w / 2, 1), cy, c, dash=True, sw=1.2))
            g.append(rect(round(x, 1), cy, round(w, 1), bottom - cy, c, fill='#ffffff'))
            yy = cy + 12
            for s in details[i]:
                o, yy = item(x + 10, yy, s, w - 18, 'ts' if w < 150 else 'tr')
                g.append(o)
                yy += 7
            if yy > bottom + 2:
                warn(f'flow detail overflow step {title!r} {yy}>{bottom}')
    if banner:
        g.append(t_banner(*banner))
    return svg(''.join(g))


def t_banner(title, text, c='purple', y=430, h=96, x=10, w=820):
    g = [rect(x, y, w, h, c), rect(x, y, 6, h, c, rx=2, fill=col(c))]
    g.append(T(x + 22, y + 26, title, 'th', 's', c))
    p, yb = para(x + 22, y + 36, text, w - 40, 't')
    g.append(p)
    if yb > y + h:
        warn(f'banner overflow {title}')
    return ''.join(g)


def t_compare(panels, banner=None, top=10, head_h=56, cls='tr'):
    g = []
    n = len(panels)
    gap = 18
    w = (820 - gap * (n - 1)) / n
    bottom = 520 if not banner else 412
    for i, p in enumerate(panels):
        x = round(10 + i * (w + gap), 1)
        c = p.get('c', 'gray')
        g.append(rect(x, top, round(w, 1), bottom - top, c, fill='#ffffff'))
        g.append(rect(x, top, round(w, 1), head_h, c))
        hl = [(l, 'th', c) for l in wrap(p['t'], w - 16, 'th')]
        if p.get('s'):
            hl += [(l, 'ts', None) for l in wrap(p['s'], w - 16, 'ts')]
        g.append(text_block(x, top, w, head_h, hl))
        yy = top + head_h + 16
        for it in p.get('items', []):
            if isinstance(it, tuple) and it[0] == 'code':
                lines = it[1]
                hgt = len(lines) * 16 + 14
                g.append(rect(x + 12, yy, round(w - 24, 1), hgt, 'gray', rx=4))
                for j, l in enumerate(lines):
                    lc = None
                    if isinstance(l, tuple):
                        l, lc = l
                    if tw(l, 'tmx') > w - 40:
                        warn(f'code too wide: {l!r}')
                    g.append(T(x + 22, yy + 19 + j * 16, l, 'tmx', 's', lc))
                yy += hgt + 10
            elif isinstance(it, tuple) and it[0] == 'h':
                g.append(T(x + 14, yy + 11, it[1], 'th', 's', c))
                yy += 20
            else:
                o, yy = item(x + 14, yy, it, w - 28, cls)
                g.append(o)
                yy += 8
        if p.get('foot'):
            lbl, txt = p['foot']
            g.append(line(x + 12, bottom - 52, round(x + w - 12, 1), bottom - 52, c, sw=1, op=0.4))
            g.append(T(x + 14, bottom - 34, lbl, 'th', 's', c))
            pp, yb = para(x + 14, bottom - 28, txt, w - 28, 'ts', 'ink')
            g.append(pp)
            if yy > bottom - 56:
                warn(f'compare overflow into foot {p["t"]} {yy}')
        elif yy > bottom + 2:
            warn(f'compare overflow {p["t"]} {yy}>{bottom}')
    if banner:
        g.append(t_banner(*banner))
    return svg(''.join(g))


def t_cards(cards, cols=3, banner=None, top=10, bottom=None, cls='tr'):
    g = []
    n = len(cards)
    rows = math.ceil(n / cols)
    gap = 16
    bottom = bottom or (520 if not banner else 414)
    w = (820 - gap * (cols - 1)) / cols
    h = (bottom - top - gap * (rows - 1)) / rows
    for k, cd in enumerate(cards):
        badge, title, body, c = cd
        r, cc = divmod(k, cols)
        x = round(10 + cc * (w + gap), 1)
        y = round(top + r * (h + gap), 1)
        g.append(rect(x, y, round(w, 1), round(h, 1), c, fill='#ffffff'))
        g.append(rect(x, y, 6, round(h, 1), c, rx=2, fill=col(c)))
        yy = y + 12
        if badge:
            sv, bw = chip(x + 18, yy, badge, c)
            g.append(sv)
            yy += 30
        p, yy = para(x + 18, yy, title, w - 32, 'tb')
        g.append(p)
        yy += 4
        bodies = body if isinstance(body, list) else [body]
        for b in bodies:
            o, yy = (item(x + 18, yy, b, w - 32, cls) if b[:1] in MARKC or b[:1] == '$' else para(x + 18, yy, b, w - 32, cls))
            g.append(o)
            yy += 5
        if yy > y + h + 2:
            warn(f'card overflow {title!r} {yy:.0f}>{y + h:.0f}')
    if banner:
        g.append(t_banner(*banner))
    return svg(''.join(g))


def t_matrix(colheads, rows, first_w=190, top=10, head_h=50, banner=None, cls='tr', marks=False, row_h=None):
    g = []
    n = len(colheads)
    gap = 6
    w = (820 - first_w - gap * n) / n
    bottom = 520 if not banner else 412
    g.append(rect(10, top, first_w, head_h, 'gray', fill='#ffffff'))
    for i, (t, c) in enumerate(colheads):
        x = round(10 + first_w + gap + i * (w + gap), 1)
        g.append(boxw(x, top, round(w, 1), head_h, c, t, tcls='th', tcol=c))
    # compute row heights
    heights = []
    for rh, cells in rows:
        mx = 0
        for cell in cells:
            mx = max(mx, len(wrap(cell, w - 20, cls)) * LH[cls])
        rt, rs = (rh if isinstance(rh, tuple) else (rh, None))
        hh = len(wrap(rt, first_w - 28, 'tb')) * LH['tb'] + (len(wrap(rs, first_w - 28, 'ts')) * LH['ts'] if rs else 0)
        heights.append(max(mx, hh) + 22)
    avail = bottom - top - head_h - gap * len(rows)
    if row_h:
        heights = [row_h] * len(rows)
    elif sum(heights) < avail:
        extra = (avail - sum(heights)) / len(rows)
        heights = [h + extra for h in heights]
    else:
        warn(f'matrix too tall {sum(heights)}>{avail}')
    y = top + head_h + gap
    for (rh, cells), h in zip(rows, heights):
        rt, rs = (rh if isinstance(rh, tuple) else (rh, None))
        g.append(rect(10, round(y, 1), first_w, round(h, 1), 'gray'))
        lines = [(l, 'tb', None) for l in wrap(rt, first_w - 28, 'tb')]
        if rs:
            lines += [(l, 'ts', None) for l in wrap(rs, first_w - 28, 'ts')]
        g.append(text_block(10, y, first_w, h, lines, align='s', pad=14))
        for i, cell in enumerate(cells):
            x = round(10 + first_w + gap + i * (w + gap), 1)
            c = colheads[i][1]
            fill = '#ffffff'
            ccol = None
            if cell[:1] == '✓':
                fill = C['green'][1]
            elif cell[:1] == '✗':
                fill = C['red'][1]
            elif cell[:1] == '⚠':
                fill = C['amber'][1]
            g.append(rect(x, round(y, 1), round(w, 1), round(h, 1), 'gray', fill=fill, sw=1))
            ls = wrap(cell, w - 20, cls)
            g.append(text_block(x, y, w, h, [(l, cls, ccol) for l in ls], align='s', pad=10))
        y += h + gap
    if banner:
        g.append(t_banner(*banner))
    return svg(''.join(g))


def t_anti(items):
    g = []
    cols = [(10, 40, '#', 'gray'), (56, 270, '✗  ANTI-PATTERN', 'red'), (332, 236, 'PRODUCTION IMPACT', 'gray'), (574, 256, '✓  FIX', 'green')]
    for x, w, t, c in cols:
        g.append(rect(x, 10, w, 32, c))
        g.append(T(x + w / 2, 31, t, 'th', 'm', c))
    for i, (a, imp, fix) in enumerate(items):
        y = 50 + i * 95
        h = 88
        g.append(rect(10, y, 40, h, 'gray', fill='#ffffff'))
        g.append(T(30, y + h / 2 + 6, f'{i + 1}', 'tbig', 'm', 'red'))
        for (x, w, _, c), txt, cls, fill in ((cols[1], a, 'tb', C['red'][1]), (cols[2], imp, 'tr', '#ffffff'), (cols[3], fix, 'tr', C['green'][1])):
            g.append(rect(x, y, w, h, c, fill=fill, sw=1.2))
            ls = wrap(txt, w - 24, cls)
            if len(ls) * LH[cls] > h - 10:
                warn(f'anti overflow {txt[:30]!r}')
            g.append(text_block(x, y, w, h, [(l, cls, None) for l in ls], align='s', pad=12))
    return svg(''.join(g))


STAGES = ['Decide', 'Data', 'Tokens', 'Arch', 'Infra', 'Train', 'Synth', 'Post', 'Eval', 'Infer', 'SLM', 'Shrink', 'Compare', 'Case']
STC = {'Decide': 'amber', 'Data': 'blue', 'Tokens': 'blue', 'Arch': 'teal', 'Infra': 'teal', 'Train': 'teal', 'Synth': 'purple', 'Post': 'purple', 'Eval': 'purple', 'Infer': 'green', 'SLM': 'green', 'Shrink': 'green', 'Compare': 'green', 'Case': 'amber'}


def t_overview(hl, question, topics, cols=3, compact=False):
    g = []
    g.append(T(10, 20, 'WHERE THIS MODULE SITS IN PHASE 13', 'th', 's', 'gray'))
    n = len(STAGES)
    gap = 6
    w = (820 - gap * (n - 1)) / n
    for i, s in enumerate(STAGES):
        x = round(10 + i * (w + gap), 1)
        on = s in hl or hl == 'all'
        c = STC[s]
        if on:
            g.append(rect(x, 30, round(w, 1), 30, c, rx=4, fill=col(c)))
            g.append(T(x + w / 2, 49, s, 'tmx', 'm', '#ffffff'))
        else:
            g.append(rect(x, 30, round(w, 1), 30, 'gray', rx=4, fill='#ffffff', op=0.8))
            g.append(T(x + w / 2, 49, s, 'tmx', 'm', '#94a3b8'))
    g.append(rect(10, 74, 820, 58, 'amber'))
    g.append(rect(10, 74, 6, 58, 'amber', rx=2, fill=col('amber')))
    g.append(T(28, 96, 'KEY QUESTION', 'th', 's', 'amber'))
    p, yb = para(28, 103, question, 790, 't')
    g.append(p)
    if yb > 132:
        warn('overview question too long')
    g.append(T(10, 158, 'TOPIC ROADMAP', 'th', 's', 'gray'))
    if compact:
        topics = [(None, f'{n}  {t}', d, c) for n, t, d, c in topics]
    inner = t_cards(topics, cols=cols, top=168, bottom=528)
    g.append(inner[inner.index('>') + 1:-6])
    return svg(''.join(g))


def t_code(lines, annos, fname='prompt.txt', code_w=500):
    g = []
    lh = 18
    g.append(rect(10, 10, code_w, 520, 'gray', fill='#ffffff'))
    g.append(rect(10, 10, code_w, 30, 'gray', rx=6))
    g.append(T(24, 30, fname, 'tmx', 's', 'gray'))
    y0 = 62
    for i, l in enumerate(lines):
        c = None
        if isinstance(l, tuple):
            l, c = l
        g.append(T(30, y0 + i * lh, str(i + 1), 'tmx', 'e', '#94a3b8'))
        if tw(l, 'tm') > code_w - 60:
            warn(f'code line too wide: {l!r}')
        g.append(T(44, y0 + i * lh, l, 'tm', 's', c))
    if y0 + len(lines) * lh > 528:
        warn('code too long')
    ax = code_w + 30
    aw = 830 - ax
    placed = []
    for (l1, l2, title, text, c) in annos:
        ys, ye = y0 + (l1 - 1) * lh - 13, y0 + (l2 - 1) * lh + 5
        ls = wrap(text, aw - 24, 'ts')
        h = 26 + len(ls) * LH['ts'] + 8
        placed.append([(ys + ye) / 2 - h / 2, h, ys, ye, title, ls, c])
    y = 10
    for p in placed:
        p[0] = max(p[0], y)
        y = p[0] + p[1] + 10
    if y - 10 > 530:
        over = y - 10 - 530
        for p in reversed(placed):
            p[0] -= over
    for top, h, ys, ye, title, ls, c in placed:
        bx = code_w + 16
        g.append(f'<path d="M{bx - 6},{ys} h6 v{ye - ys} h-6" fill="none" stroke="{col(c)}" stroke-width="1.6"/>')
        g.append(f'<rect x="{code_w + 12}" y="{ys}" width="0" height="0"/>')
        g.append(line(bx, round((ys + ye) / 2, 1), ax, round(top + h / 2, 1), c, sw=1.2))
        g.append(rect(ax, round(top, 1), aw, round(h, 1), c))
        g.append(T(ax + 12, top + 19, title, 'th', 's', c))
        for j, l in enumerate(ls):
            g.append(T(ax + 12, top + 38 + j * LH['ts'], l, 'ts'))
    return svg(''.join(g))


def bars(x0, y0, label_w, bar_w, items, maxv, bar_h=26, gap=12, vcls='tmx'):
    """items: (label, value, color, valtext[, note]). returns svg, end_y"""
    g = []
    y = y0
    for it in items:
        label, v, c, vt = it[:4]
        note = it[4] if len(it) > 4 else None
        g.append(T(x0 + label_w - 10, y + bar_h / 2 + 4.5, label, 'tr', 'e'))
        bw = max(2, v / maxv * bar_w)
        g.append(rect(x0 + label_w, y, round(bw, 1), bar_h, c, rx=2, fill=col(c)))
        g.append(T(x0 + label_w + bw + 8, y + bar_h / 2 + 4, vt, vcls, 's', c))
        if note:
            g.append(T(x0 + label_w - 10, y + bar_h + 10, note, 'ts', 'e'))
            y += 10
        y += bar_h + gap
    return ''.join(g), y


def linechart(x0, y0, w, h, xlabels, series, ymin=0, ymax=1, ylabel='', xlabel='', yticks=None, bands=(), legend=True):
    g = []
    n = len(xlabels)
    X = lambda i: x0 + i * (w / (n - 1))
    Y = lambda v: y0 + h - (v - ymin) / (ymax - ymin) * h
    for (a, b, t, c) in bands:
        g.append(rect(round(X(a), 1), y0, round(X(b) - X(a), 1), h, c, rx=0, sw=0, op=0.9))
        g.append(T((X(a) + X(b)) / 2, y0 + 14, t, 'tmx', 'm', c))
    g.append(line(x0, y0 + h, x0 + w, y0 + h, 'gray', sw=1.2))
    g.append(line(x0, y0, x0, y0 + h, 'gray', sw=1.2))
    for i, l in enumerate(xlabels):
        g.append(T(X(i), y0 + h + 16, l, 'tmx', 'm', 'gray'))
    for v in (yticks or []):
        g.append(line(x0 - 4, round(Y(v), 1), x0, round(Y(v), 1), 'gray', sw=1))
        g.append(T(x0 - 8, Y(v) + 3.5, str(v), 'tmx', 'e', 'gray'))
    if ylabel:
        g.append(T(x0, y0 - 10, ylabel, 'tmx', 's', 'gray'))
    if xlabel:
        g.append(T(x0 + w, y0 + h + 32, xlabel, 'tmx', 'e', 'gray'))
    lx = x0 + w - 10
    for k, (name, vals, c, dash) in enumerate(series):
        pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, v in enumerate(vals) if v is not None)
        d = ' stroke-dasharray="6 4"' if dash else ''
        g.append(f'<polyline points="{pts}" fill="none" stroke="{col(c)}" stroke-width="2.4"{d}/>')
        for i, v in enumerate(vals):
            if v is not None:
                g.append(circ(round(X(i), 1), round(Y(v), 1), 3.5, c, fill=col(c)))
        if legend:
            ly = y0 + 4 + k * 18
            g.append(line(lx - 150, ly, lx - 130, ly, c, sw=2.4, dash=dash))
            g.append(T(lx - 124, ly + 4, name, 'ts', 's', c))
    return ''.join(g)

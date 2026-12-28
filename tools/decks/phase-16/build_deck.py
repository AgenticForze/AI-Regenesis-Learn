import html, math

C = {
    'blue': ('#2563eb', '#eaf1fe'),
    'teal': ('#0d9488', '#e3f5f2'),
    'amber': ('#d97706', '#fdf2e1'),
    'purple': ('#7c3aed', '#f1eafe'),
    'gray': ('#64748b', '#f1f4f8'),
    'red': ('#dc2626', '#fdecec'),
    'green': ('#059669', '#e5f6ef'),
    'ink': ('#0f172a', '#ffffff'),
}
LH = {'tb': 17, 't': 16, 'ts': 14.5, 'tm': 15, 'tmx': 13.5, 'th': 14, 'tbig': 20}


def e(s):
    return html.escape(s, quote=False)


def col(c):
    if c is None:
        return None
    return C[c][0] if c in C else c


def rect(x, y, w, h, c='gray', rx=6, dash=False, fill=None, sw=1.6, op=None):
    s, f = C[c]
    f = fill or f
    d = ' stroke-dasharray="5 4"' if dash else ''
    o = f' opacity="{op}"' if op else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"{d}{o}/>'


def T(x, y, s, cls='t', a='start', c=None, extra=''):
    anchor = {'s': 'start', 'm': 'middle', 'e': 'end'}.get(a, a)
    st = f' style="fill:{col(c)}"' if c else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}"{st}{extra}>{e(s)}</text>'


def norm_lines(lines):
    out = []
    for i, l in enumerate(lines):
        if isinstance(l, str):
            l = (l, 'tb' if i == 0 else 'ts', None)
        elif len(l) == 2:
            l = (l[0], l[1], None)
        out.append(l)
    return out


def text_block(x, y, w, h, lines, align='m', pad=12):
    out = []
    nl = norm_lines(lines)
    total = sum(LH[l[1]] for l in nl)
    cy = y + h / 2 - total / 2
    for s, cls, c in nl:
        lh = LH[cls]
        base = cy + lh * 0.74
        tx = x + w / 2 if align == 'm' else x + pad
        out.append(T(tx, base, s, cls, 'middle' if align == 'm' else 'start', c))
        cy += lh
    return ''.join(out)


def box(x, y, w, h, c, lines, fill=None, dash=False, rx=6, align='m', pad=12, sw=1.6, op=None):
    return rect(x, y, w, h, c, rx, dash, fill, sw, op) + text_block(x, y, w, h, lines, align, pad)


def arrow(x1, y1, x2, y2, c='gray', dash=False, sw=1.8, both=False):
    d = ' stroke-dasharray="5 4"' if dash else ''
    ms = f' marker-start="url(#as-{c})"' if both else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col(c)}" stroke-width="{sw}"{d} marker-end="url(#ah-{c})"{ms}/>'


def line(x1, y1, x2, y2, c='gray', dash=False, sw=1.5, op=None):
    d = ' stroke-dasharray="5 4"' if dash else ''
    o = f' opacity="{op}"' if op else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col(c)}" stroke-width="{sw}"{d}{o}/>'


def poly(pts, c='gray', dash=False, sw=1.8, head=True):
    d = ' stroke-dasharray="5 4"' if dash else ''
    p = ' '.join(f'{x},{y}' for x, y in pts)
    m = f' marker-end="url(#ah-{c})"' if head else ''
    return f'<polyline points="{p}" fill="none" stroke="{col(c)}" stroke-width="{sw}"{d}{m}/>'


def pathA(d, c='gray', dash=False, sw=1.8):
    ds = ' stroke-dasharray="5 4"' if dash else ''
    return f'<path d="{d}" fill="none" stroke="{col(c)}" stroke-width="{sw}"{ds} marker-end="url(#ah-{c})"/>'


def lab(x, y, s, c='gray', cls='tmx'):
    cw = 6.0 if cls == 'tmx' else 5.9
    w = len(s) * cw + 10
    return (f'<rect x="{x - w / 2:.1f}" y="{y - 9}" width="{w:.1f}" height="17" rx="3" fill="#ffffff" stroke="none"/>'
            + T(x, y + 3.5, s, cls, 'm', c))


def chip(x, y, s, c, cls='tmx', h=20):
    w = len(s) * 6.1 + 14
    svg = rect(x, y, w, h, c, rx=10) + T(x + w / 2, y + h / 2 + 3.6, s, cls, 'm', c)
    return svg, w


def chips(x, y, items, c, maxw, gap=8, rowh=26):
    out = []
    cx, cy = x, y
    for s in items:
        w = len(s) * 6.1 + 14
        if cx + w > x + maxw:
            cx = x
            cy += rowh
        sv, w = chip(cx, cy, s, c)
        out.append(sv)
        cx += w + gap
    return ''.join(out)


def cyl(x, y, w, h, c, lines, ry=10):
    s, f = C[c]
    rx = w / 2
    body = (f'<path d="M{x},{y + ry} a{rx},{ry} 0 0 0 {w},0 v{h - 2 * ry} a{rx},{ry} 0 0 1 {-w},0 z" '
            f'fill="{f}" stroke="{s}" stroke-width="1.6"/>'
            f'<ellipse cx="{x + rx}" cy="{y + ry}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{s}" stroke-width="1.6"/>')
    return body + text_block(x, y + 2 * ry, w, h - 2 * ry, lines)


def diamond(cx, cy, w, h, c, lines):
    s, f = C[c]
    p = f'{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}'
    return f'<polygon points="{p}" fill="{f}" stroke="{s}" stroke-width="1.6"/>' + text_block(cx - w / 2, cy - h / 2, w, h, lines)


def circ(cx, cy, r, c, fill=None, sw=1.6, dash=False, op=None):
    s, f = C[c]
    d = ' stroke-dasharray="5 4"' if dash else ''
    o = f' opacity="{op}"' if op else ''
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill or f}" stroke="{s}" stroke-width="{sw}"{d}{o}/>'


def star(cx, cy, r, c='amber'):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{col(c)}" stroke="#fff" stroke-width="1"/>'


def shorten(x1, y1, x2, y2, r1, r2):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    return x1 + ux * r1, y1 + uy * r1, x2 - ux * r2, y2 - uy * r2


def svg(inner, vb='0 0 840 540'):
    return f'<svg class="dg" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg" role="img">{inner}</svg>'


# ------------------------------------------------------------------ slides
S = []

# ---------- 1 title
def s1():
    g = []
    g.append(box(20, 40, 130, 64, 'gray', ['Documents', 'PDF · wiki · DB']))
    g.append(box(195, 40, 150, 64, 'blue', ['Chunk + Embed', 'write path']))
    g.append(cyl(395, 26, 160, 96, 'gray', ['Vector DB', ('vectors + metadata', 'ts')]))
    g.append(box(610, 32, 210, 80, 'purple', ['Eval + Guardrails', 'faithfulness · ACLs · safety']))
    g.append(box(20, 240, 130, 64, 'teal', ['User question', 'query path']))
    g.append(box(195, 240, 150, 64, 'teal', ['Retrieve top-k', 'hybrid + rerank']))
    g.append(box(395, 240, 160, 64, 'amber', ['LLM', 'generate with context']))
    g.append(box(610, 240, 210, 64, 'amber', ['Grounded answer', 'with citations']))
    g.append(arrow(150, 72, 195, 72, 'blue'))
    g.append(arrow(345, 72, 395, 72, 'blue'))
    g.append(arrow(150, 272, 195, 272, 'teal'))
    g.append(arrow(270, 240, 430, 124, 'teal'))
    g.append(lab(318, 176, 'search', 'teal'))
    g.append(arrow(505, 124, 480, 240, 'teal'))
    g.append(lab(520, 182, 'top-k chunks', 'teal'))
    g.append(arrow(345, 272, 395, 272, 'teal'))
    g.append(arrow(555, 272, 610, 272, 'amber'))
    g.append(arrow(715, 112, 715, 240, 'purple', dash=True))
    g.append(lab(715, 176, 'checks', 'purple'))
    # legend
    items = [('blue', 'Ingestion / write path'), ('teal', 'Retrieval / query path'), ('amber', 'LLM / generation'),
             ('purple', 'Eval / guardrails / metadata'), ('gray', 'Raw data / storage')]
    x = 20
    for c, s in items:
        g.append(rect(x, 352, 14, 14, c, rx=3))
        g.append(T(x + 20, 363, s, 'ts'))
        x += 20 + len(s) * 5.9 + 26
    return svg(''.join(g), '0 0 840 380')


# ---------- 2 problem
def s2():
    g = []
    g.append(rect(10, 10, 400, 520, 'gray', fill='#ffffff'))
    g.append(rect(10, 10, 400, 38, 'gray', rx=6))
    g.append(T(210, 34, 'STANDALONE LLM', 'th', 'm', 'gray'))
    g.append(box(40, 68, 340, 46, 'gray', [('“What is our 2026 refund window?”', 't')], fill='#fff'))
    g.append(arrow(210, 114, 210, 148, 'amber'))
    g.append(box(110, 148, 200, 84, 'amber', ['LLM', 'frozen weights', ('knowledge cutoff: 2024', 'tm')]))
    g.append(arrow(210, 232, 210, 266, 'red'))
    g.append(box(40, 266, 340, 62, 'red', [('“Refunds within 90 days.”', 't'), ('✗ fluent, confident — and wrong', 'ts', 'red')]))
    g.append(T(210, 368, 'Ask again next year → the same stale guess', 'ts', 'm'))
    for i, s in enumerate(['Training cutoff — misses new facts', 'No access to your private data', 'Hallucinates to fill the gaps']):
        y = 404 + i * 42
        g.append(rect(40, y, 340, 34, 'red', fill='#fff'))
        g.append(rect(40, y, 6, 34, 'red', rx=2, fill=C['red'][0]))
        g.append(T(58, y + 22, f'0{i + 1}', 'tm', 's', 'red'))
        g.append(T(86, y + 22, s, 't'))

    g.append(rect(430, 10, 400, 520, 'teal', fill='#ffffff'))
    g.append(rect(430, 10, 400, 38, 'teal', rx=6))
    g.append(T(630, 34, 'RAG-GROUNDED LLM', 'th', 'm', 'teal'))
    g.append(box(460, 68, 340, 46, 'gray', [('“What is our 2026 refund window?”', 't')], fill='#fff'))
    g.append(arrow(560, 114, 560, 148, 'teal'))
    g.append(box(470, 148, 180, 58, 'teal', ['Retriever', 'search private index']))
    g.append(cyl(686, 138, 124, 78, 'gray', ['Private docs', ('policy.pdf', 'tmx')]))
    g.append(arrow(686, 177, 650, 177, 'gray'))
    g.append(arrow(560, 206, 560, 236, 'teal'))
    g.append(box(470, 236, 330, 64, 'amber', ['LLM + retrieved context', 'prompt = question + top-k chunks']))
    g.append(arrow(635, 300, 635, 330, 'green'))
    g.append(box(460, 330, 340, 62, 'green', [('“Refunds within 30 days.”', 't'), ('✓ cites policy.pdf · §4, p.4', 'ts', 'green')]))
    for i, s in enumerate(['Fresh — re-index, no retraining', 'Private — your data, your ACLs', 'Verifiable — every claim cited']):
        y = 404 + i * 42
        g.append(rect(460, y, 340, 34, 'green', fill='#fff'))
        g.append(rect(460, y, 6, 34, 'green', rx=2, fill=C['green'][0]))
        g.append(T(478, y + 22, '✓', 'tm', 's', 'green'))
        g.append(T(500, y + 22, s, 't'))
    return svg(''.join(g))


# ---------- 3 big picture
def s3():
    g = []
    g.append(rect(15, 8, 230, 522, 'blue', dash=True, fill='#fbfdff'))
    g.append(rect(595, 8, 230, 522, 'teal', dash=True, fill='#fbfefd'))
    g.append(T(130, 30, 'WRITE PATH · INDEXING', 'th', 'm', 'blue'))
    g.append(T(130, 46, 'offline · batch / on change', 'ts', 'm'))
    g.append(T(710, 30, 'QUERY PATH · INFERENCE', 'th', 'm', 'teal'))
    g.append(T(710, 46, 'online · per request', 'ts', 'm'))
    L = [('gray', ['Sources', 'PDF · HTML · tickets · DB']), ('blue', ['Parse & Clean', 'OCR, strip boilerplate']),
         ('blue', ['Chunk', 'split into ~512-token pieces']), ('blue', ['Embed', 'chunk → vector[1024]'])]
    for i, (c, ls) in enumerate(L):
        y = 64 + i * 90
        g.append(box(30, y, 200, 56, c, ls))
        if i:
            g.append(arrow(130, y - 34, 130, y, 'blue'))
    g.append(box(30, 440, 200, 56, 'gray', ['Schedule / CDC trigger', 'keeps the index fresh'], dash=True, fill='#fff'))
    g.append(arrow(130, 440, 130, 390, 'gray', dash=True))
    g.append(cyl(330, 190, 180, 150, 'gray', ['Vector DB', ('vectors + text + metadata', 'ts'), ('HNSW index', 'tmx')]))
    g.append(arrow(230, 366, 330, 315, 'blue'))
    g.append(lab(268, 360, 'upsert', 'blue'))
    R = [('teal', ['User Query', '“How do refunds work?”']), ('teal', ['Embed Query', 'same model as write path']),
         ('teal', ['Top-k Chunks', 'k = 5 most similar']), ('amber', ['Prompt Assembly', 'system + context + question']),
         ('amber', ['LLM → Answer', 'grounded, with citations'])]
    for i, (c, ls) in enumerate(R):
        y = 64 + i * 90
        g.append(box(610, y, 200, 56, c, ls))
    g.append(arrow(710, 120, 710, 154, 'teal'))
    g.append(arrow(710, 300, 710, 334, 'amber'))
    g.append(arrow(710, 390, 710, 424, 'amber'))
    g.append(arrow(610, 182, 512, 232, 'teal'))
    g.append(lab(548, 194, 'query vector', 'teal'))
    g.append(arrow(512, 300, 610, 268, 'teal'))
    g.append(lab(555, 296, 'top-k', 'teal'))
    g.append(box(330, 390, 180, 84, 'purple', ['Shared contract', 'same embedding model', 'on both paths'], dash=True, fill='#fff'))
    return svg(''.join(g))


# ---------- 4 chunking
def s4():
    g = []
    g.append('<path d="M20,20 h75 l25,25 v110 h-100 z" fill="#fff" stroke="#64748b" stroke-width="1.6"/>'
             '<path d="M95,20 v25 h25" fill="none" stroke="#64748b" stroke-width="1.6"/>')
    for i in range(7):
        g.append(line(32, 62 + i * 12, 108 - (i % 3) * 10, 62 + i * 12, 'gray', sw=1.2, op=0.6))
    g.append(T(70, 172, 'contract.pdf', 'tmx', 'm'))
    g.append(arrow(120, 85, 156, 85, 'blue'))
    g.append(box(156, 55, 130, 60, 'blue', ['Parser', 'layout · OCR · tables']))
    g.append(arrow(286, 85, 318, 85, 'blue'))
    g.append(rect(318, 32, 508, 104, 'gray', fill='#fff'))
    g.append(T(332, 52, 'EXTRACTED TEXT', 'th', 's', 'gray'))
    g.append(T(332, 80, '§4 Refunds. Customers may request a refund within 30 days.', 'tm'))
    g.append(T(332, 102, 'Refunds go to the original payment method. Fees are final.', 'tm'))
    g.append(T(332, 124, 'S1 · S2 · S3 · S4 = sentences (shown as blocks below)', 'ts'))
    segs = [(200, 260, 'S1'), (260, 510, 'S2'), (510, 738, 'S3'), (738, 820, 'S4')]

    def strip(y):
        o = []
        for a, b, s in segs:
            o.append(rect(a, y, b - a, 24, 'gray', rx=0, sw=1.2))
            o.append(T((a + b) / 2, y + 16, s, 'tmx', 'm', 'gray'))
        return ''.join(o)

    rows = [
        (190, 'FIXED-SIZE', 'every N tokens', 'size=256', ),
        (300, 'RECURSIVE', 'structure-aware', 'sep: ¶ \\n . ␠'),
        (410, 'OVERLAP', 'sliding window', 'overlap=15%'),
    ]
    for y0, name, sub, mono in rows:
        g.append(T(20, y0 + 30, name, 'th', 's', 'blue'))
        g.append(T(20, y0 + 47, sub, 'ts'))
        g.append(T(20, y0 + 64, mono, 'tmx', 's', 'gray'))
        g.append(strip(y0 + 50))
    # fixed
    y0 = 190
    for i, (a, b) in enumerate([(200, 407), (407, 613), (613, 820)]):
        g.append(box(a + 2, y0 + 12, b - a - 4, 26, 'blue', [(f'chunk {i + 1}', 'tmx', 'blue')], rx=4))
    for x in (407, 613):
        g.append(line(x, y0 + 8, x, y0 + 80, 'red', dash=True, sw=2))
    g.append(T(200, y0 + 96, '✗ cuts S2 and S3 mid-sentence → “…within 30” | “days.” loses meaning', 'ts', 's', 'red'))
    # recursive
    y0 = 300
    g.append(box(202, y0 + 12, 306, 26, 'blue', [('chunk 1 = S1 + S2', 'tmx', 'blue')], rx=4))
    g.append(box(512, y0 + 12, 306, 26, 'blue', [('chunk 2 = S3 + S4', 'tmx', 'blue')], rx=4))
    g.append(T(200, y0 + 96, '✓ splits on paragraph → line → sentence, then packs up to the size limit', 'ts', 's', 'green'))
    # overlap
    y0 = 410
    g.append(rect(470, y0 + 50, 90, 24, 'blue', rx=0, fill='#bfd5fb', sw=1.2, op=0.85))
    g.append(box(202, y0 + 4, 356, 20, 'blue', [('chunk 1', 'tmx', 'blue')], rx=4))
    g.append(box(472, y0 + 27, 346, 20, 'blue', [('chunk 2', 'tmx', 'blue')], rx=4))
    g.append(T(200, y0 + 96, '✓ the shared band appears in both chunks, so boundary sentences stay whole', 'ts', 's', 'green'))
    return svg(''.join(g))


# ---------- 5 embeddings
def s5():
    g = []
    g.append(rect(30, 10, 560, 510, 'gray', fill='#fff'))
    O = (60, 480)
    g.append(arrow(60, 480, 575, 480, 'gray'))
    g.append(arrow(60, 480, 60, 25, 'gray'))
    g.append(T(570, 500, 'dimension 1', 'tmx', 'e'))
    g.append(T(46, 30, 'dim 2', 'tmx', 'e', extra=' transform="rotate(-90 46 30)"'))
    # clusters
    g.append(f'<ellipse cx="330" cy="170" rx="140" ry="78" fill="{C["teal"][1]}" stroke="{C["teal"][0]}" stroke-dasharray="5 4" stroke-width="1.4"/>')
    g.append(T(330, 85, 'REFUNDS', 'th', 'm', 'teal'))
    g.append(f'<ellipse cx="145" cy="128" rx="72" ry="44" fill="{C["gray"][1]}" stroke="{C["gray"][0]}" stroke-dasharray="5 4" stroke-width="1.4"/>')
    g.append(T(145, 76, 'ACCOUNT', 'th', 'm', 'gray'))
    g.append(f'<ellipse cx="465" cy="395" rx="100" ry="46" fill="{C["blue"][1]}" stroke="{C["blue"][0]}" stroke-dasharray="5 4" stroke-width="1.4"/>')
    g.append(T(465, 340, 'SHIPPING', 'th', 'm', 'blue'))
    pts = [((300, 160), 'refund policy', 'teal'), ((350, 118), 'money-back guarantee', 'teal'),
           ((236, 232), 'return an item', 'teal'), ((110, 110), 'reset password', 'gray'),
           ((130, 146), '2FA login', 'gray'), ((420, 412), 'track my order', 'blue'), ((440, 375), 'delivery time', 'blue')]
    # vectors
    g.append(line(60, 480, 300, 160, 'teal', dash=True, sw=1.3))
    g.append(line(60, 480, 110, 110, 'gray', dash=True, sw=1.3))
    g.append(line(60, 480, 340, 192, 'amber', sw=2))

    def ang(p):
        return math.atan2(-(p[1] - 480), p[0] - 60)

    def arc(a1, a2, r, c, label, lr):
        x1, y1 = 60 + r * math.cos(a1), 480 - r * math.sin(a1)
        x2, y2 = 60 + r * math.cos(a2), 480 - r * math.sin(a2)
        am = (a1 + a2) / 2
        lx, ly = 60 + lr * math.cos(am), 480 - lr * math.sin(am)
        return (f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 0 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{col(c)}" stroke-width="1.6"/>'
                + lab(lx, ly, label, c))
    g.append(arc(ang((340, 192)), ang((110, 110)), 95, 'gray', 'θ large', 128))
    g.append(arc(ang((340, 192)), ang((300, 160)), 210, 'teal', 'θ small', 245).split('<rect')[0])
    g.append(lab(262, 336, 'θ small', 'teal'))
    for (x, y), s, c in pts:
        g.append(circ(x, y, 5, c, fill=col(c)))
        left = s == 'return an item'
        g.append(T(x - 10 if left else x + 10, y + 4, s, 'ts', 'e' if left else 's', '#0f172a'))
    g.append(star(340, 192, 11))
    g.append(T(354, 206, 'q: “get my money back?”', 'tmx', 's', 'amber'))
    # panel
    g.append(box(605, 10, 225, 118, 'blue', ['Embedding model', ('“refund policy” →', 'tm'), ('[0.12, -0.48, 0.31, …]', 'tm'), ('1,024 dims, drawn here in 2-D', 'ts')]))
    g.append(box(605, 142, 225, 100, 'teal', ['Cosine similarity', ('cos θ = A·B / (‖A‖‖B‖)', 'tm'), ('1 = same direction · 0 = unrelated', 'ts')]))
    g.append(rect(605, 256, 225, 150, 'amber'))
    g.append(T(618, 278, 'Query vs. corpus', 'tb'))
    g.append(T(618, 297, 'q = “get my money back?”', 'tmx', 's', 'amber'))
    for i, (s, v, c) in enumerate([('refund policy', '0.93', 'teal'), ('money-back guarant.', '0.91', 'teal'), ('track my order', '0.34', 'blue'), ('reset password', '0.18', 'gray')]):
        y = 322 + i * 20
        g.append(T(618, y, s, 'tmx'))
        g.append(T(816, y, v, 'tmx', 'e', c))
    g.append(T(618, 400, 'scores from the full 1,024-d space', 'ts'))
    g.append(box(605, 420, 225, 100, 'gray', ['Meaning ≈ direction', 'no shared words needed:', ('“money back” ≈ “refund”', 'tm')], fill='#fff'))
    return svg(''.join(g))


# ---------- 6 HNSW
def s6():
    g = []
    bands = [(20, 130, 'LAYER 2 · few nodes, long hops'), (175, 140, 'LAYER 1 · more nodes'), (340, 180, 'LAYER 0 · every vector, short links')]
    for y, h, s in bands:
        g.append(rect(20, y, 600, h, 'gray', dash=True, fill='#fbfcfe'))
        g.append(T(34, y + 20, s, 'th', 's', 'gray'))
    L2 = [(110, 95), (330, 95), (540, 105)]
    L1 = [(90, 250), (190, 290), (330, 245), (430, 275), (520, 232), (590, 285)]
    L0 = [(60, 400), (110, 460), (160, 395), (200, 495), (250, 430), (300, 485), (335, 405), (385, 455), (430, 400),
          (470, 490), (510, 420), (555, 470), (595, 400), (130, 505), (595, 505)]

    def edges(nodes, k):
        es = set()
        for i, a in enumerate(nodes):
            ds = sorted(range(len(nodes)), key=lambda j: math.dist(a, nodes[j]))[1:k + 1]
            for j in ds:
                es.add(tuple(sorted((i, j))))
        return es
    for a, b in [(0, 1), (1, 2)]:
        g.append(line(*L2[a], *L2[b], 'gray', sw=1.2, op=0.7))
    for a, b in edges(L1, 2):
        g.append(line(*L1[a], *L1[b], 'gray', sw=1.2, op=0.7))
    for a, b in edges(L0, 3):
        g.append(line(*L0[a], *L0[b], 'gray', sw=1.1, op=0.55))
    for n in L2 + L1 + L0:
        g.append(circ(n[0], n[1], 7, 'gray', fill='#fff'))
    # path
    def hop(p, q, dash=False):
        x1, y1, x2, y2 = shorten(*p, *q, 9, 10)
        return arrow(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), 'teal', dash=dash, sw=2.6)
    D0 = (430, 400)
    T0 = (385, 455)
    g.append(hop(L2[0], L2[1]))
    g.append(hop(L2[1], L1[2], dash=True))
    g.append(hop(L1[2], L1[3]))
    g.append(hop(L1[3], D0, dash=True))
    g.append(hop(D0, T0))
    g.append(circ(*L2[0], 8, 'teal', fill=C['teal'][0]))
    g.append(T(110, 76, 'entry point', 'ts', 'm', 'teal'))
    g.append(T(220, 86, 'hop', 'tmx', 'm', 'teal'))
    g.append(T(342, 167, 'descend ↓', 'tmx', 's', 'teal'))
    g.append(T(442, 334, 'descend ↓', 'tmx', 's', 'teal'))
    g.append(circ(*T0, 11, 'amber', fill='none', sw=2.4))
    g.append(circ(*T0, 7, 'teal', fill=C['teal'][0]))
    g.append(star(352, 500, 9))
    g.append(T(340, 505, 'q', 'tm', 'e', 'amber'))
    g.append(T(402, 450, 'nearest neighbour ✓', 'tmx', 's', 'teal'))
    g.append(box(650, 20, 180, 150, 'gray', ['BRUTE FORCE', 'compare q with all N', ('10M × 1,024 dims', 'tm'), ('≈ 10B multiply-adds', 'tm'), ('O(N) per query', 'tm', 'red')]))
    g.append(box(650, 190, 180, 150, 'teal', ['HNSW (ANN)', 'greedy hops, top → bottom', ('≈ O(log N) visits', 'tm'), 'milliseconds per query', ('recall ≈ 0.95–0.99', 'tm', 'teal')]))
    g.append(box(650, 360, 180, 160, 'purple', ['Tuning knobs', ('M = links per node', 'tm'), ('ef_search = beam', 'tm'), ('↑ef → ↑recall, ↑latency', 'tmx'), 'build once, query fast']))
    return svg(''.join(g))


# ---------- 7 BM25 vs dense
def s7():
    g = []
    X1, X2, W = 200, 520, 310
    g.append(box(X1, 10, W, 40, 'teal', [('LEXICAL · BM25', 'th', 'teal')], fill='#fff'))
    g.append(box(X2, 10, W, 40, 'teal', [('SEMANTIC · DENSE', 'th', 'teal')]))
    # mechanism row
    g.append(box(10, 60, 180, 140, 'gray', [('HOW IT', 'th'), ('MATCHES', 'th')], fill='#fff'))
    g.append(rect(X1, 60, W, 140, 'gray', fill='#fff'))
    g.append(T(X1 + 14, 82, 'Inverted index', 'tb'))
    for i, s in enumerate(['e-4012  → d88, d412', 'pump    → d3, d88, d97 …', 'refund  → d12, d55']):
        g.append(T(X1 + 14, 106 + i * 20, s, 'tm'))
    g.append(T(X1 + 14, 188, 'score ∝ term rarity (IDF) × term frequency', 'ts'))
    g.append(rect(X2, 60, W, 140, 'gray', fill='#fff'))
    g.append(T(X2 + 14, 82, 'Embedding similarity', 'tb'))
    for i, s in enumerate(['q → [0.21, -0.70, …]', 'd → [0.19, -0.66, …]', 'cos(q, d) = 0.94']):
        g.append(T(X2 + 14, 106 + i * 20, s, 'tm'))
    g.append(T(X2 + 14, 188, 'matches meaning, not spelling', 'ts'))
    rows = [
        (210, 'Q1', '“E-4012 fault', 'on X200 pump”', ('#1  X200 Service Manual · E-4012', '✓ exact token match', 'green'),
         ('#1  General pump maintenance tips', '✗ code blurred into the ‘pump’ concept', 'red')),
        (340, 'Q2', '“laptop dead after', 'coffee spill”', ('#1  Coffee machine warranty', '✗ matched the word ‘coffee’', 'red'),
         ('#1  Liquid damage repair guide', '✓ spill ≈ liquid damage', 'green')),
    ]
    for y, q, l1, l2, a, b in rows:
        g.append(box(10, y, 180, 120, 'teal', [q, (l1, 'tm'), (l2, 'tm')], fill='#fff'))
        for X, (r, v, c) in ((X1, a), (X2, b)):
            g.append(rect(X, y, W, 120, c))
            g.append(T(X + 14, y + 30, 'top result', 'ts'))
            g.append(T(X + 14, y + 56, r, 'tm'))
            g.append(T(X + 14, y + 90, v, 'tb', 's', c))
    g.append(box(10, 470, 180, 60, 'gray', [('WINS AT', 'th')], fill='#fff'))
    g.append(rect(X1, 470, W, 60, 'gray', fill='#fff'))
    g.append(chips(X1 + 12, 477, ['SKUs', 'acronyms', 'error codes', 'names'], 'teal', W - 20))
    g.append(rect(X2, 470, W, 60, 'gray', fill='#fff'))
    g.append(chips(X2 + 12, 477, ['paraphrase', 'intent', 'synonyms', 'multilingual'], 'teal', W - 20))
    return svg(''.join(g))


# ---------- 8 RRF
def s8():
    g = []
    g.append(box(10, 85, 110, 56, 'teal', ['Query', ('“X200 E-4012”', 'tmx')]))
    g.append(arrow(120, 105, 170, 60, 'teal'))
    g.append(arrow(120, 121, 170, 162, 'teal'))
    g.append(box(170, 30, 140, 52, 'teal', ['BM25', 'lexical'], fill='#fff'))
    g.append(box(170, 140, 140, 52, 'teal', ['Dense', 'semantic']))
    g.append(arrow(310, 56, 340, 56, 'teal'))
    g.append(arrow(310, 166, 340, 166, 'teal'))
    for y, t, l1, l2 in ((16, 'BM25 ranks', 'r0 D   r1 A', 'r2 E   r3 B'), (126, 'Dense ranks', 'r0 A   r1 B', 'r2 C   r3 D')):
        g.append(rect(340, y, 150, 80, 'gray', fill='#fff'))
        g.append(T(354, y + 22, t, 'ts'))
        g.append(T(354, y + 46, l1, 'tm'))
        g.append(T(354, y + 66, l2, 'tm'))
    g.append(arrow(490, 60, 530, 96, 'teal'))
    g.append(arrow(490, 162, 530, 130, 'teal'))
    g.append(box(530, 76, 150, 72, 'teal', ['RRF fuse', ('Σ 1/(k + r + 1)', 'tm'), ('k = 60', 'tm')]))
    g.append(arrow(680, 112, 710, 112, 'teal'))
    g.append(box(710, 76, 120, 72, 'green', ['Fused list', ('A · D · B', 'tm'), ('C · E', 'tm')]))
    # table
    cols = [(20, 70, 'Doc'), (90, 100, 'BM25 r'), (190, 140, '1/(60+r+1)'), (330, 100, 'Dense r'), (430, 140, '1/(60+r+1)'), (570, 130, 'RRF score'), (700, 130, 'Final')]
    top = 222
    g.append(rect(20, top, 810, 42, 'gray', rx=4))
    for x, w, s in cols:
        g.append(T(x + w / 2, top + 26, s, 'th', 'm', 'ink'))
    data = [('A', '1', '0.01613', '0', '0.01639', '0.03252', '#1'),
            ('D', '0', '0.01639', '3', '0.01563', '0.03202', '#2'),
            ('B', '3', '0.01563', '1', '0.01613', '0.03175', '#3'),
            ('C', '—', '0', '2', '0.01587', '0.01587', '#4 (tie)'),
            ('E', '2', '0.01587', '—', '0', '0.01587', '#4 (tie)')]
    for i, row in enumerate(data):
        y = top + 42 + i * 42
        fill = C['green'][1] if i == 0 else '#ffffff'
        g.append(f'<rect x="20" y="{y}" width="810" height="42" fill="{fill}" stroke="#cbd5e1" stroke-width="1"/>')
        for (x, w, _), v in zip(cols, row):
            cls = 'tb' if _ in ('Doc', 'Final') else 'tm'
            c = 'teal' if _ == 'RRF score' else None
            g.append(T(x + w / 2, y + 26, v, cls, 'm', c))
    for x, w, _ in cols[1:]:
        g.append(line(x, top, x, top + 42 * 6, '#cbd5e1', sw=1))
    g.append(T(20, 508, 'r = 0-based rank in each list · absent from a list → contributes 0 · k = 60 stops one list’s #1 from dominating', 'ts'))
    g.append(T(20, 527, 'Equivalent to the classic 1/(k + rank) with 1-based ranks.', 'ts'))
    return svg(''.join(g))


# ---------- 9 two-stage
def s9():
    g = []

    def trap(y, h, tw, bw, c, lines, fill=None):
        cx = 230
        s, f = C[c]
        p = f'{cx - tw / 2},{y} {cx + tw / 2},{y} {cx + bw / 2},{y + h} {cx - bw / 2},{y + h}'
        return f'<polygon points="{p}" fill="{fill or f}" stroke="{s}" stroke-width="1.6"/>' + text_block(cx - bw / 2, y, bw, h, lines)
    g.append(trap(20, 80, 420, 360, 'gray', ['Corpus', ('10,000,000 chunks', 'tm')]))
    g.append(trap(112, 88, 350, 290, 'teal', ['Stage 1 · Bi-encoder ANN', ('→ Top-50 · ~20 ms', 'tm'), ('high recall', 'ts')]))
    g.append(trap(212, 88, 280, 220, 'teal', ['Stage 2 · Cross-encoder', ('bge-reranker → Top-5', 'tm'), ('~150 ms · high precision', 'ts')], fill='#c7ebe5'))
    g.append(trap(312, 80, 210, 170, 'amber', ['LLM context', ('5 chunks · ~2.5k tokens', 'ts')]))
    g.append(T(230, 428, 'Recall first, precision second', 'tb', 'm'))
    g.append(T(230, 450, 'cheap model over millions → expensive model over dozens', 'ts', 'm'))
    g.append(chips(70, 476, ['10M', '→ 50', '→ 5'], 'gray', 360))
    # bi encoder
    g.append(rect(470, 15, 360, 238, 'gray', fill='#fff'))
    g.append(T(484, 38, 'BI-ENCODER · Stage 1', 'th', 's', 'teal'))
    for y, a, c in ((58, 'query', 'teal'), (148, 'doc', 'gray')):
        g.append(box(488, y, 82, 34, c, [(a, 't')]))
        g.append(arrow(570, y + 17, 592, y + 17, 'teal'))
        g.append(box(592, y, 82, 34, 'teal', [('encoder', 't')], fill='#fff'))
        g.append(arrow(674, y + 17, 694, y + 17, 'teal'))
        g.append(box(694, y, 58, 34, 'gray', [('vec ' + a[0], 'tmx')], fill='#fff'))
    g.append(arrow(752, 75, 778, 103, 'teal'))
    g.append(arrow(752, 165, 778, 137, 'teal'))
    g.append(box(766, 103, 58, 34, 'teal', [('cos', 'tm')]))
    g.append(T(484, 212, '✓ doc vectors precomputed offline', 'ts', 's', 'green'))
    g.append(T(484, 232, '✓ one ANN lookup per query → fast', 'ts', 's', 'green'))
    # cross
    g.append(rect(470, 268, 360, 256, 'gray', fill='#fff'))
    g.append(T(484, 291, 'CROSS-ENCODER · Stage 2', 'th', 's', 'teal'))
    g.append(box(490, 306, 320, 36, 'gray', [('[CLS] query [SEP] doc [SEP]', 'tm')]))
    g.append(arrow(650, 342, 650, 364, 'teal'))
    g.append(box(540, 364, 220, 48, 'teal', ['Transformer', 'full attention across both']))
    g.append(arrow(650, 412, 650, 432, 'teal'))
    g.append(box(595, 432, 110, 32, 'green', [('score 0.93', 'tm')]))
    g.append(T(484, 488, '✓ sees word-level interactions → precise', 'ts', 's', 'green'))
    g.append(T(484, 508, '✗ runs once per (query, doc) pair → slow', 'ts', 's', 'red'))
    return svg(''.join(g))


# ---------- 10 advanced chunking
def s10():
    g = []
    cols = [(10, 'PARENT–CHILD', 'small-to-big'), (290, 'HIERARCHICAL', 'section-aware'), (570, 'SEMANTIC', 'meaning-aware')]
    for x, t, s in cols:
        g.append(rect(x, 10, 260, 520, 'blue', fill='#fff'))
        g.append(T(x + 130, 34, t, 'th', 'm', 'blue'))
        g.append(T(x + 130, 51, s, 'ts', 'm'))
    # col1
    g.append(rect(30, 66, 220, 210, 'blue', dash=True))
    g.append(T(42, 86, 'parent · ~2,000 tokens', 'tmx', 's', 'blue'))
    for i in range(4):
        y = 98 + i * 42
        hl = i == 2
        g.append(box(45, y, 190, 34, 'teal' if hl else 'blue', [(f'child {i + 1} · 200 tok' + ('  ← match' if hl else ''), 'tmx', 'teal' if hl else None)], fill=None if hl else '#fff'))
    g.append(box(30, 296, 220, 54, 'teal', ['① search the children', 'small, precise vectors']))
    g.append(arrow(140, 350, 140, 372, 'amber'))
    g.append(box(30, 372, 220, 54, 'amber', ['② return the parent', 'LLM gets full context']))
    # col2
    g.append(box(370, 68, 100, 32, 'gray', [('Contract', 'tb')]))
    g.append(box(300, 132, 100, 32, 'gray', [('§1 Scope', 't')], fill='#fff'))
    g.append(box(440, 132, 100, 32, 'gray', [('§2 Payment', 't')], fill='#fff'))
    g.append(box(398, 196, 72, 32, 'blue', [('§2.1', 'tm')]))
    g.append(box(478, 196, 68, 32, 'gray', [('§2.2', 'tm')], fill='#fff'))
    g.append(line(420, 100, 350, 132, 'gray'))
    g.append(line(420, 100, 490, 132, 'gray'))
    g.append(line(490, 164, 434, 196, 'gray'))
    g.append(line(490, 164, 512, 196, 'gray'))
    g.append(arrow(434, 228, 434, 256, 'blue'))
    g.append(box(300, 256, 240, 94, 'blue', ['Chunk = text + breadcrumb', ('Contract › §2 Payment', 'tmx', 'blue'), ('› §2.1 Late fees', 'tmx', 'blue'), ('“Late payments accrue 1.5%…”', 'tmx')]))
    g.append(box(300, 372, 240, 54, 'teal', ['Retrieve at any level', 'leaf → section → whole doc']))
    # col3 chart
    vals = [0.82, 0.78, 0.31, 0.85, 0.80, 0.76, 0.28, 0.83]
    ax0, ay0 = 595, 230
    g.append(line(ax0, 80, ax0, ay0, 'gray', sw=1.2))
    g.append(line(ax0, ay0, 820, ay0, 'gray', sw=1.2))
    g.append(T(ax0, 72, 'sim(sentence i, i+1)', 'tmx', 's', 'gray'))
    thr = ay0 - 0.5 * 130
    g.append(line(ax0, thr, 820, thr, 'purple', dash=True, sw=1.4))
    g.append(T(ax0 + 4, thr + 14, 'threshold', 'tmx', 's', 'purple'))
    xs = [610 + i * 28 for i in range(8)]
    ys = [ay0 - v * 130 for v in vals]
    g.append(f'<polyline points="{" ".join(f"{x},{y:.1f}" for x, y in zip(xs, ys))}" fill="none" stroke="{C["blue"][0]}" stroke-width="2"/>')
    for i, (x, y) in enumerate(zip(xs, ys)):
        dip = vals[i] < 0.5
        g.append(circ(x, round(y, 1), 4.5, 'red' if dip else 'blue', fill=col('red' if dip else 'blue')))
        if dip:
            g.append(line(x, 90, x, ay0, 'red', dash=True, sw=1.4))
    g.append(T(xs[2] + 4, 98, 'split', 'tmx', 's', 'red'))
    g.append(T(xs[6] + 4, 98, 'split', 'tmx', 's', 'red'))
    # chunk bars
    bars = [(595, xs[2] - 3, 'A'), (xs[2] + 3, xs[6] - 3, 'B'), (xs[6] + 3, 820, 'C')]
    for a, b, s in bars:
        g.append(box(a, 248, b - a, 26, 'blue', [(s, 'tmx', 'blue')], rx=4))
    g.append(T(700, 298, 'split where the topic actually shifts', 'ts', 'm'))
    g.append(box(580, 372, 240, 54, 'blue', ['Embed every sentence', 'cut where similarity drops']))
    # best for
    bf = [(10, 'manuals, policies, long FAQs', 'trade-off: two-level ID mapping'),
          (290, 'contracts, specs, legal docs', 'trade-off: needs clean headings'),
          (570, 'transcripts, blogs, prose', 'trade-off: embed cost at ingest')]
    for x, a, b in bf:
        g.append(line(x + 16, 446, x + 244, 446, 'blue', sw=1, op=0.4))
        g.append(T(x + 20, 470, 'BEST FOR', 'th', 's', 'blue'))
        g.append(T(x + 20, 490, a, 'ts', 's', '#0f172a'))
        g.append(T(x + 20, 514, b, 'ts'))
    return svg(''.join(g))


# ---------- 11 query transformation
def s11():
    g = []
    g.append(box(10, 218, 150, 84, 'teal', ['User query', ('“and for EU?”', 'tm'), 'follow-up in a chat']))
    lanes = [
        ('① QUERY REWRITING', 'make it standalone using chat history', ['in : and for EU?', 'out: Why did EU churn spike in Q3 2026?']),
        ('② MULTI-QUERY EXPANSION', 'N paraphrases → search each → fuse (RRF)', ['• Q3 2026 EU churn drivers', '• why did EU customers cancel Jul–Sep?', '• EU retention drop reasons, Q3']),
        ('③ HyDE', 'embed a hypothetical answer, not the question', ['draft: “EU churn rose 4% in Q3 after the', '        price change and new consent flow…”', '→ embed the draft (answer-shaped vector)']),
        ('④ STEP-BACK PROMPTING', 'also ask the broader principle question', ['abstract: What generally drives SaaS churn?', '→ retrieve principles + specifics together']),
    ]
    for i, (t, s, ex) in enumerate(lanes):
        y = 12 + i * 130
        g.append(rect(200, y, 410, 118, 'amber', fill='#fff'))
        g.append(rect(200, y, 6, 118, 'amber', rx=2, fill=C['amber'][0]))
        g.append(T(218, y + 24, t, 'th', 's', 'amber'))
        g.append(T(218, y + 42, s, 'ts'))
        for j, l in enumerate(ex):
            g.append(T(218, y + 66 + j * 18, l, 'tmx'))
        g.append(arrow(160, 260, 200, y + 59, 'amber'))
        g.append(arrow(610, y + 59, 650, 260, 'teal'))
    g.append(box(650, 218, 180, 84, 'teal', ['Retriever', 'run every query variant', 'fuse + de-duplicate']))
    g.append(arrow(740, 302, 740, 340, 'teal'))
    g.append(box(650, 340, 180, 56, 'teal', ['Rerank', '→ LLM context']))
    g.append(box(650, 40, 180, 120, 'gray', ['Cost note', 'each transform = +1 LLM call', ('≈ +200–600 ms', 'tm'), 'run in parallel, cache'], dash=True, fill='#fff'))
    return svg(''.join(g))


# ---------- 12 metadata / contextual
def s12():
    g = []
    g.append(T(10, 22, 'A · METADATA PRE-FILTERING', 'th', 's', 'purple'))
    g.append(rect(10, 36, 230, 160, 'gray', fill='#fff'))
    g.append(T(24, 56, 'query + user claims', 'ts'))
    g.append(T(24, 78, '“NDA termination terms”', 'tm', 's', 'teal'))
    for i, s in enumerate(['filter = {', '  tenant_id: "acme",', '  dept: "legal",', '  date ≥ 2025-01-01', '}']):
        g.append(T(24, 102 + i * 18, s, 'tm', 's', 'purple'))
    g.append(arrow(240, 116, 268, 116, 'purple'))
    g.append(box(268, 76, 110, 80, 'purple', ['Metadata', 'filter', ('(before ANN)', 'tmx')]))
    g.append(arrow(378, 116, 404, 116, 'purple'))
    g.append(rect(404, 36, 212, 160, 'gray', fill='#fff'))
    sel = {(6, 1), (7, 1), (8, 1), (6, 2), (7, 2), (8, 2), (6, 3), (7, 3), (2, 4), (7, 4), (8, 4), (3, 0)}
    for i in range(10):
        for j in range(6):
            x, y = 420 + i * 20, 54 + j * 22
            if (i, j) in sel:
                g.append(circ(x, y, 5.5, 'teal', fill=C['teal'][0]))
            else:
                g.append(circ(x, y, 5, 'gray', fill='#cbd5e1', sw=0.8, op=0.7))
    g.append(T(510, 188, '12 of 60 vectors eligible', 'tmx', 'm', 'teal'))
    g.append(arrow(616, 116, 640, 116, 'teal'))
    g.append(box(640, 50, 190, 132, 'teal', ['ANN search', 'over the eligible subset', ('✓ no cross-tenant leaks', 'ts', 'green'), ('✓ fewer candidates', 'ts', 'green'), ('✓ fresher by date', 'ts', 'green')]))
    g.append(line(10, 222, 830, 222, 'gray', dash=True, sw=1.2))
    g.append(T(10, 250, 'B · CONTEXTUAL RETRIEVAL (chunk enrichment)', 'th', 's', 'blue'))
    g.append(box(10, 266, 240, 112, 'gray', [('RAW CHUNK', 'th', 'gray'), ('“Revenue grew 3% over', 'tm'), ('the previous quarter.”', 'tm'), ('✗ which company? which quarter?', 'ts', 'red')]))
    g.append(box(10, 398, 240, 64, 'gray', ['Whole document', ('ACME Corp 10-Q, Q2 2025', 'tmx')], fill='#fff'))
    g.append(arrow(250, 322, 290, 356, 'gray'))
    g.append(arrow(250, 430, 290, 400, 'gray'))
    g.append(box(290, 330, 150, 96, 'amber', ['LLM', 'writes a 1–2 sentence', 'context per chunk']))
    g.append(arrow(440, 378, 468, 378, 'amber'))
    g.append(rect(468, 280, 202, 196, 'blue'))
    g.append(T(482, 302, 'EMBED THIS', 'th', 's', 'blue'))
    for i, s in enumerate(['[ctx] From ACME Corp’s', 'Q2 2025 10-Q, Revenue', 'section.']):
        g.append(T(482, 328 + i * 17, s, 'tmx', 's', 'purple'))
    for i, s in enumerate(['[chunk] Revenue grew 3%', 'over the previous quarter.']):
        g.append(T(482, 394 + i * 17, s, 'tmx'))
    g.append(T(482, 456, 'context + chunk → one vector', 'ts'))
    g.append(arrow(670, 378, 700, 378, 'blue'))
    g.append(cyl(700, 322, 130, 110, 'gray', ['Vector +', ('BM25 index', 'tb')]))
    g.append(T(765, 466, 'now matches', 'ts', 'm'))
    g.append(T(765, 484, '“ACME Q2 revenue”', 'tmx', 'm', 'teal'))
    return svg(''.join(g))


# ---------- 13 CRAG
def s13():
    g = []
    g.append(box(10, 230, 100, 56, 'teal', ['Query']))
    g.append(arrow(110, 258, 135, 258, 'teal'))
    g.append(box(135, 230, 110, 56, 'teal', ['Retrieve', 'top-k']))
    g.append(arrow(245, 258, 270, 258, 'teal'))
    g.append(box(270, 215, 140, 86, 'purple', ['Retrieval', ('Evaluator', 'tb'), 'scores each chunk']))
    g.append(arrow(410, 258, 440, 258, 'purple'))
    g.append(diamond(500, 258, 120, 100, 'purple', [('Confidence?', 'tb')]))
    g.append(poly([(500, 208), (500, 85), (580, 85)], 'green'))
    g.append(arrow(560, 258, 580, 258, 'amber'))
    g.append(poly([(500, 308), (500, 430), (580, 430)], 'red'))
    g.append(T(510, 150, 'high', 'tmx', 's', 'green'))
    g.append(T(510, 375, 'low', 'tmx', 's', 'red'))
    g.append(box(580, 40, 140, 90, 'green', [('✓ CORRECT', 'tb', 'green'), 'refine knowledge:', ('split → filter', 'tmx'), ('→ recompose', 'tmx')]))
    g.append(box(580, 213, 140, 90, 'amber', [('~ AMBIGUOUS', 'tb', 'amber'), 'refine internal docs', '+ web search']))
    g.append(box(580, 385, 140, 90, 'red', [('✗ INCORRECT', 'tb', 'red'), 'discard chunks', 'rewrite → web search']))
    g.append(poly([(720, 85), (787, 85), (787, 213)], 'green'))
    g.append(arrow(720, 258, 745, 258, 'amber'))
    g.append(poly([(720, 430), (787, 430), (787, 303)], 'red'))
    g.append(box(745, 213, 85, 90, 'amber', ['LLM', 'generate']))
    g.append(rect(10, 340, 420, 180, 'gray', fill='#fff'))
    g.append(T(26, 364, 'HOW THE GRADER DECIDES', 'th', 's', 'purple'))
    for i, s in enumerate(['a small model scores every (query, chunk)', 'any chunk  > upper → CORRECT',
                           'all chunks < lower → INCORRECT', 'otherwise           → AMBIGUOUS',
                           'web results get refined the same way']):
        g.append(T(26, 392 + i * 25, s, 'tm' if '→' in s else 'ts'))
    return svg(''.join(g))


# ---------- 14 Self-RAG
def s14():
    g = []
    g.append(box(10, 40, 150, 60, 'gray', ['Input x', '+ output so far']))
    g.append(arrow(160, 70, 190, 70, 'purple'))
    g.append(box(190, 35, 150, 70, 'purple', [('[Retrieve]', 'tm', 'purple'), 'need evidence?']))
    g.append(arrow(340, 70, 380, 70, 'teal'))
    g.append(T(360, 60, 'yes', 'tmx', 'm', 'teal'))
    g.append(box(380, 40, 130, 60, 'teal', ['Retrieve', ('d1 · d2 · d3', 'tm')]))
    rows = [('d1 → segment 1', ['IsRel ✓', 'IsSup: full', 'IsUse: 5'], 'green'),
            ('d2 → segment 2', ['IsRel ✓', 'IsSup: partial', 'IsUse: 3'], 'gray'),
            ('d3 → segment 3', ['IsRel ✗', 'pruned'], 'red')]
    for i, (s, cs, c) in enumerate(rows):
        y = 10 + i * 64
        g.append(rect(540, y, 290, 56, c, fill='#fff'))
        g.append(T(552, y + 20, s, 'tm'))
        g.append(chips(552, y + 28, cs, 'purple', 270))
        g.append(arrow(510, 70, 540, y + 28, 'teal'))
    g.append(arrow(685, 194, 685, 225, 'purple'))
    g.append(box(560, 225, 250, 56, 'purple', ['Critique & select', 'rank by token scores → keep d1']))
    g.append(arrow(685, 281, 685, 310, 'amber'))
    g.append(box(560, 310, 250, 56, 'amber', ['Emit segment + citation', ('“…within 30 days [d1]”', 'tmx')]))
    g.append(poly([(685, 366), (685, 395), (85, 395), (85, 100)], 'gray', dash=True))
    g.append(lab(380, 395, '↺ next segment', 'gray'))
    g.append(arrow(265, 105, 265, 210, 'amber'))
    g.append(T(275, 162, 'no', 'tmx', 's', 'amber'))
    g.append(box(190, 210, 150, 56, 'amber', ['Generate', 'without retrieval']))
    g.append(poly([(340, 238), (450, 238), (450, 325), (560, 325)], 'amber'))
    cards = [('[Retrieve]', 'Should I fetch evidence now?', 'yes · no · continue'),
             ('[IsRel]', 'Is passage d relevant to x?', 'relevant · irrelevant'),
             ('[IsSup]', 'Is my output backed by d?', 'full · partial · none'),
             ('[IsUse]', 'Is the response useful?', '1 · 2 · 3 · 4 · 5')]
    for i, (t, q, v) in enumerate(cards):
        x = 10 + i * 207
        g.append(box(x, 420, 199, 108, 'purple', [(t, 'tbig', 'purple'), (q, 'ts'), (v, 'tmx')], fill='#fff'))
    return svg(''.join(g))


# ---------- 15 GraphRAG
def s15():
    g = []
    g.append(rect(10, 10, 290, 520, 'gray', fill='#fff'))
    g.append(T(24, 34, 'FLAT VECTOR TOP-k', 'th', 's', 'red'))
    g.append(box(20, 46, 270, 58, 'teal', [('“Which suppliers are impacted', 'tmx'), ('by delays at Port X?”', 'tmx')]))
    cards = [('“Port X: strike enters day 4”', 'sim 0.89 · retrieved ✓', 'green', None),
             ('“MV Aurora calls at Port X”', 'sim 0.48 · below cut-off', 'gray', 0.55),
             ('“Nordtek ships via MV Aurora”', 'sim 0.21 · never says Port X', 'gray', 0.55)]
    for i, (a, b, c, op) in enumerate(cards):
        y = 122 + i * 70 + (14 if i else 0)
        g.append(rect(20, y, 270, 56, c, fill='#fff', op=op))
        g.append(T(34, y + 23, a, 'tmx'))
        g.append(T(34, y + 43, b, 'ts', 's', c))
    g.append(line(20, 191, 290, 191, 'red', dash=True, sw=1.4))
    g.append(lab(155, 191, 'top-k cut-off', 'red'))
    g.append(box(20, 362, 270, 76, 'red', ['LLM answer', ('“Port X is delayed by a strike.”', 'tmx'), ('✗ names zero suppliers', 'ts', 'red')]))
    g.append(box(20, 452, 270, 66, 'gray', ['Why it fails', 'the facts sit in 3 separate chunks;', 'no single chunk answers it'], dash=True, fill='#fff'))
    # graph
    g.append(T(330, 34, 'KNOWLEDGE GRAPH TRAVERSAL', 'th', 's', 'teal'))
    g.append(T(400, 62, 'SUPPLIERS', 'th', 'm', 'gray'))
    g.append(T(580, 62, 'VESSELS', 'th', 'm', 'gray'))
    N = {'nord': (400, 125, ['Nordtek'], 'green'), 'kes': (400, 275, ['Kessler', 'Parts'], 'green'),
         'volta': (400, 420, ['Volta', 'Inc.'], 'gray'),
         'aur': (580, 165, ['MV', 'Aurora'], 'teal'), 'bal': (580, 310, ['MV', 'Baltic'], 'teal'),
         'ced': (580, 420, ['MV', 'Cedar'], 'gray'),
         'px': (750, 235, ['Port X'], 'amber'), 'strike': (750, 90, ['Strike'], 'red'), 'py': (750, 420, ['Port Y'], 'gray')}
    E = [('nord', 'aur', 'SHIPS_VIA', True), ('kes', 'bal', 'SHIPS_VIA', True), ('volta', 'ced', 'SHIPS_VIA', False),
         ('aur', 'px', 'CALLS_AT', True), ('bal', 'px', 'CALLS_AT', True), ('ced', 'py', 'CALLS_AT', False),
         ('px', 'strike', 'HAS_EVENT', True)]
    R = 36
    for a, b, l, hot in E:
        x1, y1 = N[a][:2]
        x2, y2 = N[b][:2]
        sx, sy, ex, ey = shorten(x1, y1, x2, y2, R, R + 2)
        c = 'teal' if hot else 'gray'
        g.append(arrow(round(sx, 1), round(sy, 1), round(ex, 1), round(ey, 1), c, dash=not hot, sw=2.4 if hot else 1.4))
    for a, b, l, hot in E:
        x1, y1 = N[a][:2]
        x2, y2 = N[b][:2]
        g.append(lab((x1 + x2) / 2, (y1 + y2) / 2, l, 'teal' if hot else 'gray'))
    for k, (x, y, ls, c) in N.items():
        g.append(circ(x, y, R, c, sw=2))
        g.append(text_block(x - R, y - R, 2 * R, 2 * R, [(s, 'tb') for s in ls]))
    g.append(box(330, 470, 500, 58, 'teal', [('Answer: Nordtek, Kessler Parts ✓', 'tb', 'green'), ('Port X ←CALLS_AT← vessel ←SHIPS_VIA← supplier  (2 hops)', 'tmx')]))
    return svg(''.join(g))


# ---------- 16 agentic
def s16():
    g = []
    g.append(box(10, 8, 820, 48, 'gray', [('“Compare Q3 revenue of our top-3 EU customers and summarise their open support tickets.”', 'tm')], fill='#fff'))
    g.append(arrow(420, 56, 420, 150, 'gray'))
    g.append(circ(420, 285, 135, 'amber', fill='#fffaf2', dash=True))
    g.append(box(365, 172, 110, 40, 'amber', [('Thought', 'tb')]))
    g.append(box(470, 330, 110, 40, 'amber', [('Action', 'tb')]))
    g.append(box(260, 330, 130, 40, 'amber', [('Observation', 'tb')]))
    g.append(pathA('M475,196 Q560,225 538,328', 'amber', sw=2))
    g.append(pathA('M470,358 Q430,398 392,358', 'amber', sw=2))
    g.append(pathA('M300,330 Q285,230 363,196', 'amber', sw=2))
    g.append(T(420, 268, 'Orchestrator', 'tbig', 'm'))
    g.append(T(420, 288, 'LLM agent · ReAct loop', 'ts', 'm'))
    g.append(box(20, 100, 210, 100, 'gray', ['SQL Warehouse', ('① SELECT top-3 EU', 'tmx'), ('customers BY Q3 revenue', 'tmx')]))
    g.append(box(610, 100, 220, 100, 'teal', ['Vector Search', ('③ search ticket KB for', 'tmx'), ('known issues & fixes', 'tmx')]))
    g.append(box(20, 400, 210, 100, 'teal', ['Graph DB', ('② customer → account', 'tmx'), ('manager, contracts', 'tmx')]))
    g.append(box(610, 400, 220, 100, 'gray', ['Support API', ('④ GET /tickets?status=open', 'tmx'), ('&customer=…', 'tmx')]))
    g.append(arrow(325, 190, 232, 160, 'amber', dash=True, both=True))
    g.append(arrow(515, 190, 608, 160, 'amber', dash=True, both=True))
    g.append(arrow(325, 381, 232, 440, 'amber', dash=True, both=True))
    g.append(arrow(515, 381, 608, 440, 'amber', dash=True, both=True))
    g.append(arrow(420, 420, 420, 458, 'green'))
    g.append(T(432, 444, 'stop when done', 'ts', 's'))
    g.append(box(280, 458, 280, 70, 'green', ['Final answer', 'table + summary, cites every tool']))
    return svg(''.join(g))


# ---------- 17 triad
def s17():
    g = []
    g.append(line(380, 96, 170, 420, 'purple', sw=3))
    g.append(line(460, 96, 670, 420, 'purple', sw=3))
    g.append(line(230, 448, 610, 448, 'purple', sw=3))
    g.append(box(345, 40, 150, 56, 'teal', [('QUERY', 'th', 'teal'), 'the user’s question']))
    g.append(box(70, 420, 160, 56, 'gray', [('CONTEXT', 'th', 'gray'), 'retrieved chunks']))
    g.append(box(610, 420, 160, 56, 'amber', [('ANSWER', 'th', 'amber'), 'the LLM’s response']))
    g.append(box(20, 205, 220, 100, 'purple', [('① CONTEXT RELEVANCE', 'tb', 'purple'), 'Is the retrieved context', 'on-topic for the query?', ('judges retrieval', 'tmx')], fill='#fff'))
    g.append(box(600, 205, 230, 100, 'purple', [('② ANSWER RELEVANCE', 'tb', 'purple'), 'Does the answer address', 'the actual question?', ('judges the response', 'tmx')], fill='#fff'))
    g.append(box(255, 468, 330, 64, 'purple', [('③ GROUNDEDNESS (FAITHFULNESS)', 'tb', 'purple'), 'Is every claim supported by the context?'], fill='#fff'))
    g.append(T(420, 236, 'DIAGNOSE', 'th', 'm', 'purple'))
    for i, s in enumerate(['① low → fix retrieval / chunking', '③ low → fix prompt / model', '② low → fix intent / rewriting']):
        g.append(T(420, 262 + i * 22, s, 'tmx', 'm'))
    g.append(T(420, 352, 'reference-free:', 'ts', 'm'))
    g.append(T(420, 368, 'scored by an LLM-as-judge', 'ts', 'm'))
    return svg(''.join(g))


# ---------- 18 eval matrix
def s18():
    g = []
    mets = [('Context Recall', 'retrieval', 'teal', 'context_recall', 'ContextualRecall'),
            ('Context Precision', 'retrieval', 'teal', 'context_precision', 'ContextualPrecision'),
            ('Faithfulness', 'generation', 'amber', 'faithfulness', 'Faithfulness'),
            ('Answer Relevancy', 'generation', 'amber', 'answer_relevancy', 'AnswerRelevancy')]
    g.append(rect(10, 10, 240, 90, 'gray', fill='#fff'))
    g.append(T(24, 36, 'FAILURE MODE ↓', 'th', 's', 'ink'))
    g.append(T(24, 58, 'METRIC →', 'th', 's', 'ink'))
    g.append(T(24, 80, 'ragas · deepeval names', 'ts'))
    for i, (n, st, c, r, d) in enumerate(mets):
        x = 260 + i * 142
        g.append(box(x, 10, 136, 90, c, [(n, 'tb'), (st, 'ts', c), (r, 'tmx'), (d, 'tmx')], fill='#fff'))
    rows = [('Retrieval miss', 'needed fact not in top-k', 'teal', ['●', '', '◐', '']),
            ('Right doc ranked low', 'relevant chunk at #9, not #1', 'teal', ['', '●', '', '']),
            ('Noisy context', 'irrelevant chunks distract', 'teal', ['', '●', '◐', '']),
            ('Hallucination', 'claim unsupported by context', 'amber', ['', '', '●', '']),
            ('Off-topic answer', 'grounded but ignores the ask', 'amber', ['', '', '', '●'])]
    for j, (a, b, c, marks) in enumerate(rows):
        y = 110 + j * 66
        g.append(rect(10, y, 240, 58, 'gray', fill='#fff'))
        g.append(rect(10, y, 6, 58, c, rx=2, fill=col(c)))
        g.append(T(26, y + 24, a, 'tb'))
        g.append(T(26, y + 43, b, 'ts'))
        for i, m in enumerate(marks):
            x = 260 + i * 142
            g.append(rect(x, y, 136, 58, 'gray', fill='#fff' if not m else C['purple'][1], sw=1))
            cx, cy = x + 68, y + 29
            if m == '●':
                g.append(circ(cx, cy, 11, 'purple', fill=C['purple'][0]))
            elif m == '◐':
                g.append(circ(cx, cy, 11, 'purple', fill='#fff'))
                g.append(f'<path d="M{cx},{cy - 11} A11,11 0 0 1 {cx},{cy + 11} z" fill="{C["purple"][0]}"/>')
            else:
                g.append(line(cx - 8, cy, cx + 8, cy, '#cbd5e1', sw=1.5))
    g.append(circ(20, 451, 6, 'purple', fill=C['purple'][0]))
    g.append(T(32, 455, 'primary', 'ts'))
    g.append(circ(100, 451, 6, 'purple', fill='#fff'))
    g.append(f'<path d="M100,445 A6,6 0 0 1 100,457 z" fill="{C["purple"][0]}"/>')
    g.append(T(112, 455, 'secondary signal', 'ts'))
    g.append(T(826, 455, 'low recall → retriever · high recall + low faithfulness → generator', 'ts', 'e'))
    fw = [('Ragas', 'metrics + synthetic test-set generation'), ('DeepEval', 'pytest-style assertions, CI gating'), ('LangSmith', 'traces, datasets, LLM-as-judge runs')]
    for i, (a, b) in enumerate(fw):
        x = 10 + i * 275
        g.append(box(x, 470, 265, 58, 'purple', [a, b]))
    return svg(''.join(g))


# ---------- 19 production
def s19():
    g = []
    r1 = [(10, 80, 'gray', ['User', 'SSO token']), (115, 140, 'gray', ['API Gateway', 'AuthN · rate limit']),
          (280, 165, 'purple', ['Input Guardrails', 'prompt-injection · PII', 'topic policy']),
          (470, 160, 'teal', ['Semantic Cache', 'sim ≥ 0.95 → hit']), (655, 175, 'teal', ['Rewrite + Embed', 'query transforms'])]
    g.append(T(10, 26, 'REQUEST PATH', 'th', 's', 'teal'))
    for x, w, c, ls in r1:
        g.append(box(x, 38, w, 70, c, ls))
    for a, b in [(90, 115), (255, 280), (445, 470), (630, 655)]:
        g.append(arrow(a, 73, b, 73, 'teal'))
    g.append(T(642, 30, 'miss ↓', 'tmx', 'm', 'gray'))
    g.append(arrow(742, 108, 742, 170, 'teal'))
    r2 = [(640, 190, 'teal', ['Hybrid Retrieval', 'ACL filter: user.groups', '∩ doc.acl']), (500, 115, 'teal', ['Rerank', 'cross-encoder']),
          (355, 120, 'amber', ['LLM', 'context isolated', 'in delimiters']), (165, 165, 'purple', ['Output Guardrails', 'groundedness · PII', 'citation check']),
          (10, 130, 'green', ['Answer', '+ citations'])]
    for x, w, c, ls in r2:
        g.append(box(x, 170, w, 70, c, ls))
    for a, b in [(640, 615), (500, 475), (355, 330), (165, 140)]:
        g.append(arrow(a, 205, b, 205, 'teal' if a > 400 else 'amber'))
    g.append(poly([(550, 108), (550, 140), (75, 140), (75, 170)], 'green', dash=True))
    g.append(lab(320, 140, 'cache hit · ~10 ms', 'green'))
    g.append(T(10, 284, 'INGESTION · ACL SYNC', 'th', 's', 'blue'))
    g.append(box(10, 295, 170, 70, 'gray', ['Source systems', 'SharePoint · Confluence · DB']))
    g.append(box(205, 295, 175, 70, 'blue', ['Parse · Chunk · Embed', 'contextual enrichment']))
    g.append(box(405, 295, 175, 70, 'purple', ['ACL Sync', 'doc.acl ← source perms', 'on every change']))
    g.append(cyl(605, 285, 225, 90, 'gray', ['Vector + BM25 Index', 'tenant-partitioned']))
    for a, b in [(180, 205), (380, 405), (580, 605)]:
        g.append(arrow(a, 330, b, 330, 'blue'))
    g.append(arrow(717, 285, 717, 240, 'teal'))
    # latency
    g.append(T(10, 410, 'LATENCY BUDGET · p95 target ≈ 1.2 s', 'th', 's', 'amber'))
    seg = [('In-guard', 70, 'purple', 1), ('Cache+Embed', 40, 'teal', 2), ('Retrieve', 60, 'teal', 1), ('Rerank', 120, 'teal', 2),
           ('LLM', 650, 'amber', 0), ('Out-guard', 60, 'purple', 1), ('headroom', 200, 'gray', 0)]
    x = 10.0
    sc = 0.68
    for n, ms, c, row in seg:
        w = ms * sc
        g.append(rect(round(x, 1), 424, round(w, 1), 30, c, rx=0, dash=(n == 'headroom'), fill=None if n != 'LLM' else '#fbe3bb', sw=1.2))
        cx = x + w / 2
        if n == 'LLM':
            g.append(T(cx, 444, '650 ms · time-to-first-token (then stream)', 'tmx', 'm', 'amber'))
        elif n == 'headroom':
            g.append(T(cx, 444, 'headroom 200', 'tmx', 'm', 'gray'))
        else:
            g.append(T(cx, 444, str(ms), 'tmx', 'm', c))
            ly = 476 if row == 1 else 494
            g.append(line(round(cx, 1), 454, round(cx, 1), ly - 11, c, sw=1))
            g.append(T(cx, ly, n, 'ts', 'm', c))
        x += w
    g.append(T(10, 524, 'Stream tokens to hide LLM latency · cache embeddings and frequent answers · run guards in parallel where possible', 'ts'))
    return svg(''.join(g))


# ------------------------------------------------------------------ content
PH = {1: ('PHASE 1 · BEGINNER FOUNDATIONS', 'blue'), 2: ('PHASE 2 · CORE RETRIEVAL MECHANICS', 'teal'),
      3: ('PHASE 3 · ADVANCED CHUNKING & QUERY INTELLIGENCE', 'blue'), 4: ('PHASE 4 · NEXT-GEN & AGENTIC RAG', 'amber'),
      5: ('PHASE 5 · PRODUCTION, EVALUATION & GOVERNANCE', 'purple')}

SLIDES = [
    dict(kind='title', notes="Think of RAG as turning a closed-book exam into an open-book exam: the model stays the same, but now it can look things up before it answers. Today we build the bookshelf (indexing), the librarian (retrieval) and the exam grader (evaluation) — and then make them production-grade."),
    dict(ph=1, acc='amber', title='The Problem with Standalone LLMs', svg=s2, bullets=[
        '<b>Frozen knowledge:</b> weights stop at a training cutoff',
        '<b>No private data:</b> never saw your contracts, tickets or wiki',
        '<b>Hallucination:</b> gaps get filled with fluent guesses',
        '<b>RAG:</b> retrieve evidence first, then generate — with citations'],
        notes="A standalone LLM is a brilliant colleague who has been on a desert island since its training cutoff: articulate, but unaware of anything new or private. Ask it about your 2026 policy and it will confidently guess. RAG hands it the actual policy page before it answers, and lets you check the citation."),
    dict(ph=1, acc='blue', title='The Big Picture: Two Halves of RAG', svg=s3, bullets=[
        '<b>Write path</b> (offline): parse → chunk → embed → upsert',
        '<b>Query path</b> (online): embed query → search → prompt → LLM',
        'The two halves meet at the <b>vector database</b>',
        'Both must use the <b>same embedding model</b>'],
        notes="Picture a library. The write path is the cataloguing team shelving and indexing books overnight; the query path is the librarian fetching the right pages when a visitor asks. If the two teams used different catalogue systems — different embedding models — the librarian would never find anything."),
    dict(ph=1, acc='blue', title='Documents to Chunks', svg=s4, bullets=[
        '<b>Parse</b> first: layout, tables, OCR, strip boilerplate',
        '<b>Fixed-size:</b> simple, but cuts ideas in half',
        '<b>Recursive:</b> split on ¶ → line → sentence, then pack',
        '<b>Overlap</b> of 10–20% keeps boundary sentences whole'],
        notes="Chunking is cutting a long document into index cards. Cut blindly every N words and a sentence gets split across two cards, so neither card makes sense; cut at paragraph and sentence boundaries, and let neighbouring cards overlap a little, so every idea survives intact on at least one card."),
    dict(ph=1, acc='teal', title='Embeddings & Vector Space', svg=s5, bullets=[
        'An <b>embedding</b> maps text → a vector of hundreds to thousands of numbers',
        'Similar meaning ⇒ <b>nearby vectors</b>, even with no shared words',
        '<b>Cosine similarity</b> compares direction, not length',
        'Embed queries and chunks with the <b>same model</b>'],
        notes="An embedding is GPS coordinates for meaning. 'Refund policy' and 'money-back guarantee' live on the same street even though they share no words. Cosine similarity asks whether two arrows point the same way — the smaller the angle, the closer the meaning."),
    dict(ph=2, acc='teal', title='Vector Databases & Indexing (HNSW)', svg=s6, bullets=[
        'Brute force is <b>O(N)</b> — too slow at millions of vectors',
        '<b>HNSW:</b> multi-layer graph, sparse top → dense bottom',
        'Greedy hops toward q, then <b>descend</b> a layer',
        '<b>Approximate:</b> trades a little recall for orders-of-magnitude speed'],
        notes="HNSW works like the road network. You start on the interstate (top layer) to get near your destination fast, exit onto state roads, then local streets to find the exact house. You visit a few dozen nodes instead of knocking on all ten million doors — at the cost of occasionally missing the single closest one."),
    dict(ph=2, acc='teal', title='Lexical (BM25) vs. Semantic (Dense) Search', svg=s7, bullets=[
        '<b>BM25:</b> exact terms, weighted by rarity (IDF)',
        '<b>Dense:</b> meaning, paraphrase, intent',
        'BM25 wins on <b>IDs, codes, acronyms, names</b>',
        'Dense wins when <b>words differ but meaning matches</b>'],
        notes="BM25 is Ctrl+F with smart weighting — perfect when the user types the exact error code on their screen. Dense search is the colleague who understands what you mean even when you use different words. Real enterprise queries need both, which sets up the next slide."),
    dict(ph=2, acc='teal', title='Hybrid Search & Reciprocal Rank Fusion', svg=s8, bullets=[
        'Run <b>BM25 + dense in parallel</b>',
        'RRF fuses by <b>rank</b>, ignoring incompatible raw scores',
        'Score = Σ <code>1 / (k + r + 1)</code>, r = 0-based rank',
        '<b>k = 60</b> flattens the advantage of any single #1'],
        formula='RRF(d) = Σ 1 / (k + r + 1)',
        notes="RRF is like combining two judges' rankings in a competition: you don't trust their raw scores because they use different scales, only the placings. A document both judges rank highly (A) beats one that only one judge loves (C or E), and k = 60 keeps either judge's #1 from dominating."),
    dict(ph=2, acc='teal', title='Two-Stage Retrieval: Bi-Encoder → Cross-Encoder', svg=s9, bullets=[
        '<b>Stage 1:</b> bi-encoder ANN → Top-50, fast, high recall',
        '<b>Stage 2:</b> cross-encoder reads query + doc together',
        'Reranker (e.g. <code>bge-reranker</code>) → Top-5, high precision',
        'Fewer, better chunks → <b>less noise, lower cost</b>'],
        notes="Think of hiring: a recruiter skims 10,000 résumés with filters to shortlist 50 (the bi-encoder), then a senior interviewer reads each of those 50 carefully against the job description (the cross-encoder). You would never ask the senior interviewer to read all 10,000."),
    dict(ph=3, acc='blue', title='Advanced Chunking Strategies', svg=s10, bullets=[
        '<b>Parent–child:</b> search small, return big',
        '<b>Hierarchical:</b> chunks carry their section path',
        '<b>Semantic:</b> split where meaning shifts',
        'Choose by <b>document structure</b>, not by habit'],
        notes="Parent–child works like a book index: the index entry is precise, but you read the whole page it points to. Hierarchical chunking staples the table-of-contents path to every card, and semantic chunking cuts where the topic actually changes, the way a good editor would."),
    dict(ph=3, acc='amber', title='Query Transformation', svg=s11, bullets=[
        '<b>Rewrite:</b> make follow-ups standalone',
        '<b>Multi-query:</b> several phrasings → fuse results',
        '<b>HyDE:</b> embed a fake answer to find real ones',
        '<b>Step-back:</b> also fetch the general principle'],
        notes="Users ask short, sloppy, context-dependent questions. Query transformation is a reference librarian who turns 'and for EU?' into a proper research question, brainstorms synonyms, or sketches what the answer might look like so they can find documents that look like it — that last trick is HyDE."),
    dict(ph=3, acc='purple', title='Contextual Retrieval & Metadata Filtering', svg=s12, bullets=[
        '<b>Pre-filter</b> on tags before ANN: tenant, dept, date',
        'Enforces isolation and shrinks the search space',
        '<b>Contextual retrieval:</b> prepend an LLM-written context to each chunk',
        'Anthropic reported <b>49% fewer failed retrievals</b> (67% with reranking)'],
        notes="Metadata filtering is checking the badge at the door before entering the archive room — you never even see other tenants' files. Contextual retrieval is writing the book title and chapter on every photocopied page, so a lone page still makes sense when it's pulled out of the binder."),
    dict(ph=4, acc='purple', title='Corrective RAG (CRAG)', svg=s13, bullets=[
        'A <b>retrieval evaluator</b> grades each chunk',
        '<b>Correct</b> → refine; <b>Incorrect</b> → web search',
        '<b>Ambiguous</b> → combine both sources',
        'Guards against confidently using bad context'],
        notes="CRAG puts a fact-checker between the librarian and the writer. If the fetched documents look right, trim them to the useful sentences; if they look wrong, throw them out and search the web; if unsure, do both. It's cheap insurance against garbage in, garbage out."),
    dict(ph=4, acc='purple', title='Self-RAG: Reflection Tokens', svg=s14, bullets=[
        'The model is trained to emit <b>reflection tokens</b>',
        'It decides <b>when</b> to retrieve — not on every turn',
        'Scores relevance, support and usefulness per candidate',
        'Keeps the best-supported segment → <b>self-verified citations</b>'],
        notes="Self-RAG is a student trained to annotate their own essay as they write: do I need a source here, is this source relevant, does my sentence actually follow from it, is this useful? Those annotations are special tokens the model learned to emit, so the critique happens inside generation."),
    dict(ph=4, acc='teal', title='GraphRAG: Knowledge Graphs + Vectors', svg=s15, bullets=[
        'Flat vectors find <b>single facts</b>, not chains',
        'Multi-hop answers are spread across chunks',
        '<b>GraphRAG:</b> extract entities + relations → traverse',
        'Combine: vectors find entry nodes, the graph walks the hops'],
        notes="Flat vector search is asking 'which suppliers are affected?' of a pile of shuffled index cards: each card holds one fact, and none mentions both the port and a supplier. A knowledge graph ties those cards together with string, so you can follow it from the port, through the ships, to the suppliers."),
    dict(ph=4, acc='amber', title='Agentic RAG', svg=s16, bullets=[
        'An <b>orchestrator LLM</b> plans and calls tools',
        '<b>ReAct:</b> Thought → Action → Observation, repeat',
        'Tools: SQL, vector search, graph, APIs',
        'Trade-off: <b>flexibility vs. latency, cost, testability</b>'],
        notes="Agentic RAG turns the LLM from a reader into a project manager. It thinks about what it still needs, picks a tool, reads the result and decides the next step — the ReAct loop — until the question is fully answered. The power comes with more calls, more latency and much harder testing."),
    dict(ph=5, acc='purple', title='The RAG Triad', svg=s17, bullets=[
        '<b>Context relevance:</b> query ↔ context',
        '<b>Groundedness:</b> context ↔ answer',
        '<b>Answer relevance:</b> query ↔ answer',
        'Each edge points to a <b>different fix</b>'],
        notes="The triad is a three-way handshake: did we fetch the right material, did we stay faithful to it, and did we actually answer the question? A failing edge tells you which part of the pipeline to fix, the way a mechanic isolates engine, transmission or tyres."),
    dict(ph=5, acc='purple', title='Evaluating with Ragas / DeepEval / LangSmith', svg=s18, bullets=[
        'Split failures into <b>retrieval</b> vs. <b>generation</b>',
        'Recall & precision judge the retriever',
        'Faithfulness & relevancy judge the generator',
        'Run a <b>golden set</b> in CI; trace in production'],
        notes="Read this matrix like a doctor's diagnostic chart: symptoms on the rows, tests on the columns. Low context recall means the retriever missed; high recall with low faithfulness means the generator is making things up — two very different fixes, owned by different parts of the code."),
    dict(ph=5, acc='purple', title='Production Architecture & Security', svg=s19, bullets=[
        '<b>ACLs synced at ingest</b>, enforced as filters at query time',
        '<b>Guardrails</b> on input (injection) and output (grounding, PII)',
        '<b>Semantic cache</b> skips the pipeline on repeat questions',
        'Budget latency: <b>LLM time-to-first-token dominates</b> — stream it'],
        notes="Production RAG is airport security for knowledge: ID check at the gate, a scanner for dangerous inputs, a fast lane for frequent travellers, and boarding only at gates your ticket allows. Every checkpoint spends part of a fixed latency budget, and the LLM's first token is the biggest line item."),
    dict(kind='table', ph=5, acc='purple', title='Cheat Sheet & Architectural Decision Matrix',
         notes="Treat this as a menu, not a ladder. Most teams should start with hybrid search plus reranking plus evaluation, then add a pattern only when the triad metrics show a specific gap. Every box you add to the diagram is one more thing to monitor at 3 a.m."),
]

TABLE = [
    ('FAQ / support bot over stable docs', 'Basic RAG + semantic cache', 'teal', 'Cheap and fast; weak on multi-hop questions', 1),
    ('Technical docs with part numbers, codes', 'Hybrid BM25 + dense, fused with RRF', 'teal', 'Two indexes to build and keep in sync', 2),
    ('High-stakes answers (legal, medical, finance)', 'Two-stage rerank + groundedness guardrail', 'purple', '+100–300 ms latency per query', 3),
    ('Long structured docs (contracts, manuals)', 'Parent–child / hierarchical chunking', 'blue', 'More storage; careful chunk-ID mapping', 2),
    ('Multi-tenant enterprise search', 'Metadata pre-filter + ACL sync at ingest', 'purple', 'Heavy filters can hurt ANN recall', 3),
    ('Incomplete or fast-changing corpus', 'Corrective RAG with web fallback', 'amber', 'Trusting external sources; extra latency', 3),
    ('Multi-hop entity questions (supply chain)', 'GraphRAG (graph + vectors)', 'teal', 'Costly entity extraction and graph upkeep', 4),
    ('Analytical questions across many sources', 'Agentic RAG (ReAct + tools)', 'amber', 'Latency, cost, much harder to evaluate', 5),
]


def slide_html(i, s):
    n = len(SLIDES)
    num = f'{i + 1:02d}'
    notes = f'<aside class="notes"><div class="nh">PRESENTER NOTES · {num}</div><p>{e(s["notes"])}</p></aside>'
    if s.get('kind') == 'title':
        phases = ''.join(f'<li><span class="pn" style="border-color:{C[c][0]};color:{C[c][0]}">0{k}</span><span>{t}</span><em>{r}</em></li>'
                         for k, t, r, c in [(1, 'Beginner foundations', '02–05', 'blue'), (2, 'Core retrieval mechanics', '06–09', 'teal'),
                                            (3, 'Chunking & query intelligence', '10–12', 'blue'), (4, 'Next-gen & agentic RAG', '13–16', 'amber'),
                                            (5, 'Production, eval & governance', '17–20', 'purple')])
        return f'''<section class="slide title-slide" data-i="{i}">
<div class="kicker">LIVE TEACHING DECK · {n} SLIDES · RETRIEVAL-AUGMENTED GENERATION</div>
<h1>RAG: From Zero to<br>Production Architecture</h1>
<p class="sub">Fundamentals → retrieval mechanics → agentic patterns → evaluation &amp; governance</p>
<div class="tbody"><ol class="phases">{phases}</ol><div class="tviz">{s1()}</div></div>
{notes}</section>'''
    ph, pc = PH[s['ph']]
    head = f'''<header class="sh"><div class="num">{num}</div><div><div class="phase" style="color:{C[pc][0]}">{ph}</div><h2>{e(s["title"])}</h2></div></header>'''
    if s.get('kind') == 'table':
        rows = ''.join(f'<tr><td>{e(a)}</td><td><span class="dot" style="background:{C[c][0]}"></span><b>{e(b)}</b></td><td>{e(d)}</td><td class="cx">' + ''.join(f'<i class="{"on" if k < n else ""}" style="--c:{C[c][0]}"></i>' for k in range(5)) + '</td></tr>'
                       for a, b, c, d, n in TABLE)
        body = f'''<div class="sb full"><table class="cheat"><thead><tr><th>Use case</th><th>Recommended RAG pattern</th><th>Key trade-off</th><th>Complexity</th></tr></thead><tbody>{rows}</tbody></table>
<div class="cheat-foot"><span class="tag">DEFAULT START</span> hybrid search + reranking + RAG-triad evaluation → add a pattern only when a metric shows a specific gap.</div></div>'''
    else:
        lis = ''.join(f'<li>{b}</li>' for b in s['bullets'])
        f = f'<div class="formula">{e(s["formula"])}</div>' if s.get('formula') else ''
        body = f'''<div class="sb"><div class="bul" style="--acc:{C[s["acc"]][0]}"><ul>{lis}</ul>{f}</div><div class="viz">{s["svg"]()}</div></div>'''
    return f'<section class="slide" data-i="{i}">{head}{body}{notes}</section>'


def markers():
    out = []
    for k, (s, _) in C.items():
        out.append(f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{s}"/></marker>')
        out.append(f'<marker id="as-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{s}"/></marker>')
    # allow hex-colored arrows to fall back
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(out) + '</defs></svg>'


CSS = r'''
:root{--sans:"Inter","Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;--mono:"JetBrains Mono","SFMono-Regular",Menlo,Consolas,"Liberation Mono",monospace;
--ink:#0f172a;--mute:#475569;--line:#cbd5e1;--blue:#2563eb;--teal:#0d9488;--amber:#d97706;--purple:#7c3aed;--gray:#64748b}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#d9e0ea;overflow:hidden;font-family:var(--sans);color:var(--ink)}
#stage{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0;background-color:#fdfefe;
background-image:linear-gradient(rgba(37,99,235,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(37,99,235,.10) 1px,transparent 1px),
linear-gradient(rgba(37,99,235,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(37,99,235,.045) 1px,transparent 1px);
background-size:120px 120px,120px 120px,24px 24px,24px 24px;box-shadow:0 10px 40px rgba(15,23,42,.18);overflow:hidden}
#stage:before{content:"";position:absolute;inset:10px;border:1px solid rgba(15,23,42,.18);pointer-events:none;z-index:1}
#progress{position:absolute;top:0;left:0;height:4px;background:linear-gradient(90deg,var(--blue),var(--teal),var(--amber),var(--purple));transition:width .3s;z-index:5}
.slide{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity .28s ease}
.slide.active{opacity:1;visibility:visible}
.sh{position:absolute;left:40px;right:40px;top:26px;height:72px;display:flex;gap:18px;align-items:center;border-bottom:1.5px solid var(--ink)}
.num{font-family:var(--mono);font-size:15px;font-weight:700;border:1.5px solid var(--ink);padding:8px 10px;background:#fff}
.phase{font-family:var(--mono);font-size:11.5px;font-weight:700;letter-spacing:.12em;margin-bottom:4px}
h2{font-size:29px;letter-spacing:-.01em;font-weight:800}
.sb{position:absolute;left:40px;right:40px;top:110px;height:548px;display:grid;grid-template-columns:320px 1fr;gap:20px}
.sb.full{display:block}
.bul{padding-top:14px}
.bul ul{list-style:none}
.bul li{position:relative;padding-left:20px;font-size:16.5px;line-height:1.42;margin-bottom:18px;color:#1e293b}
.bul li:before{content:"";position:absolute;left:0;top:8px;width:9px;height:9px;background:var(--acc)}
.bul b{color:var(--ink)}
code,.formula{font-family:var(--mono)}
code{font-size:.9em;background:#eef2f7;padding:1px 5px;border:1px solid #dbe2ea}
.formula{margin-top:8px;border:1.5px solid var(--teal);background:#fff;padding:12px 14px;font-size:15px;color:var(--teal);font-weight:700}
.viz{display:flex;align-items:center;justify-content:center;min-width:0}
.viz svg,.tviz svg{width:100%;height:100%}
.dg text{font-family:var(--sans);fill:#0f172a;white-space:pre}
.dg .t{font-size:13px}.dg .tb{font-size:13.5px;font-weight:700}.dg .ts{font-size:11px;fill:#475569}
.dg .tm{font-family:var(--mono);font-size:11px}.dg .tmx{font-family:var(--mono);font-size:10px}
.dg .th{font-size:11px;font-weight:700;letter-spacing:.08em}.dg .tbig{font-size:16px;font-weight:700}
/* title */
.title-slide .kicker{position:absolute;left:60px;top:58px;font-family:var(--mono);font-size:12.5px;letter-spacing:.14em;color:var(--blue);font-weight:700}
.title-slide h1{position:absolute;left:60px;top:86px;font-size:56px;line-height:1.04;font-weight:850;letter-spacing:-.025em}
.title-slide .sub{position:absolute;left:62px;top:218px;font-size:18px;color:var(--mute)}
.tbody{position:absolute;left:60px;right:40px;top:272px;height:384px;display:grid;grid-template-columns:330px 1fr;gap:20px;border-top:1.5px solid var(--ink);padding-top:18px}
.phases{list-style:none}
.phases li{display:grid;grid-template-columns:44px 1fr auto;align-items:center;gap:10px;padding:11px 0;border-bottom:1px dashed var(--line);font-size:15.5px;font-weight:600}
.phases .pn{font-family:var(--mono);font-size:13px;border:1.5px solid;text-align:center;padding:4px 0;background:#fff}
.phases em{font-style:normal;font-family:var(--mono);font-size:12px;color:var(--mute)}
/* table */
.cheat{width:100%;border-collapse:collapse;background:#fff;border:1.5px solid var(--ink);font-size:14.5px}
.cheat th{font-family:var(--mono);font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;text-align:left;padding:11px 14px;background:#f1f4f8;border-bottom:1.5px solid var(--ink)}
.cheat td{padding:11px 14px;border-bottom:1px solid var(--line);vertical-align:middle;line-height:1.3}
.cheat td:first-child{width:31%;color:#1e293b}.cheat td:nth-child(2){width:33%}.cheat td{padding:13px 14px}.cx{white-space:nowrap}.cx i{display:inline-block;width:12px;height:12px;border:1.5px solid var(--c);margin-right:3px}.cx i.on{background:var(--c)}.cheat td:last-child{color:var(--mute)}
.dot{display:inline-block;width:10px;height:10px;margin-right:9px;vertical-align:1px}
.cheat-foot{margin-top:16px;font-size:15px;color:#1e293b}
.tag{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.1em;color:#fff;background:var(--purple);padding:3px 8px;margin-right:8px}
/* notes */
.notes{display:none;position:absolute;left:40px;right:40px;bottom:66px;background:#fff;border:1.5px solid var(--ink);border-left:6px solid var(--amber);
padding:14px 18px;box-shadow:0 8px 24px rgba(15,23,42,.18);z-index:4}
body.notes-on .notes{display:block}
.nh{font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.12em;color:var(--amber);margin-bottom:6px}
.notes p{font-size:16px;line-height:1.5}
/* footer */
#foot{position:absolute;left:40px;right:40px;bottom:12px;height:44px;display:flex;align-items:center;justify-content:space-between;border-top:1px solid var(--line);z-index:6}
.legend{display:flex;gap:14px;font-size:11.5px;color:var(--mute)}
.legend span:before{content:"";display:inline-block;width:10px;height:10px;margin-right:5px;vertical-align:-1px;background:var(--c)}
.ctrl{display:flex;align-items:center;gap:10px}
button{font-family:var(--mono);font-size:12.5px;font-weight:700;border:1.5px solid var(--ink);background:#fff;color:var(--ink);padding:6px 12px;cursor:pointer}
button:hover{background:var(--ink);color:#fff}
button.on{background:var(--amber);border-color:var(--amber);color:#fff}
#counter{font-family:var(--mono);font-size:14px;font-weight:700;min-width:74px;text-align:center}
@media (prefers-reduced-motion:reduce){.slide,#progress{transition:none}}
'''

JS = r'''
(function(){
  const stage=document.getElementById('stage');
  const slides=[...document.querySelectorAll('.slide')];
  const N=slides.length, pad=n=>String(n).padStart(2,'0');
  let cur=0;
  function fit(){const s=Math.min(innerWidth/1280,innerHeight/720);
    stage.style.transform=`scale(${s})`;
    stage.style.left=((innerWidth-1280*s)/2)+'px';stage.style.top=((innerHeight-720*s)/2)+'px';}
  function go(i){cur=Math.max(0,Math.min(N-1,i));
    slides.forEach((el,k)=>el.classList.toggle('active',k===cur));
    document.getElementById('counter').textContent=pad(cur+1)+' / '+pad(N);
    document.getElementById('progress').style.width=((cur+1)/N*100)+'%';
    document.getElementById('prev').disabled=cur===0;document.getElementById('next').disabled=cur===N-1;
    history.replaceState(null,'','#'+(cur+1));}
  function notes(){document.body.classList.toggle('notes-on');
    document.getElementById('nbtn').classList.toggle('on',document.body.classList.contains('notes-on'));}
  document.getElementById('prev').onclick=()=>go(cur-1);
  document.getElementById('next').onclick=()=>go(cur+1);
  document.getElementById('nbtn').onclick=notes;
  addEventListener('keydown',ev=>{
    if(ev.metaKey||ev.ctrlKey||ev.altKey)return;
    const k=ev.key;
    if(k==='ArrowRight'||k==='PageDown'||k===' '){ev.preventDefault();go(cur+1);}
    else if(k==='ArrowLeft'||k==='PageUp'){ev.preventDefault();go(cur-1);}
    else if(k==='Home')go(0);else if(k==='End')go(N-1);
    else if(k==='n'||k==='N')notes();
  });
  let tx=null;
  addEventListener('touchstart',ev=>{tx=ev.touches[0].clientX},{passive:true});
  addEventListener('touchend',ev=>{if(tx===null)return;const d=ev.changedTouches[0].clientX-tx;
    if(Math.abs(d)>50)go(cur+(d<0?1:-1));tx=null},{passive:true});
  addEventListener('resize',fit);fit();
  const h=parseInt(location.hash.slice(1));go(isNaN(h)?0:h-1);
})();
'''


def build():
    slides = '\n'.join(slide_html(i, s) for i, s in enumerate(SLIDES))
    legend = ''.join(f'<span style="--c:{C[c][0]}">{t}</span>' for c, t in
                     [('blue', 'Ingestion'), ('teal', 'Retrieval'), ('amber', 'LLM'), ('purple', 'Eval / Guardrails'), ('gray', 'Data / Storage')])
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>RAG: From Zero to Production Architecture</title><style>{CSS}</style></head>
<body>{markers()}
<div id="stage"><div id="progress"></div>
{slides}
<footer id="foot"><div class="legend">{legend}</div>
<div class="ctrl"><button id="prev" aria-label="Previous slide">◀ PREV</button><span id="counter">01 / 20</span><button id="next" aria-label="Next slide">NEXT ▶</button></div>
<div class="ctrl"><button id="nbtn" title="Toggle presenter notes (N)">NOTES · N</button></div></footer>
</div>
<script>{JS}</script></body></html>'''
    open('/home/claude/RAG Zero to Production.html', 'w').write(doc)
    print(len(doc), 'bytes,', len(SLIDES), 'slides')


if __name__ == '__main__':
    build()

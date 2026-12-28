from p_common import *

def mod(i, name, c, stage, q, topics, bullets, onotes, slides, anti_items, abul, anotes):
    sl = [S(kind='overview', svg=ov([stage], q, topics), bullets=bullets, notes=onotes)] + slides
    sl.append(S(kind='anti', title=f'Module {i} · Top 5 Production Anti-Patterns', acc='red', svg=anti(anti_items), bullets=abul, notes=anotes))
    return dict(id=i, name=name, c=c, slides=sl)


def tp(n, items):
    return [(f'{n:02d}.{k + 1}', a, b, c) for k, (a, b, c) in enumerate(items)] + [(f'{n:02d}.{len(items) + 1}', 'Top 5 anti-patterns', 'what breaks in practice', 'red')]



"""Write a learner-first chapter draft from a compact spec (dict)."""
import json
HEAD = '''---
{fm}lms_summary: "{summary}"
lms_interactive: "{deck}#{n}"
---

import LessonHeader from '@site/src/components/LessonHeader';
import FlowDiagram from '@site/src/components/FlowDiagram';
import TryIt from '@site/src/components/TryIt';
import Quiz from '@site/src/components/Quiz';
import ComparisonTable from '@site/src/components/ComparisonTable';
import UseCaseGrid from '@site/src/components/UseCaseGrid';

<p className="regai-flight-level">Chapter {{frontMatter.chapter}} · Phase {{frontMatter.phase}}</p>

<LessonHeader
  slides="/decks/{deck}#{n}"
  level="{level}"
  minutes={{{minutes}}}
  handsOn={{{hands}}}
  prereqs={{[{prereqs}]}}
  objectives={{[
{objectives}
  ]}}
/>
'''
def js(s): return json.dumps(s, ensure_ascii=False)
def write(path, c):
    pre = ', '.join('{label: %s, to: %s}' % (js(l), js(t)) for l, t in c['prereqs'])
    obj = '\n'.join('    %s,' % js(o) for o in c['objectives'])
    out = HEAD.format(fm=c.get('fm', ''), summary=c['summary'].replace('"', "'"), deck=c['deck'], n=c['n'], level=c['level'], minutes=c['minutes'], hands=c['hands'], prereqs=pre, objectives=obj)
    out += '\n## In one minute\n\n' + '\n'.join('- ' + b for b in c['minute']) + '\n'
    out += '\n## Why it matters\n\n' + c['why'] + '\n'
    out += '\n## The idea in plain words\n\n' + c['idea'].strip() + '\n'
    out += '\n' + c['flow'].strip() + '\n'
    if c.get('after'): out += '\n' + c['after'].strip() + '\n'
    out += '\n## Worked example: ' + c['ex_title'] + '\n\n' + c['example'].strip() + '\n'
    out += '\n<TryIt notebook="%s" minutes={%d} title=%s>\n\n%s\n\n</TryIt>\n' % (c['nb'], c['nb_min'], js(c['nb_title']), c['nb_text'])
    out += '\n## Common mistakes\n\n' + '\n'.join('- **%s** *Symptom:* %s *Fix:* %s' % m for m in c['mistakes']) + '\n'
    if isinstance(c['uc'], dict):
        g = ['<UseCaseGrid']
        for dom, cards in c['uc'].items():
            g.append('  %s={[' % dom)
            for t, p, so, r in cards:
                g.append('    {title: %s, problem: %s, solution: %s, risk: %s},' % (js(t), js(p), js(so), js(r)))
            g.append('  ]}')
        ucs = '\n'.join(g) + '\n/>'
    else:
        ucs = '{{USECASES %s}}' % c['uc']
    out += '\n## In your industry\n\n%s\n\n## Compare at a glance\n\n%s\n' % (ucs, c.get('comparison', '{{COMPARISON}}').strip())
    qs = ',\n'.join('    {q: %s, options: [%s], answer: %d, why: %s}' % (js(q), ', '.join(js(o) for o in opts), a, js(w)) for q, opts, a, w in c['quiz'])
    out += '\n## Check your understanding\n\n<Quiz\n  chapter="%s"\n  questions={[\n%s,\n  ]}\n/>\n' % (c['ch'], qs)
    out += '\n## Key takeaways\n\n' + '\n'.join('- ' + t for t in c['takeaways']) + '\n\n**Next:** ' + c['next'] + '\n'
    out += '\n<details>\n<summary><strong>Go deeper:</strong> %s</summary>\n\n%s\n\n</details>\n' % (c['deeper'], c.get('deeper_md', '{{DEEPDIVE}}').strip())
    open(path, 'w').write(out)
    print('wrote', path.split('/')[-1], len(out.split()), 'words')


def fd(title, nodes, edges, steps, w=800, h=260):
    def node(n):
        i, l, s, x, y, ww, k = n
        sub = f", sub: '{s}'" if s else ''
        return f"    {{id: '{i}', label: '{l}'{sub}, x: {x}, y: {y}, w: {ww}, kind: '{k}'}},"
    def edge(e):
        a, b, *rest = e
        extra = ''.join(rest)
        return f"{{from: '{a}', to: '{b}'{extra}}}"
    def step(s):
        t, txt, ns, es = s
        return "    {title: '%s', text: '%s', nodes: [%s]%s}," % (t, txt, ', '.join(f"'{n}'" for n in ns), (', edges: [' + ', '.join(f"'{e}'" for e in es) + ']') if es else '')
    return (f'<FlowDiagram\n  title="{title}"\n  width={{{w}}}\n  height={{{h}}}\n  nodes={{[\n' + '\n'.join(node(n) for n in nodes) +
            '\n  ]}\n  edges={[\n    ' + ', '.join(edge(e) for e in edges) + ',\n  ]}\n  steps={[\n' + '\n'.join(step(s) for s in steps) + '\n  ]}\n/>')



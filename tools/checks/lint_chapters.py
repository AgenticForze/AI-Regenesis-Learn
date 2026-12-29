"""Chapter linter: checks every learner-first chapter against the content standard.

Usage:
    python3 tools/checks/lint_chapters.py                 # all chapters under docs/
    python3 tools/checks/lint_chapters.py docs/16-domain-deep-dives/finance/16-1-2-research-copilot-agent.mdx

Pages that are not learner-first chapters (no <LessonHeader>) are skipped. Exit code 1 on any issue.
The same rules are taught in chapter 18.7 and its notebook.
"""
import os, pathlib, re, sys

ROOT = pathlib.Path(os.environ.get('RGL_ROOT') or pathlib.Path(__file__).resolve().parents[2])
REQUIRED_FM = ['title', 'sidebar_label', 'sidebar_position', 'phase', 'chapter', 'prerequisites', 'tags']
REQUIRED_PARTS = ['<LessonHeader', '## In one minute', '## Why it matters', '## The idea in plain words', '<FlowDiagram',
                  '## Worked example', '## Common mistakes', '<UseCaseGrid', '<ComparisonTable', '<Quiz', '## Key takeaways']


def lint(text: str) -> list[str]:
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        return ['missing front matter']
    fm = dict(line.split(':', 1) for line in m.group(1).splitlines() if ':' in line and not line.startswith(' '))
    issues = [f'front matter: missing {k}' for k in REQUIRED_FM if k not in fm]
    body = text[m.end():]
    issues += [f'missing section or component: {p}' for p in REQUIRED_PARTS if p not in body]
    prose = re.sub(r'```.*?```|`[^`]*`', '', body, flags=re.S)
    prose = re.sub(r'(?m)^\s*\{.*$', '', prose)  # JSX prop lines are not Markdown
    if re.search(r'(?<!\\)\$\d[\d,.]*( ?(million|billion|a month|a year|per|one-off)|,\d{3})', prose):
        issues.append('unescaped $ before an amount: the math plugin may render it as a formula')
    tryit = re.search(r'<TryIt[^>]*notebook="([^"]+)"', body)
    if tryit and not (ROOT / tryit.group(1)).exists():
        issues.append(f'notebook not found: {tryit.group(1)}')
    if '<Quiz' in body:
        q = len(re.findall(r'\{\s*(q|question):', body))
        if q < 4:
            issues.append(f'quiz has {q} questions; aim for 4 to 6')
    if re.search(r'\bTODO\b|lorem ipsum|\{\{', body, re.I):
        issues.append('placeholder text left in')
    return issues


def main(paths: list[str]) -> int:
    files = [pathlib.Path(p) for p in paths] or sorted((ROOT / 'docs').rglob('*.mdx'))
    checked = bad = 0
    for f in files:
        text = f.read_text()
        if '<LessonHeader' not in text:
            continue
        checked += 1
        issues = lint(text)
        if issues:
            bad += 1
            print(f'{f.relative_to(ROOT) if f.is_absolute() else f}:')
            for i in issues:
                print(f'  - {i}')
    print(f'{checked} chapters checked, {bad} with issues')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

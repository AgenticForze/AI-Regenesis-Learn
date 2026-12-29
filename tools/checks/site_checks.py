"""Release checks for the built site, run in a real browser (Playwright + Chromium).

Usage (after `npm run build`):
    python3 tools/checks/site_checks.py                  # every check
    python3 tools/checks/site_checks.py --phase 16       # chapter checks for one phase only
    python3 tools/checks/site_checks.py --only sweep,a11y

Checks
  chapters  every chapter at desktop (1280 px) and phone (390 px) width: page loads, no sideways
            scroll, no unfilled placeholders, the Colab button points at the chapter's notebook,
            the slides link opens a module, and no diagram label overflows its box
  sweep     every built page at phone width: HTTP 200, no sideways scroll, no JavaScript errors
  a11y      WCAG 2 A/AA rules (axe-core) on key pages and one chapter per phase, at phone width
  external  no page requests anything from another host (privacy promise)

Exit code 1 if any check fails. Needs: pip install playwright && python -m playwright install chromium,
and `npm install` (axe-core is a dev dependency).
"""
import argparse, asyncio, functools, http.server, json, os, sys, tempfile, threading

ROOT = os.environ.get('RGL_ROOT') or os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BASE = '/AI-Regenesis-Learn/'
BUILD = os.path.join(ROOT, 'build')
CATALOG = os.path.join(ROOT, 'src', 'data', 'catalog.json')
AXE = os.path.join(ROOT, 'node_modules', 'axe-core', 'axe.min.js')

DIAGRAM_JS = '''()=>{const out=[];document.querySelectorAll('svg').forEach(svg=>{
 const rects=[...svg.querySelectorAll('rect')].map(r=>r.getBBox()).filter(b=>b.width>40&&b.height>20);
 svg.querySelectorAll('text').forEach(t=>{const b=t.getBBox();const cx=b.x+b.width/2, cy=b.y+b.height/2;
  const r=rects.find(r=>cx>r.x&&cx<r.x+r.width&&cy>r.y&&cy<r.y+r.height);
  if(r&&(b.x<r.x-1||b.x+b.width>r.x+r.width+1)) out.push(t.textContent);});});return out;}'''

INFO_JS = '''()=>({
  colab:[...document.querySelectorAll('a')].map(a=>a.href).find(h=>h.includes('colab.research.google.com'))||null,
  slides:[...document.querySelectorAll('a')].filter(a=>a.textContent.includes('Slides for this chapter')).map(a=>a.getAttribute('href'))[0]||null,
  unfilled:document.body.innerText.includes('{{')})'''


def serve():
    """Serve build/ under the production base path on a free local port."""
    if not os.path.isdir(BUILD):
        sys.exit('build/ not found: run `npm run build` first.')
    tmp = tempfile.mkdtemp()
    os.symlink(BUILD, os.path.join(tmp, BASE.strip('/')))
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=tmp)
    httpd = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{httpd.server_address[1]}{BASE}'


def all_pages():
    pages = []
    for d, _, files in os.walk(BUILD):
        if 'index.html' in files:
            rel = os.path.relpath(d, BUILD)
            if rel.startswith(('assets', 'decks', 'lms', 'slides', 'katex', 'img', 'search')):
                continue
            pages.append('' if rel == '.' else rel.replace(os.sep, '/') + '/')
    return sorted(pages)


async def main(args):
    from playwright.async_api import async_playwright
    url = serve()
    catalog = json.load(open(CATALOG))
    chapters = [c for p in catalog for c in p['chapters'] if args.phase is None or p['num'] == args.phase]
    only = set(args.only.split(',')) if args.only else {'chapters', 'sweep', 'a11y', 'external'}
    failures = []
    external = set()

    async with async_playwright() as p:
        launch = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
        browser = await p.chromium.launch(**launch)

        async def page(width, height):
            pg = await browser.new_page(viewport={'width': width, 'height': height})
            pg.on('request', lambda r: external.add(r.url.split('/')[2]) if not r.url.startswith(('http://127.0.0.1', 'data:', 'blob:')) else None)
            return pg

        if 'chapters' in only:
            for w, h in [(1280, 900), (390, 844)]:
                pg = await page(w, h)
                for c in chapters:
                    r = await pg.goto(url + c['url'].lstrip('/') + '/')
                    await pg.wait_for_timeout(400)
                    info = await pg.evaluate(INFO_JS)
                    sw = await pg.evaluate('document.documentElement.scrollWidth')
                    probs = []
                    if r.status != 200: probs.append(f'HTTP {r.status}')
                    if sw > w + 2: probs.append(f'sideways scroll ({sw}px)')
                    if info['unfilled']: probs.append('unfilled placeholder')
                    if c['notebook'] and not (info['colab'] or '').endswith(c['notebook']): probs.append(f"Colab link {info['colab']!r} != {c['notebook']}")
                    if c['notebook'] and not (info['slides'] and '#' in info['slides']): probs.append('slides link missing')
                    if w == 1280:
                        over = await pg.evaluate(DIAGRAM_JS)
                        if over: probs.append(f'diagram labels overflow: {over[:3]}')
                    if probs: failures.append(f"[chapters {w}px] {c['id']} {c['title']}: {'; '.join(probs)}")
                await pg.close()
            print(f'chapters: {len(chapters)} checked at 1280 and 390 px')

        if 'sweep' in only:
            pg = await page(390, 844)
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
            pages = all_pages()
            for s in pages:
                before = len(errs)
                r = await pg.goto(url + s)
                await pg.wait_for_timeout(200)
                sw = await pg.evaluate('document.documentElement.scrollWidth')
                if r.status != 200 or sw > 392 or len(errs) > before:
                    failures.append(f'[sweep] /{s}: status {r.status}, width {sw}, errors {errs[before:]}')
            await pg.close()
            print(f'sweep: {len(pages)} pages')

        if 'a11y' in only:
            if not os.path.exists(AXE):
                failures.append('[a11y] axe-core not installed: run `npm install`')
            else:
                axe = open(AXE).read()
                targets = ['', 'courses/', 'dashboard/', 'privacy/'] + [p['chapters'][len(p['chapters']) // 2]['url'].lstrip('/') + '/' for p in catalog if p['chapters']]
                pg = await page(390, 844)
                for s in targets:
                    await pg.goto(url + s)
                    await pg.wait_for_timeout(800)
                    await pg.add_script_tag(content=axe)
                    v = await pg.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa']}});return r.violations.map(v=>`${v.id} (${v.nodes.length})`)}")
                    if v: failures.append(f'[a11y] /{s}: {v}')
                await pg.close()
                print(f'a11y: {len(targets)} pages scanned')

        await browser.close()

    if 'external' in only and external:
        failures.append(f'[external] requests to other hosts: {sorted(external)}')

    for f in failures:
        print('FAIL', f)
    print('PASS: all checks passed' if not failures else f'{len(failures)} failure(s)')
    return 1 if failures else 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--phase', type=int, help='limit chapter checks to one phase')
    ap.add_argument('--only', help='comma-separated: chapters,sweep,a11y,external')
    sys.exit(asyncio.run(main(ap.parse_args())))

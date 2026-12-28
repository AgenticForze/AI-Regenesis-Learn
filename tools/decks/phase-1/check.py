import asyncio, sys, pathlib
from playwright.async_api import async_playwright
JS = r'''
(i)=>{
 const s=document.querySelectorAll('.slide')[i]; const out=[];
 s.querySelectorAll('svg.dg').forEach(svg=>{
  const texts=[...svg.querySelectorAll('text')].map(t=>{const b=t.getBBox();return {s:t.textContent,x:b.x,y:b.y,w:b.width,h:b.height}});
  const rects=[...svg.querySelectorAll('rect')].filter(r=>r.getAttribute('fill')!=='#ffffff'||r.getAttribute('stroke')!=='none').map(r=>r.getBBox());
  const sh=(a)=>({x:a.x+1,y:a.y+2,w:a.w-2,h:a.h-4});
  for(let a=0;a<texts.length;a++)for(let b=a+1;b<texts.length;b++){
    const A=sh(texts[a]),B=sh(texts[b]);
    if(A.x<B.x+B.w&&B.x<A.x+A.w&&A.y<B.y+B.h&&B.y<A.y+A.h) out.push('TEXT×TEXT: '+texts[a].s+' | '+texts[b].s);}
  for(const t of texts){const A=sh(t);
    for(const r of rects){ if(r.width<2||r.height<2) continue;
      const inter=A.x<r.x+r.width&&r.x<A.x+A.w&&A.y<r.y+r.height&&r.y<A.y+A.h;
      const inside=A.x>=r.x-0.5&&A.x+A.w<=r.x+r.width+0.5&&A.y>=r.y-0.5&&A.y+A.h<=r.y+r.height+0.5;
      if(inter&&!inside) out.push('TEXT×EDGE: '+t.s+' @rect '+[r.x,r.y,r.width,r.height].map(Math.round));}}
  const vb=svg.viewBox.baseVal;
  for(const t of texts) if(t.x<vb.x-1||t.y<vb.y-1||t.x+t.w>vb.x+vb.width+1||t.y+t.h>vb.y+vb.height+1) out.push('OUTSIDE: '+t.s);
 });
 return out;}
'''
async def main():
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10**6
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1280,'height':720})
        url=(pathlib.Path(__file__).resolve().parents[3] / 'static/decks/phase-1-ai-ml-foundations.html').as_uri()
        await pg.goto(url)
        n=await pg.evaluate('document.querySelectorAll(".slide").length')
        for i in range(max(0,lo-1), min(n,hi)):
            await pg.goto(f'{url}#{i+1}'); await pg.reload(); await pg.wait_for_timeout(450)
            issues=await pg.evaluate(JS,i)
            for x in issues: print(f'{i+1:02d}',x)
            if '--shots' in sys.argv: await pg.screenshot(path=f'shots/c{i+1:03d}.png')
        await b.close()
asyncio.run(main())

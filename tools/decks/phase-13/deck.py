import sys, importlib
import build_deck as B
import lib2
from mods_p13 import TITLE_VIZ
from lib2 import C, e, WARN, CUR

MODS = []
for name in ('mods_p13',):
    try:
        m = importlib.import_module(name)
    except ModuleNotFoundError:
        continue
    for key in dir(m):
        if key.startswith('MODULES_'):
            MODS.extend(getattr(m, key))
MODS.sort(key=lambda m: m['id'])

GROUPS = [('Start here', 'M00', 'gray'), ('Decide', 'M01', 'amber'), ('Data and tokens', 'M02–M03', 'blue'),
          ('Architecture and training', 'M04–M06', 'teal'), ('Data, post-train, eval', 'M07–M09', 'purple'), ('Inference and SLMs', 'M10–M14', 'green'), ('Wrap-up', 'M15', 'gray')]


def title_html(i, s, total):
    phases = ''.join(f'<li><span class="pn" style="border-color:{C[c][0]};color:{C[c][0]}">0{k + 1}</span><span>{t}</span><em>{r}</em></li>'
                     for k, (t, r, c) in enumerate(GROUPS))
    return f'''<section class="slide title-slide" data-i="{i}" data-m="0">
<div class="kicker">REGENESIS LEARN · PHASE 13 · 16 MODULES · {total} SLIDES</div>
<h1>Build Your Own<br>LLM &amp; SLM</h1>
<p class="sub">Decide → data → tokenizer → architecture → training → post-training → evaluation → inference → small models</p>
<div class="tbody"><ol class="phases">{phases}</ol><div class="tviz">{TITLE_VIZ()}</div></div>
<aside class="notes"><div class="nh">PRESENTER NOTES · 00.0</div><p>{e(s["notes"])}</p></aside></section>'''


def slide_html(i, mod, k, s, total):
    if s.get('kind') == 'title':
        return title_html(i, s, total)
    mid = mod['id']
    num = f'{mid:02d}.{k}'
    kind = s.get('kind')
    label = f'MODULE {mid:02d} · {mod["name"].upper()}'
    title = s.get('title')
    if kind == 'overview':
        label += ' · OVERVIEW'
        title = title or f'Module {mid}: {mod["name"]}'
    elif kind == 'anti':
        label += ' · ANTI-PATTERNS'
    pc = C['red'][0] if kind == 'anti' else C[mod['c']][0]
    CUR[0] = num
    sv = s.get('svg', '')
    svgs = sv() if callable(sv) else sv
    bhead = {'overview': 'YOU WILL BE ABLE TO', 'anti': 'KEY TAKEAWAYS'}.get(kind, '')
    bh = f'<div class="bhead">{bhead}</div>' if bhead else ''
    lis = ''.join(f'<li>{b}</li>' for b in s.get('bullets', []))
    acc = C[s.get('acc', mod['c'])][0]
    f = f'<div class="formula">{e(s["formula"])}</div>' if s.get('formula') else ''
    if kind == 'html':
        body = f'<div class="sb full">{s["html"]}</div>'
    else:
        body = f'<div class="sb"><div class="bul" style="--acc:{acc}">{bh}<ul>{lis}</ul>{f}</div><div class="viz">{svgs}</div></div>'
    cls = 'slide ov' if kind == 'overview' else 'slide'
    return (f'<section class="{cls}" data-i="{i}" data-m="{mid}"><header class="sh"><div class="num">{num}</div><div>'
            f'<div class="phase" style="color:{pc}">{label}</div><h2>{e(title)}</h2></div></header>{body}'
            f'<aside class="notes"><div class="nh">PRESENTER NOTES · {num}</div><p>{e(s["notes"])}</p></aside></section>')


CSS_EXTRA = r'''
.dg .pkt{display:none}
body.anim-on .dg .pkt{display:inline}
@keyframes march{to{stroke-dashoffset:-18}}
body.anim-on .slide.active .dg .flowdash{animation:march .9s linear infinite}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
body.anim-on .slide.active .viz,body.anim-on .slide.active .tviz{animation:rise .5s ease both}
body.anim-on .slide.active .bul li{animation:rise .45s ease both}
body.anim-on .slide.active .bul li:nth-child(2){animation-delay:.08s}
body.anim-on .slide.active .bul li:nth-child(3){animation-delay:.16s}
body.anim-on .slide.active .bul li:nth-child(4){animation-delay:.24s}
.dg rect,.dg circle,.dg polygon{transition:filter .15s}
.dg rect:hover,.dg polygon:hover{filter:drop-shadow(0 2px 6px rgba(15,23,42,.22))}

.dg .tr{font-size:12px;fill:#334155}
.bhead{font-family:var(--mono);font-size:11.5px;font-weight:700;letter-spacing:.12em;color:var(--acc);margin-bottom:14px}
.slide.ov .sh{border-bottom:3px solid var(--ink)}
#menu{display:none;position:absolute;inset:60px 60px 70px 60px;background:#fff;border:1.5px solid var(--ink);box-shadow:0 20px 50px rgba(15,23,42,.25);z-index:20;padding:22px 26px}
body.menu-on #menu{display:block}
#menu h3{font-family:var(--mono);font-size:13px;letter-spacing:.14em;margin-bottom:14px}
#menu .grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
#menu .mb{display:block;text-align:left;font-family:var(--sans);font-size:14px;font-weight:700;padding:10px 12px;border:1.5px solid var(--line);border-left:6px solid var(--c);background:#fff;color:var(--ink);cursor:pointer}
#menu .mb small{display:block;font-family:var(--mono);font-size:11px;font-weight:400;color:var(--mute);margin-top:3px}
#menu .mb:hover,#menu .mb.cur{background:#f1f5f9;border-color:var(--c);color:var(--ink)}
#menu .x{position:absolute;right:18px;top:14px}
#modtag{font-family:var(--mono);font-size:11.5px;font-weight:700;color:var(--mute);margin-right:6px;max-width:220px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.glos{display:grid;grid-template-columns:1fr 1fr;gap:0 26px}
.glos div{padding:7px 0;border-bottom:1px dashed var(--line);font-size:13.5px;line-height:1.3}
.glos b{font-family:var(--mono);font-size:12.5px;display:inline-block;min-width:150px;color:var(--ink)}
'''

JS = r'''
(function(){
  const stage=document.getElementById('stage');
  const slides=[...document.querySelectorAll('.slide')];
  const N=slides.length, pad=n=>String(n).padStart(3,'0');
  const names=JSON.parse(document.getElementById('modnames').textContent);
  let cur=0;
  function fit(){const s=Math.min(innerWidth/1280,innerHeight/720);
    stage.style.transform=`scale(${s})`;
    stage.style.left=((innerWidth-1280*s)/2)+'px';stage.style.top=((innerHeight-720*s)/2)+'px';}

  // ---- animated data packets along arrows
  const NS='http://www.w3.org/2000/svg';
  let animOn=!matchMedia('(prefers-reduced-motion: reduce)').matches;
  function geom(el){
    if(el.tagName==='line')return `M${el.getAttribute('x1')},${el.getAttribute('y1')} L${el.getAttribute('x2')},${el.getAttribute('y2')}`;
    if(el.tagName==='polyline'){const p=el.getAttribute('points').trim().split(/\s+/);return 'M'+p[0]+' L'+p.slice(1).join(' L');}
    return el.getAttribute('d');}
  document.querySelectorAll('svg.dg').forEach(svg=>{
    let k=0;
    svg.querySelectorAll('[marker-end]').forEach(el=>{
      const d=geom(el); if(!d)return;
      const tmp=document.createElementNS(NS,'path'); tmp.setAttribute('d',d);
      svg.appendChild(tmp); const L=tmp.getTotalLength(); tmp.remove();
      if(L<18)return;
      const c=el.getAttribute('stroke'); const dashed=el.hasAttribute('stroke-dasharray');
      if(dashed) el.classList.add('flowdash');
      const dur=Math.max(1.1,Math.min(3.2,L/110));
      const dot=document.createElementNS(NS,'circle');
      dot.setAttribute('r',dashed?3:4); dot.setAttribute('fill',dashed?'#fff':c);
      dot.setAttribute('stroke',c); dot.setAttribute('stroke-width',dashed?1.6:1.2); dot.setAttribute('class','pkt');
      const am=document.createElementNS(NS,'animateMotion');
      am.setAttribute('dur',dur.toFixed(2)+'s'); am.setAttribute('repeatCount','indefinite');
      am.setAttribute('path',d); am.setAttribute('begin',(-((k*0.37)%dur)).toFixed(2)+'s');
      am.setAttribute('keyPoints','0;1'); am.setAttribute('keyTimes','0;1'); am.setAttribute('calcMode','linear');
      dot.appendChild(am); el.after(dot); k++;
    });
    svg.pauseAnimations();
  });
  function syncAnim(){
    document.body.classList.toggle('anim-on',animOn);
    document.getElementById('abtn').classList.toggle('on',animOn);
    slides.forEach((s,i)=>s.querySelectorAll('svg.dg').forEach(v=>{ if(animOn&&i===cur) v.unpauseAnimations(); else v.pauseAnimations(); }));}
  document.getElementById('abtn').onclick=()=>{animOn=!animOn;syncAnim();};
  function go(i){cur=Math.max(0,Math.min(N-1,i));
    slides.forEach((el,k)=>el.classList.toggle('active',k===cur));
    document.getElementById('counter').textContent=pad(cur+1)+' / '+pad(N);
    document.getElementById('progress').style.width=((cur+1)/N*100)+'%';
    document.getElementById('prev').disabled=cur===0;document.getElementById('next').disabled=cur===N-1;
    const m=slides[cur].dataset.m; document.getElementById('modtag').textContent='M'+String(m).padStart(2,'0')+' · '+names[m];
    document.querySelectorAll('#menu .mb').forEach(b=>b.classList.toggle('cur',b.dataset.m===m));
    syncAnim();
    history.replaceState(null,'','#'+(cur+1));}
  function notes(){document.body.classList.toggle('notes-on');
    document.getElementById('nbtn').classList.toggle('on',document.body.classList.contains('notes-on'));}
  function menu(force){const on=force===undefined?!document.body.classList.contains('menu-on'):force;
    document.body.classList.toggle('menu-on',on);document.getElementById('mbtn').classList.toggle('on',on);}
  document.getElementById('prev').onclick=()=>go(cur-1);
  document.getElementById('next').onclick=()=>go(cur+1);
  document.getElementById('nbtn').onclick=notes;
  document.getElementById('mbtn').onclick=()=>menu();
  document.querySelector('#menu .x').onclick=()=>menu(false);
  document.querySelectorAll('#menu .mb').forEach(b=>b.onclick=()=>{go(+b.dataset.go);menu(false);});
  addEventListener('keydown',ev=>{
    if(ev.metaKey||ev.ctrlKey||ev.altKey)return;
    const k=ev.key;
    if(k==='Escape'){menu(false);return;}
    if(k==='ArrowRight'||k==='PageDown'||k===' '){ev.preventDefault();go(cur+1);}
    else if(k==='ArrowLeft'||k==='PageUp'){ev.preventDefault();go(cur-1);}
    else if(k==='Home')go(0);else if(k==='End')go(N-1);
    else if(k==='n'||k==='N')notes();
    else if(k==='m'||k==='M')menu();
    else if(k==='a'||k==='A'){animOn=!animOn;syncAnim();}
  });
  let tx=null;
  addEventListener('touchstart',ev=>{tx=ev.touches[0].clientX},{passive:true});
  addEventListener('touchend',ev=>{if(tx===null)return;const d=ev.changedTouches[0].clientX-tx;
    if(Math.abs(d)>50)go(cur+(d<0?1:-1));tx=null},{passive:true});
  addEventListener('resize',fit);fit();
  const h=parseInt(location.hash.slice(1));go(isNaN(h)?0:h-1);
})();
'''


def build(out):
    total = sum(len(m['slides']) for m in MODS)
    parts, starts, i = [], {}, 0
    for mod in MODS:
        starts[mod['id']] = i
        for k, s in enumerate(mod['slides']):
            parts.append(slide_html(i, mod, k, s, total))
            i += 1
    import json
    names = {str(m['id']): m['name'] for m in MODS}
    menu = ''.join(f'<button class="mb" data-go="{starts[m["id"]]}" data-m="{m["id"]}" style="--c:{C[m["c"]][0]}">M{m["id"]:02d} · {e(m["name"])}'
                   f'<small>slides {starts[m["id"]] + 1:03d}–{starts[m["id"]] + len(m["slides"]):03d}</small></button>' for m in MODS)
    legend = ''.join(f'<span style="--c:{C[c][0]}">{t}</span>' for c, t in
                     [('blue', 'Data'), ('teal', 'Process'), ('amber', 'Model'), ('purple', 'Risk'), ('gray', 'Cost')])
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Phase 13 — Build Your Own LLM &amp; SLM · Regenesis Learn</title>
<meta name="description" content="Interactive teaching deck for Phase 13 of Regenesis Learn: build vs buy, pretraining data, tokenizers, dense vs MoE, distributed training, compute budgets, synthetic data, post-training, evaluation, inference optimization and small language models."><style>{B.CSS}{CSS_EXTRA}</style></head>
<body>{B.markers()}
<script type="application/json" id="modnames">{json.dumps(names)}</script>
<div id="stage"><div id="progress"></div>
{"".join(parts)}
<div id="menu"><button class="x">CLOSE · ESC</button><h3>JUMP TO A MODULE</h3><div class="grid">{menu}</div></div>
<footer id="foot"><div class="legend">{legend}</div>
<div class="ctrl"><button id="prev" aria-label="Previous slide">◀ PREV</button><span id="counter">001</span><button id="next" aria-label="Next slide">NEXT ▶</button></div>
<div class="ctrl"><span id="modtag"></span><button id="abtn" title="Animation on/off (A)">ANIM · A</button><button id="mbtn" title="Module menu (M)">MODULES · M</button><button id="nbtn" title="Presenter notes (N)">NOTES · N</button></div></footer>
</div>
<script>{JS}</script></body></html>'''
    open(out, 'w').write(doc)
    print(f'{total} slides, {len(doc) // 1024} KB → {out}')
    for w in WARN:
        print('WARN', w)


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'deck.html')

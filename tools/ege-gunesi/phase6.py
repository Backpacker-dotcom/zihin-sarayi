#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 6: hareket vitrinindeki mikro-animasyonların gerçek olaylara bağlanması.
Kaynak: <BASE>:index.html (Aşama 5 çıktısı) -> zs/index.html"""
import subprocess, sys, re

ZS = '/home/claude/zs'; B = '/home/claude/build'
BASE = sys.argv[1] if len(sys.argv) > 1 else 'p5'
out = subprocess.check_output(['git', '-C', ZS, 'show', BASE + ':index.html']).decode('utf-8')

def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:90], n)
    out = out.replace(old, new)

rep('</style></head>', open(B + '/layer6.css').read() + '</style></head>')

# ---------- FX çekirdeği (confetti'nin yerine, aynı adla) ----------
FX = r"""/* ===== EGE GÜNEŞİ · Aşama 6: hareket çekirdeği ===== */
const fxReduced=()=>{try{return !!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)}catch(e){return false}};
function fxHaptic(p){if(fxReduced())return;try{navigator.vibrate&&navigator.vibrate(p||12)}catch(e){}}
const FX={arm:null,at:0,q:[],busy:false,xp:0,xpT:null,sk:null,skKey:null};
function fxArm(k){FX.arm=k;FX.at=Date.now()}
function fxTake(){const k=FX.arm&&Date.now()-FX.at<500?FX.arm:null;FX.arm=null;return k}
function fxAnswer(root){const bad=root.querySelector('.opt.bad,.verdict.bad,.gfb.bad'),good=root.querySelector('.opt.good,.verdict.good,.gfb.good');
  if(bad){fxHaptic(10);root.querySelectorAll('.opt.bad,.verdict.bad,.gfb.bad').forEach(e=>e.classList.add('fx-sway'));return}
  if(!good)return;fxHaptic([12,24,14]);root.querySelectorAll('.opt.good,.verdict.good,.gfb.good,.combo').forEach(e=>e.classList.add('fx-pop'));
  const o=root.querySelector('.opt.good');if(o&&!o.querySelector('.fx-check'))o.insertAdjacentHTML('beforeend','<svg class="fx-check" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" pathLength="1"/></svg>');
  if(fxReduced())return;const r=good.getBoundingClientRect(),c=document.createElement('div'),C=['var(--color-gold)','var(--color-olive)','var(--color-primary)','var(--color-aegean)'];
  c.className='fx-sparks';c.setAttribute('aria-hidden','true');c.style.left=(o?r.right-25:r.left+22)+'px';c.style.top=(r.top+r.height/2)+'px';
  for(let i=0;i<8;i++){const a=i/8*Math.PI*2,d=20+rnd(14),e=document.createElement('i');e.style.setProperty('--tx',Math.round(Math.cos(a)*d)+'px');e.style.setProperty('--ty',Math.round(Math.sin(a)*d)+'px');e.style.background=C[i%4];e.style.animationDelay=(i%3*30)+'ms';c.appendChild(e)}
  document.body.appendChild(c);setTimeout(()=>c.remove(),800)}
function fxXp(n){if(!(n>0))return;FX.xp+=n;clearTimeout(FX.xpT);FX.xpT=setTimeout(()=>{const v=FX.xp;FX.xp=0;if(fxReduced()||!document.body)return;
  const e=document.createElement('div');e.className='fx-xp';e.setAttribute('aria-hidden','true');e.textContent='+'+v+' XP';document.body.appendChild(e);setTimeout(()=>e.remove(),1150)},90)}
function fxCelebrate(o){FX.q.push(o);if(!FX.busy)fxNext()}
function fxNext(){const o=FX.q.shift();if(!o){FX.busy=false;return}FX.busy=true;
  const star='<i class="fx-star"><svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.3 6.9.8-5.1 4.7 1.4 6.8L12 17.2 5.9 20.6l1.4-6.8L2.2 9.1l6.9-.8z"/></svg></i>';
  const art=o.k=='badge'?`<span class="fx-art fx-medal"><i class="fx-disc">${esc(o.e)}</i>${star+star+star}</span>`:o.k=='level'?`<i class="fx-sun"></i><span class="fx-art"><span class="fx-crest">${ico('crown')}</span></span>`:`<span class="fx-art"><span class="fx-flame">${ico('flame')}</span></span>`;
  const txt=o.k=='badge'?`<small>${o.leg?'Efsane rozet':'Yeni rozet'}</small><b>${esc(o.t)}</b>${o.more?`<span>ve ${o.more} rozet daha</span>`:''}`:o.k=='level'?`<small>Yeni unvan</small><b>${esc(o.t)}</b><span>Emeğinin karşılığı.</span>`:`<small>Gün serisi</small><b><span class="fx-digit-wrap"><span class="fx-digit">${o.n}</span></span> gün üst üste</b><span>Bugün de buradasın.</span>`;
  const e=document.createElement('div');e.className='fx-cele fx-cele--'+o.k+(o.leg?' is-legend':'');e.setAttribute('role','status');e.innerHTML=art+`<span class="fx-cele-t">${txt}</span>`;
  document.body.appendChild(e);fxHaptic(o.k=='level'?[15,25,15]:o.k=='badge'?[12,22,16]:14);
  setTimeout(()=>{e.classList.add('out');setTimeout(()=>{e.remove();fxNext()},280)},o.k=='level'?4200:3200)}
function fxStreakCheck(){const n=streak();if(FX.sk==null||FX.skKey!==KEY){FX.sk=n;FX.skKey=KEY;return}
  if(n==FX.sk+1&&S.log[today()]&&n>=2)fxCelebrate({k:'streak',n});FX.sk=n}
document.addEventListener('toggle',e=>{try{const d=e.target;if(d&&d.tagName=='DETAILS'&&d.open)d.classList.add('fx-open')}catch(x){}},true);
function confetti(){if(fxReduced())return;const c=document.createElement('div');c.className='conf';c.setAttribute('aria-hidden','true');const C=['var(--color-primary)','var(--color-gold)','var(--color-olive)','var(--color-aegean)','var(--color-gold-soft)'];
  for(let i=0;i<34;i++){const e=document.createElement('i'),z=6+rnd(7);e.style.left=rnd(100)+'%';e.style.animationDelay=(rnd(60)/100)+'s';e.style.width=z+'px';e.style.height=(i%3?Math.round(z*1.6):z)+'px';e.style.background=C[i%C.length];if(i%3==2)e.style.borderRadius='50%';c.appendChild(e)}
  document.body.appendChild(c);setTimeout(()=>c.remove(),3200)}
"""
m = re.search(r"function confetti\(\)\{const c=document\.createElement\('div'\);c\.className='conf';.*?setTimeout\(\(\)=>c\.remove\(\),3200\)\}\n", out, re.S)
assert m and len(m.group(0)) < 600, 'confetti'
out = out[:m.start()] + FX + out[m.end():]

# ---------- render(): bayrakları uygula ----------
rep("""if(tb)app.className+=' hasteam';app.innerHTML=`<main>${tb?teamBtn(false):''}${v}</main>`+(nav?navHtml():'');""",
    """if(tb)app.className+=' hasteam';const fx=fxTake();document.body.classList.toggle('fx-nav',fx=='nav');app.innerHTML=`<main>${tb?teamBtn(false):''}${v}</main>`+(nav?navHtml():'');if(fx=='ans')try{fxAnswer(app)}catch(e){}""")

# ---------- olay kancaları ----------
rep("""function go(t){V.tm=null;""", """function go(t){fxArm('nav');V.tm=null;""")
for name in ['lAns', 'gmPick', 'reveal', 'stAns', 'mvAns', 'flAns', 'flTrap', 'pzMc', 'pickAf']:
    mm = re.findall(r'function ' + name + r'\(([^)]*)\)\{', out)
    assert len(mm) == 1, (name, mm)
    out = re.sub(r'(function ' + name + r'\([^)]*\)\{)', r"\1fxArm('ans');", out, count=1)
rep("""S.xp=(S.xp||0)+n;const d=today();S.xd[d]=(S.xd[d]||0)+n;save()}""",
    """S.xp=(S.xp||0)+n;const d=today();S.xd[d]=(S.xd[d]||0)+n;save();try{fxXp(n)}catch(e){}}""")
rep("""function checkBadges(){S.bdg=S.bdg||{};""", """function checkBadges(){try{fxStreakCheck()}catch(e){}S.bdg=S.bdg||{};""")
rep("""if(nw.length){toast((nw.some(b=>b[5])?'🐉 EFSANE ROZET! ':'Yeni rozet: ')+nw.map(b=>b[1]+' '+b[2]).join(', '));confetti();if(nw.some(b=>b[5]))setTimeout(confetti,900)}
  if(lvUp)setTimeout(()=>{toast('🎊 Yeni unvanın: '+LEVELS[L][1]);confetti()},nw.length?1800:0);""",
    """if(nw.length){nw.slice(0,3).forEach((b,i)=>fxCelebrate({k:'badge',e:b[1],t:b[2],leg:!!b[5],more:i==2&&nw.length>3?nw.length-3:0}));confetti();if(nw.some(b=>b[5]))setTimeout(confetti,900)}
  if(lvUp){fxCelebrate({k:'level',t:LEVELS[L][1]});setTimeout(confetti,nw.length?1800:0)}""")
rep("""try{window.solisSplash&&solisSplash.ready()}catch(e){}""", """try{fxStreakCheck()}catch(e){}
try{window.solisSplash&&solisSplash.ready()}catch(e){}""")
# alt menü: dokunuşta hafif titreşim
rep("""onclick="go('${t[0]}')"${V.tab==t[0]?' aria-current="page"':''}>""", """onclick="fxHaptic(10);go('${t[0]}')"${V.tab==t[0]?' aria-current="page"':''}>""")

# ---------- ders: seri alevi ve bitiş kutlaması ----------
rep("""<span>${l.combo>=3?'🔥 '+l.combo:''}</span></div>`;""", """<span class="combo">${l.combo>=3?ico('flame','sm')+' '+l.combo:''}</span></div>`;""")
rep("""${l.ok?l.praise+(l.combo>=3?` 🔥 ${l.combo}'lü seri`:''):""", """${l.ok?l.praise+(l.combo>=3?` · ${l.combo}'lü seri`:''):""")
rep("""return top+`<div class="card center"><div class="big">${l.score}/${l.n0}</div><h3>${l.score==l.n0?'Kusursuz! 🏆':l.score>=l.n0*.7?'Ders tamamlandı 🎉':'Bitti; bir kez daha okumaya değer'}</h3>""",
    """return top+`<div class="card center lesson-done"><div class="done-pamuk pamuk-hop">${pamuk(l.score>=l.n0*.7?'celebrate':'welcome',104)}</div><div class="big">${l.score}/${l.n0}</div><h3>${l.score==l.n0?'Kusursuz!':l.score>=l.n0*.7?'Ders tamamlandı':'Bitti; bir kez daha okumaya değer'}</h3>""")

# alev ikonu: 24'lük setteki çizim küçük boyda okunmuyor; uygulamanın özgün alev çizimi kullanılır
rep("""M12 2c.5 3.5-2 5.5-2 8.5a4 4 0 0 0 8 0c0-3-2-5-2-8.5 3 2 5 5.5 5 9a9 9 0 1 1-18 0c0-4 3-7.5 9-9z""",
    """M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z""")

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('ok bytes', len(out))

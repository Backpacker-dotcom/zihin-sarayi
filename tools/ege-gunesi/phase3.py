#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 3: Bugün ekranı, ders haritası (yıldızlı), ders adımı.
Kaynak: <BASE>:index.html (Aşama 2 çıktısı) -> zs/index.html"""
import re, subprocess, sys

ZS = '/home/claude/zs'; B = '/home/claude/build'
BASE = sys.argv[1] if len(sys.argv) > 1 else 'p2'
out = subprocess.check_output(['git', '-C', ZS, 'show', BASE + ':index.html']).decode('utf-8')

def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:90], n)
    out = out.replace(old, new)

def replace_fn(name, new_src):
    """function name(...) ... bir sonraki '\nfunction ' ya da '\n/*' başlangıcına kadar olan gövdeyi değiştirir."""
    global out
    i = out.index('function ' + name + '(')
    ends = [x for x in (out.find('\nfunction ', i + 10), out.find('\n/* ', i + 10), out.find('\nconst ', i + 10)) if x > 0]
    j = min(ends)
    out = out[:i] + new_src.rstrip('\n') + '\n' + out[j:]

rep('</style></head>', open(B + '/layer3.css').read() + '</style></head>')

# ---------- Bugün ----------
replace_fn('vToday0', r"""function vToday0(){
  const due=dueList().length,left=Math.max(0,S.n-newToday()),nn=nextNew(left).length,k=known(),gi=nextG(),li=LESSONS.findIndex(x=>!(x.id in S.ls)),L=lvl(),tx=S.xd[today()]||0,dnL=Object.keys(S.ls||{}).length;
  const ringOff=(201*(1-Math.min(1,tx/50))).toFixed(1),hr=new Date().getHours();
  const pose=tx>=50?'celebrate':(hr>=23||hr<5)?'sleep':'welcome',hello=hr>=5&&hr<11?'Günaydın!':hr>=11&&hr<18?'Hoş geldin!':'İyi akşamlar!';
  const pmsg=tx>=50?'Bugünkü 50 XP hedefi tamam. Emeğine sağlık!':due?`${hello} ${due} kart tekrar bekliyor; önce onları bitirelim mi?`:li>=0?`${hello} Sıradaki dersin hazır: ${LESSONS[li].t}.`:`${hello} Bugün kısa bir tekrar bile yeter.`;
  const nextCard=li>=0
    ?`<div class="card next-lesson-card"><div class="nl-top"><span class="badge badge--primary">${LGN(LESSONS[li])}</span><span class="badge badge--soft">Sıradaki ders</span></div><div><h3>${esc(LESSONS[li].t)}</h3><p>${esc(LESSONS[li].can||LESSONS[li].s||'')}</p></div><button class="btn" onclick="openL(${li})">Derse başla ${ico('arrow','sm')}</button></div>`
    :(gi>=0?`<div class="card next-lesson-card"><div class="nl-top"><span class="badge badge--primary">${GRAM[gi].l}</span><span class="badge badge--soft">Özet kart</span></div><div><h3>${esc(GRAM[gi].t)}</h3><p>Kalıbı dinle, cümleyi kur ve pekiştir.</p></div><button class="btn" onclick="openG(${gi})">Karta geç ${ico('arrow','sm')}</button></div>`:'');
  return `${storeWarn()}
  <div class="card hero-level"><div class="hero-level-top"><div class="hero-l"><span class="badge badge--gold">${ico('spark','sm')} Seviye ${L.i+1}</span><h2 class="hero-title">${esc(L.name)}</h2><p class="hero-xp"><b>${(S.xp||0).toLocaleString('tr-TR')} XP</b> · ${L.next?L.left.toLocaleString('tr-TR')+' XP kaldı':'Zirvedesin'}</p>${L.next?`<p class="hero-next">Sonraki unvan: ${esc(L.next)}</p>`:''}<div class="prog"><i style="width:${L.pct}%"></i></div></div>
  <div class="xp-ring-wrap" title="Bugünkü hedef: 50 XP" role="img" aria-label="Bugün ${tx} XP, hedef 50 XP"><svg class="xp-ring-svg" viewBox="0 0 78 78"><circle class="xp-ring-track" cx="39" cy="39" r="32"/><circle class="xp-ring-fill${tx>=50?' full':''}" cx="39" cy="39" r="32" stroke-dasharray="201" stroke-dashoffset="${ringOff}"/></svg><div class="xp-ring-text"><b>${tx}</b><span>/ 50 XP</span></div></div></div>
  <div class="pamuk-strip"><button class="pamuk-tap" onclick="pamukTap(this)" aria-label="Pamuk'a dokun">${pamuk(pose,58)}</button><div class="pamuk-txt"><small>Pamuk · Otel kedisi</small><p id="pamukMsg">${esc(pmsg)}</p></div></div></div>
  <div class="kpigrid"><div class="kpi"><div class="kpi-i g">${ico('flame','sm')}</div><b>${streak()}</b><span>gün seri</span></div><div class="kpi"><div class="kpi-i t">${ico('cards','sm')}</div><b>${k}</b><span>bilinen kelime</span></div><div class="kpi"><div class="kpi-i e">${ico('book','sm')}</div><b>${dnL}/${LESSONS.length}</b><span>biten ders</span></div></div>
  <div class="sec-h"><h2>Bugünün rotası</h2><span>Süre baskısı yok</span></div>${nextCard}
  <div class="duo-grid">
    <button class="card qtask" onclick="${due?'startReview()':"go('palace')"}"><span class="badge ${due?'badge--olive':'badge--success'}">${due?due+' kart bekliyor':'Tamamlandı'}</span><b>Kelime tekrarı</b><span>${due?'Unutmadan hızlıca pekiştir':'Bugünkü tekrarlar tamam'}</span></button>
    <button class="card qtask" onclick="${nn?'startNew()':"go('palace')"}"><span class="badge ${nn?'badge--aegean':'badge--success'}">${nn?nn+' yeni kart':'Tamamlandı'}</span><b>Yeni kelimeler</b><span>${nn?'Bugünün yeni kartları hazır':'Günlük yeni kartlar tamam'}</span></button>
  </div>
  <button class="card qtask qtask-wide" onclick="go('otel')"><div class="qt-top"><span class="badge badge--aegean">Otel İngilizcesi</span>${ico('arrow','sm')}</div><b>Departmanlara göre iş cümleleri</b><span>Dinle, sesli tekrar et</span></button>`}
const PAMUK_LINES=['Acele yok. Bugün tek bir cümle bile yeter.','Her cümleyi sesli tekrar et; kulağın da öğrensin.','Takıldığın yerde dur, bir kez daha dinle. Mırr.','Misafire ilk söz: “Welcome!” Gerisi gelir.','Dün öğrendiğini bugün bir kez kullan, kalıcı olur.'];
let _pamukLine=-1;
function pamukTap(b){try{if(navigator.vibrate&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))navigator.vibrate(12)}catch(e){}
  _pamukLine=(_pamukLine+1)%PAMUK_LINES.length;const m=document.getElementById('pamukMsg');if(m)m.textContent=PAMUK_LINES[_pamukLine];
  b.classList.remove('is-bouncing');void b.offsetWidth;b.classList.add('is-bouncing')}
""")

# ---------- Dersler: harita ----------
replace_fn('vCourse', r"""function examBest(L){const b=S.exb||{};let m=null;['','-1','-2','-3','-4'].forEach(x=>{const p=b['u-'+L.id+x];if(p!=null&&(m==null||p>m))m=p});return m}
function lessonStars(L){const m=examBest(L);return m==null?0:m>=85?3:m>=60?2:1}
function vCourse(lv){const LS=LESSONS.map((L,i)=>[L,i]).filter(([L])=>L.l==lv),M=MODS[lv]||[[LGN({l:lv}),'']],nx=LS.find(([L])=>!(L.id in S.ls));let h='';
  const OFF=[-44,42,-36,38],num=L=>LS.findIndex(x=>x[0]===L)+1;
  M.forEach((m,mi)=>{const ls=LS.filter(([L])=>(L.m||0)==mi);if(!ls.length)return;const d=ls.filter(([L])=>L.id in S.ls).length,act=d>0||!!(nx&&ls.some(([L])=>L===nx[0]));
    h+=`<div class="module-block"><div class="module-banner${act?'':' module-banner--upcoming'}"><div><b>Modül ${mi+1} · ${esc(m[0])}</b><span>${esc(m[1])}</span></div><em class="badge">${d}/${ls.length}</em></div><div class="map-canvas"><svg class="map-svg-bg" aria-hidden="true"></svg>`+
    ls.map(([L,i],k)=>{const s=L.id in S.ls?'done':(nx&&nx[0]===L)?'current':'open',sv=(S.lst||{})[L.id],eb=examBest(L),stars=s=='done'?lessonStars(L):0,off=OFF[k%4];
      const meta=s=='done'?`Alıştırma ${S.ls[L.id]}${eb!=null?' · Sınav %'+eb:''}`:sv!=null?`Adım ${sv+1}'de kaldın`:s=='current'?'Sıradaki ders':'';
      return `<div class="map-node-row"><div class="map-node-wrap" style="--offset:${off}px">${s=='current'?'<span class="map-start-tag">BAŞLA</span>':''}<button class="map-node map-node--${s}" onclick="openL(${i})" aria-label="${esc(L.t)}${s=='done'?', tamamlandı':s=='current'?', sıradaki ders':''}">${s=='done'?ico('check'):s=='current'?ico('play'):`<b>${num(L)}</b>`}</button>${s=='done'?`<div class="map-stars" role="img" aria-label="${stars} yıldız">${[0,1,2].map(n=>`<i class="${n<stars?'on':''}">★</i>`).join('')}</div>`:''}<span class="map-label">${esc(L.t)}</span>${meta?`<small class="map-meta">${meta}</small>`:''}${s=='current'?`<div class="map-pamuk-side${off>0?' left':''}">${pamuk('welcome',64)}</div>`:''}</div></div>`}).join('')+`</div></div>`});
  return h}
function mapDraw(){document.querySelectorAll('.map-canvas').forEach(c=>{const svg=c.querySelector('.map-svg-bg'),ns=[...c.querySelectorAll('.map-node')];if(!svg)return;const R=c.getBoundingClientRect();if(!R.width||ns.length<2){svg.innerHTML='';return}
  svg.setAttribute('width',R.width);svg.setAttribute('height',R.height);svg.setAttribute('viewBox',`0 0 ${R.width} ${R.height}`);
  const P=ns.map(n=>{const r=n.getBoundingClientRect();return [r.left-R.left+r.width/2,r.top-R.top+r.height/2,n.classList.contains('map-node--done')]});let d='';
  for(let k=0;k<P.length-1;k++){const [x1,y1,on]=P[k],[x2,y2]=P[k+1],dy=(y2-y1)*.55;d+=`<path class="${on?'on':''}" d="M${x1.toFixed(1)} ${y1.toFixed(1)} C ${x1.toFixed(1)} ${(y1+dy).toFixed(1)}, ${x2.toFixed(1)} ${(y2-dy).toFixed(1)}, ${x2.toFixed(1)} ${y2.toFixed(1)}"/>`}
  svg.innerHTML=d})}
let _mapT=0;window.addEventListener('resize',()=>{clearTimeout(_mapT);_mapT=setTimeout(()=>{try{mapDraw()}catch(e){}},120)});
""")

# render(): harita çizimi ve odak koşulu
rep("document.body.classList.toggle('focus',!!(nav&&V.ls));enFix(app);",
    "document.body.classList.toggle('focus',!!(nav&&V.ls&&(V.ls.st>=0||V.ls.qi>=0||V.ls.full)));enFix(app);try{mapDraw()}catch(e){}")

# ---------- Ders adımı ----------
rep("""const top=`<div class="bar"><button class="back" onclick="flGo(-1)">‹</button><div class="fdots">${dots}</div><span class="fcnt">${l.st+1}/${N+1}</span></div><div class="ftag">${FL_ICON[s.k]} ${esc(s.t)}</div>${""",
    """const top=`<div class="bar"><button class="back icn" onclick="flGo(-1)" aria-label="Ders girişine dön">${ico('back')}</button><div class="progress-bar-wrap" role="progressbar" aria-valuemin="0" aria-valuemax="${N+1}" aria-valuenow="${l.st+1}"><i class="progress-bar-fill" style="width:${Math.round(100*(l.st+1)/(N+1))}%"></i></div><span class="fcnt">${l.st+1}/${N+1}</span></div><div class="ftag-row"><div class="ftag">${FL_ICON[s.k]} ${esc(s.t)}</div><span class="badge badge--primary">${LGN(L)} · ${esc(L.t)}</span></div>${""")
rep("""<p class="note">Bir saniye dur ve bu görüntüyü gözünün önüne getir. Hayal ettiğin şey ne kadar canlıysa o kadar kalıcı olur.</p>`;""",
    """<div class="pamuk-hint">${pamuk('think',56)}<p>Bir saniye dur ve bu görüntüyü gözünün önüne getir. Hayal ettiğin şey ne kadar canlıysa o kadar kalıcı olur.</p></div>`;""")
rep("""return top+`<div class="card fcard">${body}</div><div class="fnav"><button class="btn ghost" onclick="flGo(${l.st-1})">‹ Geri</button>${last?`<button class="btn" onclick="lStart()">Alıştırmaya geç →</button>`:`<button class="btn" onclick="flGo(${l.st+1})">Devam →</button>`}</div>`}""",
    """return top+`<div class="card fcard fk-${s.k}">${body}</div><div class="fnav focus-footer"><div class="focus-footer-inner"><button class="btn ghost" onclick="flGo(${l.st-1})">${ico('back','sm')} Geri</button>${last?`<button class="btn" onclick="lStart()">Alıştırmaya geç ${ico('arrow','sm')}</button>`:`<button class="btn" onclick="flGo(${l.st+1})">Devam ${ico('arrow','sm')}</button>`}</div></div>`}""")

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('ok bytes', len(out))

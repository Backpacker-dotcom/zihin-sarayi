#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 4: sınav sorusu ve sınav sonucu ekranları.
Kaynak: <BASE>:index.html (Aşama 3 çıktısı) -> zs/index.html"""
import subprocess, sys

ZS = '/home/claude/zs'; B = '/home/claude/build'
BASE = sys.argv[1] if len(sys.argv) > 1 else 'p3'
out = subprocess.check_output(['git', '-C', ZS, 'show', BASE + ':index.html']).decode('utf-8')

def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:90], n)
    out = out.replace(old, new)

rep('</style></head>', open(B + '/layer4.css').read() + '</style></head>')

# Pamuk: gece yarısından sonra "İyi geceler"
rep("hello=hr>=5&&hr<11?'Günaydın!':hr>=11&&hr<18?'Hoş geldin!':'İyi akşamlar!';",
    "hello=hr>=5&&hr<11?'Günaydın!':hr>=11&&hr<18?'Hoş geldin!':hr>=18&&hr<23?'İyi akşamlar!':'İyi geceler!';")

# render(): sınav sırasında alt çubuk için gövde sınıfı
rep("enFix(app);try{mapDraw()}catch(e){}",
    "document.body.classList.toggle('exam',!gate&&V.tab=='sinav'&&!!V.ex&&!V.ex.done&&!V.ex.confirm);enFix(app);try{mapDraw()}catch(e){}")

# ---------- sonuç bekleniyor (ekip) ----------
rep("""<div class="card center wait"><div class="big">📨</div><h3>Sınavın teslim edildi!</h3>""",
    """<div class="card center wait"><div class="wait-pamuk">${pamuk('welcome',92)}</div><h3>Sınavın teslim edildi!</h3>""")

# ---------- sonuç ----------
rep("""  if(X.done){const R=X.done;
    return `<div class="bar"><button class="back" onclick="V.ex=null;render()">‹ Sınavlar</button><span class="grow">${esc(R.t)}</span></div>
    <div class="card center">${R.p!=null?`<div class="big">%${R.p}</div><h3>${R.c}/${R.n} doğru</h3>`:'<div class="big">✍</div>'}
    ${R.open?`<p>${R.open} yazılı cevabın öğretmenin tarafından değerlendirilecek.</p>`:''}
    <p class="note">${X.sent?'Sonuç öğretmenine gönderildi.':'Sonuç bu cihazda kaydedildi.'}</p></div>
    <h2>Cevapların</h2>${R.items.map((it,i)=>`<div class="rv ${it.ok===true?'good':it.ok===false?'bad':''}"><small>${i+1}. ${esc(it.q)}</small><b>${it.ok===true?'✓':it.ok===false?'✗':'✍'} ${esc(it.g||'— boş —')}</b>${it.ok===false?`<span>Doğrusu: ${esc(it.s)}</span>`:it.ty?`<span>Küçük yazım hatası, doğru sayıldı. Doğru yazılışı: ${esc(it.s)}</span>`:''}</div>`).join('')}
    ${X.karne?`<button class="btn kbtn" onclick="openKarne('${T.uid||''}','${X.karne}')">🎓 Karnen çıktı! Hemen gör</button>`:''}<button class="btn ${X.karne?'ghost':''}" onclick="V.ex=null;render()">Sınavlara dön</button>`}""",
    """  if(X.done){const R=X.done,cTy=R.items.filter(it=>it.ok===true&&it.ty).length,cOk=R.items.filter(it=>it.ok===true).length-cTy,cNo=R.items.filter(it=>it.ok===false).length,cOp=R.items.length-cOk-cTy-cNo,RC=2*Math.PI*42;
    const head=R.p==null?'Cevapların teslim edildi':R.p>=85?'Harika iş çıkardın!':R.p>=60?'İyi gidiyorsun!':'Bir tur daha, oturacak.';
    return `<div class="bar"><button class="back" onclick="V.ex=null;render()">‹ Sınavlar</button><span class="grow">${esc(R.t)}</span></div>
    <div class="card result-hero">${pamuk(R.p==null||R.p>=60?'celebrate':'think',84)}<h3>${head}</h3>
    ${R.p!=null?`<div class="result-ring" role="img" aria-label="Yüzde ${R.p}"><svg viewBox="0 0 100 100"><circle class="rr-track" cx="50" cy="50" r="42"/><circle class="rr-fill" cx="50" cy="50" r="42" stroke-dasharray="${RC.toFixed(1)}" stroke-dashoffset="${(RC*(1-R.p/100)).toFixed(1)}"/></svg><b>%${R.p}</b></div><p class="result-sub">${R.c}/${R.n} doğru</p>`:''}
    <div class="result-stats"><div class="rs ok"><b>${cOk}</b><span>Doğru</span></div>${cTy?`<div class="rs ty"><b>${cTy}</b><span>Küçük hata<br>(doğru sayıldı)</span></div>`:''}<div class="rs no"><b>${cNo}</b><span>Yanlış</span></div>${cOp?`<div class="rs op"><b>${cOp}</b><span>Yazılı</span></div>`:''}</div>
    ${R.open?`<p class="note">${R.open} yazılı cevabın öğretmenin tarafından değerlendirilecek.</p>`:''}
    <p class="note">${X.sent?'Sonuç öğretmenine gönderildi.':'Sonuç bu cihazda kaydedildi.'}</p></div>
    <h2>Soru detayları (${R.items.length} soru)</h2>${R.items.map((it,i)=>`<div class="rv ${it.ok===true?(it.ty?'ty':'good'):it.ok===false?'bad':'open'}"><i class="rvi">${ico(it.ok===true?'check':it.ok===false?'x':'msg','sm')}</i><small>${i+1}. ${esc(it.q)}</small><b>${esc(it.g||'— boş —')}</b>${it.ok===false?`<span>Doğrusu: ${esc(it.s)}</span>`:it.ty?`<span>Küçük yazım hatası, doğru sayıldı. Doğru yazılışı: ${esc(it.s)}</span>`:''}</div>`).join('')}
    ${X.karne?`<button class="btn kbtn" onclick="openKarne('${T.uid||''}','${X.karne}')">🎓 Karnen çıktı! Hemen gör</button>`:''}<div class="result-actions"><button class="btn ${X.karne?'ghost':''}" onclick="V.ex=null;render()">Sınavlara dön</button><button class="btn ghost" onclick="go('today')">Bugün'e git</button></div>`}""")

# ---------- soru ekranı ----------
rep("""if(q.k=='mc')body=Q+q.o.map((o,k)=>`<button class="opt ${a===k?'sel':''}" onclick="exAns(${k});render()">${esc(o)}</button>`).join('');
  else if(q.k=='ord'){const o=exOrd()""",
    """if(q.k=='mc')body=Q+q.o.map((o,k)=>`<button class="opt has-l ${a===k?'sel':''}" onclick="exAns(${k});render()" aria-pressed="${a===k}"><i class="optl">${'ABCDEFGH'[k]||k+1}</i><span>${esc(o)}</span></button>`).join('');
  else if(q.k=='ord'){const o=exOrd()""")
rep("""  return `<div class="bar"><button class="back" onclick="exQuit(this)">‹ Çık</button><span class="grow">${esc(X.t)}</span><span>${X.i+1}/${n}</span></div>
  <div class="dots">${dots}</div><div class="card"><span class="tag">${lab}</span>${body}</div>
  <div class="two">${X.i>0?`<button class="btn ghost" onclick="exGo(-1)">‹ Önceki</button>`:'<span></span>'}${X.i<n-1?`<button class="btn" onclick="exGo(1)">Sonraki ›</button>`:`<button class="btn" onclick="V.ex.confirm=true;render()">Bitir</button>`}</div>
  <p class="note center">Süre yok. Cevaplarını istediğin kadar değiştirebilirsin; doğru cevaplar sınav bitince görünür.</p>`}""",
    """  const phint=hint&&(q.k=='tr'||q.k=='gap')?`<div class="pamuk-hint">${pamuk('think',52)}<p>${q.k=='tr'?'Parantezdekiler yardımcı kelimeler; cümleyi onlarla kur.':'Parantezdeki ipucu doğru kelimeyi bulmana yardım eder.'}</p></div>`:'';
  return `<div class="bar exbar"><button class="back" onclick="exQuit(this)">‹ Çık</button><span class="grow extitle">${esc(X.t)}</span><span class="badge badge--primary">${X.i+1}/${n}</span></div>
  <div class="calm-band">${ico('sun')}<span>Süre yok. Cevaplarını istediğin kadar değiştirebilirsin; doğru cevaplar sınav bitince görünür.</span></div>
  <div class="dots" role="group" aria-label="Sorular">${dots}</div><div class="card qcardx"><span class="badge badge--aegean">${lab}</span>${body}${phint}</div>
  <div class="fnav focus-footer exfoot"><div class="focus-footer-inner"><button class="btn ghost" ${X.i>0?'':'disabled'} onclick="exGo(-1)">${ico('back','sm')} Önceki</button>${X.i<n-1?`<button class="btn" onclick="exGo(1)">Sonraki ${ico('arrow','sm')}</button>`:`<button class="btn" onclick="V.ex.confirm=true;render()">Bitir</button>`}</div></div>`}""")

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('ok bytes', len(out))

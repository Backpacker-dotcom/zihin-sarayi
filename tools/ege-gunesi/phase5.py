#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 5: Otel İngilizcesi, Kelime kartları, Yarış, Bulmaca.
Kaynak: <BASE>:index.html (Aşama 4 çıktısı) -> zs/index.html"""
import subprocess, sys

ZS = '/home/claude/zs'; B = '/home/claude/build'
BASE = sys.argv[1] if len(sys.argv) > 1 else 'p4'
out = subprocess.check_output(['git', '-C', ZS, 'show', BASE + ':index.html']).decode('utf-8')

def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:90], n)
    out = out.replace(old, new)

rep('</style></head>', open(B + '/layer5.css').read() + '</style></head>')

# ---------- Otel ----------
rep("""function hRows(src){return `<div class="xs">${""", """function hRows(src){return `<div class="xs hx">${""")
rep("""<div class="hsearch"><input id="f-hq" placeholder="🔍 Cümle ara: ör. check-out, havlu, fatura…\"""",
    """<div class="hsearch"><i class="hs-ic">${ico('search')}</i><input id="f-hq" placeholder="Cümle ara: ör. check-out, havlu, fatura…\"""")
rep("""<p class="note">${R.length} sonuç${R.length>60?' (ilk 60)':''}</p><div class="xs">""",
    """<p class="note">${R.length} sonuç${R.length>60?' (ilk 60)':''}</p><div class="xs hx">""")
rep("""<button class="btn sm ghost" onclick="startExam('hd-${j}')">📝 Departman sınavı</button>""",
    """<button class="btn sm ghost" onclick="startExam('hd-${j}')">${ico('exam','sm')} Departman sınavı</button>""")
rep("""    secs.map(i=>{const H=HOTEL[i],[ns,nx,nw]=hCount(H);return `<button class="row" onclick="V.ot=${i};V.otab=${ns?0:2};render();window.scrollTo(0,0)"><div class="num">${H.i}</div><div class="sb"><b>${esc(H.t)}${nx?' <i class="pro">PRO</i>':''}</b><span>${ns?ns+' temel':''}${ns&&nx?' · ':''}${nx?nx+' profesyonel':''} · ${nw} kelime</span></div></button>`}).join('')});""",
    """    '<div class="hsgrid">'+secs.map(i=>{const H=HOTEL[i],[ns,nx,nw]=hCount(H);return `<button class="card hsec" onclick="V.ot=${i};V.otab=${ns?0:2};render();window.scrollTo(0,0)"><div class="hsec-top"><span class="badge badge--soft">${H.i} ${esc(d[1])}</span>${nx?'<span class="badge badge--pro">PRO</span>':''}</div><b>${esc(H.t)}</b><span>${ns?ns+' temel':''}${ns&&nx?' · ':''}${nx?nx+' profesyonel':''} · ${nw} kelime</span></button>`}).join('')+'</div>'});""")

# ---------- Kelime kartları ----------
rep("""<button class="btn ghost" onclick="startMatch([${learned.slice(-40)}])">🧩 Eşleştirme oyunu</button>""",
    """<button class="btn ghost" onclick="startMatch([${learned.slice(-40)}])">${ico('puzzle','sm')} Eşleştirme oyunu</button>""")
rep("""return top+`<div class="card center"><div class="big">🎉</div><h3>Kartlar bitti</h3>""",
    """return top+`<div class="card center"><div class="done-pamuk">${pamuk('celebrate',96)}</div><h3>Kartlar bitti</h3>""")
rep("""${h?`<div class="fh">💡 ${esc(h)}</div>`:''}${c&&c.m?`<div class="fh">📝 ${esc(c.m)}</div>`:''}`;""",
    """${h?`<div class="fh fh-pamuk">${pamuk('think',40)}<span>${esc(h)}</span></div>`:''}${c&&c.m?`<div class="fh">${esc(c.m)}</div>`:''}`;""")
rep("""const tag=isNew?'🆕 Yeni kelime':d=='listen'?'🎧 Dinleme kartı':d=='tr'?'🔁 Ters kart':'🃏 Tekrar kartı';""",
    """const tag=isNew?'Yeni kelime':d=='listen'?'Dinleme kartı':d=='tr'?'Ters kart':'Tekrar kartı';""")
rep("""<b>😕 Bilmedim</b>""", """<b>Bilmedim</b>""")
rep("""<b>🙂 Zorlandım</b>""", """<b>Zorlandım</b>""")
rep("""<b>😎 Bildim</b>""", """<b>Bildim</b>""")
rep("""return top+`<p class="note center">${esc(s.t)} · ${tag} · ${w.l}</p>""",
    """return top+`<div class="fc-meta"><span class="badge badge--aegean">${esc(s.t)}${s.t.includes(w.l)?'':' · '+w.l}</span><span class="badge badge--soft">${tag}</span></div>""")

# ---------- Yarış ----------
rep("""<h1 class="pt">Yarış 🏆</h1>""", """<h1 class="pt">Yarış</h1>""")
rep("""h+=`<h2>📌 İlan panosu</h2>`""", """h+=`<h2 class="hic">${ico('bell')} İlan panosu</h2>`""")
rep("""<button class="card pzlink" onclick="go('bulmaca')"><i>🧩</i><div><b>Bulmacalar ve takım düelloları</b><span>Artık kendi sekmesinde: alt menüde 🧩 Bulmaca</span></div></button>""",
    """<button class="card pzlink" onclick="go('bulmaca')"><i>${ico('puzzle')}</i><div><b>Bulmacalar ve takım düelloları</b><span>Kendi sekmesinde: menüde Bulmaca</span></div></button>""")
rep("""h+=`<h2>🎯 Günün yarışması</h2><div class="card gcard"><p>Bugün herkes aynı 10 soruyu çözer. Tek hak, süre yok. Doğru başına 3 XP.</p>""",
    """h+=`<h2 class="hic">${ico('target')} Günün yarışması</h2><div class="card gcard gc-hero"><div class="gc-top"><p>Bugün herkes aynı 10 soruyu çözer. Tek hak, süre yok. Doğru başına 3 XP.</p>${pamuk('celebrate',64)}</div>""")
rep("""h+=`<h2>❤️ Üç Can</h2>""", """h+=`<h2 class="hic">${ico('heart')} Üç Can</h2>""")
rep("""h+=`<h2>🏆 Lig</h2><div class="seg"><button class="${V.lm=='wk'?'on':''}" onclick="V.lm='wk';render()">Bu hafta</button><button class="${V.lm=='all'?'on':''}" onclick="V.lm='all';render()">Tüm zamanlar</button></div>
    ${L.length?rankTable(L.""",
    """h+=`<h2 class="hic">${ico('trophy')} Lig</h2><div class="seg"><button class="${V.lm=='wk'?'on':''}" onclick="V.lm='wk';render()">Bu hafta</button><button class="${V.lm=='all'?'on':''}" onclick="V.lm='all';render()">Tüm zamanlar</button></div>
    ${L.length>=3?podium(L):''}${L.length?rankTable((L.length>=3?L.slice(3):L).""")
rep("""<h2>🤝 Ekip hedefi</h2>""", """<h2 class="hic">${ico('user')} Ekip hedefi</h2>""")
rep("""h+=`<h2>🪜 Unvan yolu</h2>""", """h+=`<h2 class="hic">${ico('crown')} Unvan yolu</h2>""")
rep("""h+=`<h2>🎖 Rozetlerim · ${nE}/${BADGES.length}</h2>""", """h+=`<h2 class="hic">${ico('star')} Rozetlerim · ${nE}/${BADGES.length}</h2>""")
rep("""<div class="bdgs">${BADGES.map(b=>{const has=S.bdg[b[0]],n=team?bdgHolders(b[0]):null;""",
    """<div class="chips bfilter">${[['','Tümü'],['on','Kazanılan'],['off','Kilitli'],['leg','Efsane']].map(([k,n])=>`<button class="chip ${(V.bf||'')==k?'on':''}" onclick="V.bf='${k}';render()">${n}</button>`).join('')}</div><div class="bdgs">${BADGES.filter(b=>{const has=S.bdg[b[0]];return V.bf=='on'?has:V.bf=='off'?!has:V.bf=='leg'?b[5]:true}).map(b=>{const has=S.bdg[b[0]],n=team?bdgHolders(b[0]):null;""")
rep("""function rankTable(L,cols){""",
    """function podium(L){const P=[L[1],L[0],L[2]],cls=['p2','p1','p3'],ini=n=>String(n||'?').trim().split(/\\s+/).map(w=>w[0]||'').slice(0,2).join('').toUpperCase();
  return `<div class="podium" role="list" aria-label="İlk üç">${P.map((x,i)=>`<div class="pod ${cls[i]}${x.id==T.uid?' me':''}" role="listitem">${i==1?`<i class="pod-crown">${ico('crown')}</i>`:''}<em class="pod-av" aria-hidden="true">${esc(ini(x.n))}</em><b>${esc(x.n)}</b><div class="pod-step"><strong>${x.rk}</strong><span>${x.v} XP</span></div></div>`).join('')}</div>`}
function rankTable(L,cols){""")

# ---------- Bulmaca ----------
rep("""segs=[['pz','🧩 Bulmacalar'],...(T.uid?[['du','⚔️ Düellolar'+""", """segs=[['pz','Bulmacalar'],...(T.uid?[['du','Düellolar'+""")
rep("""...(staff?[['tm','👥 Takımlar']]:[])];""", """...(staff?[['tm','Takımlar']]:[])];""")
rep("""let h=`<h1 class="pt">Bulmacalar 🧩</h1>""", """let h=`<h1 class="pt">Bulmacalar</h1>""")

# ---------- ek rötuşlar ----------
rep("""onclick="V.otab=2;render()">🎓 Profesyonel · ${nx}</button>""", """onclick="V.otab=2;render()">Profesyonel · ${nx}</button>""")
rep("""<div class="probox">🎓 <b>Profesyonel cümleler</b>""", """<div class="probox"><b>Profesyonel cümleler</b>""")
rep("""Her cümleyi dinle 🔊 ve sesli tekrar et.</div>""", """Her cümleyi dinle ve sesli tekrar et.</div>""")
rep("""<div class="kstep"><i>🃏</i>""", """<div class="kstep"><i class="kn">1</i>""")
rep("""<div class="kstep"><i>👆</i>""", """<div class="kstep"><i class="kn">2</i>""")
rep("""<div class="kstep"><i>✅</i>""", """<div class="kstep"><i class="kn">3</i>""")
rep("""<b>1. Kartı gör, kendin hatırla.</b>""", """<b>Kartı gör, kendin hatırla.</b>""")
rep("""<b>2. Karta dokun, çevir.</b>""", """<b>Karta dokun, çevir.</b>""")
rep("""<b>3. Dürüstçe işaretle.</b>""", """<b>Dürüstçe işaretle.</b>""")
rep("""varsa akılda tutma ipucu (💡) çıkar.""", """varsa akılda tutma ipucu çıkar.""")
rep("""${todo.length?'🃏 Çalış · '+todo.length+' kart':'🃏 Hepsini tekrar et'}</button><button class="btn ghost" onclick="startMatch([${d.ids}])">🧩 Eşleştir</button>""",
    """${todo.length?'Çalış · '+todo.length+' kart':'Hepsini tekrar et'}</button><button class="btn ghost" onclick="startMatch([${d.ids}])">${ico('puzzle','sm')} Eşleştir</button>""")
rep("""<p class="note">⚪ yeni · 🟡 öğreniyorsun · 🟢 biliyorsun. Sağdaki süre kartın bir sonraki tekrarı.</p>""",
    """<p class="note dleg"><i class="s0"></i> yeni <i class="s1"></i> öğreniyorsun <i class="s2"></i> biliyorsun · Sağdaki süre kartın bir sonraki tekrarı.</p>""")
rep("""<span class="grow">🧩 Eşleştir</span>""", """<span class="grow">Eşleştir</span>""")
rep("""${u.length>=4?`<button class="btn" onclick="V.sess=null;V.tab='palace';startMatch([${u}])">🧩 Bu kelimelerle eşleştirme oyna</button>`:''}""",
    """${u.length>=4?`<button class="btn" onclick="V.sess=null;V.tab='palace';startMatch([${u}])">Bu kelimelerle eşleştirme oyna</button>`:''}""")
# oyun ekranı
rep("""nm=G.k=='du'?'⚔️ '+esc(G.t):G.k=='cmp'?'🏁 '+esc(G.t):G.k=='dc'?'🎯 Günün yarışması':'❤️ Üç Can',N=G.qs.length;""",
    """nm=G.k=='du'?esc(G.t):G.k=='cmp'?esc(G.t):G.k=='dc'?'Günün yarışması':'Üç Can',N=G.qs.length;""")
rep("""<span class="lives">${'❤️'.repeat(Math.max(0,G.lives))}${'🤍'.repeat(3-Math.max(0,G.lives))} · seri ${G.ok}</span>""",
    """<span class="lives" aria-label="${Math.max(0,G.lives)} can">${[0,1,2].map(i=>`<i class="life ${i<G.lives?'on':''}">${ico('heart','sm')}</i>`).join('')}<b>seri ${G.ok}</b></span>""")
rep("""<div class="card center">${G.k=='du'?`<div class="big">${G.ok}/${N}</div>""",
    """<div class="card center"><div class="done-pamuk">${pamuk(G.k=='sv'?(G.best?'celebrate':'welcome'):G.ok>=N*0.6?'celebrate':'think',88)}</div>${G.k=='du'?`<div class="big">${G.ok}/${N}</div>""")
# bulmaca
rep("""<i class="pze">${locked?'🔒':P.e}</i>""", """<i class="pze">${locked?ico('lock'):P.e}</i>""")
rep("""`<small class="pzlk">Kilitli</small>`)""", """(s.solo?`<small class="pzlk pzopen">${ico('unlock','sm')} Kilidi aç</small>`:`<small class="pzlk">${ico('lock','sm')} Kilitli</small>`))""")
rep("""<button class="btn ghost" onclick="wsHint()">💡 İpucu (−5)</button>""", """<button class="btn ghost" onclick="wsHint()">${ico('bulb','sm')} İpucu (−5)</button>""")
rep("""${z.hints?`<span class="pill warn">💡 ${z.hints}</span>`:''}</div>
    <div class="pzhead">""", """${z.hints?`<span class="pill warn">${ico('bulb','sm')} ${z.hints}</span>`:''}</div>
    <div class="pzhead">""")
rep("""<button class="btn ghost" onclick="startExam('${hex}')">📝 Bu bölümün sınavına gir</button>""", """<button class="btn ghost hexbtn" onclick="startExam('${hex}')">${ico('exam','sm')} Bu bölümün sınavına gir</button>""")

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('ok bytes', len(out))

#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 7: tasarımı çizilmemiş ekranlar (giriş, ayarlar, panel, mesajlar, Hocaya Sor, ödev, hikâye).
Kaynak: <BASE>:index.html (Aşama 6 çıktısı) -> zs/index.html"""
import subprocess, sys, re

ZS = '/home/claude/zs'; B = '/home/claude/build'
BASE = sys.argv[1] if len(sys.argv) > 1 else 'p6'
out = subprocess.check_output(['git', '-C', ZS, 'show', BASE + ':index.html']).decode('utf-8')

def rep(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:90], n)
    out = out.replace(old, new)

rep('</style></head>', open(B + '/layer7.css').read() + '</style></head>')

# ---------- emoji -> ikon (başlık, düğme, sekme) ve sekme şeridi ----------
EMO = r"""/* ===== EGE GÜNEŞİ · Aşama 7: emoji yerine ikon, sekme şeridi ===== */
Object.assign(IC,{print:'<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',down:'<path d="M12 4v11M7 11l5 5 5-5M5 20h14"/>',edit:'<path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/>',trash:'<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v6M14 11v6"/>',horn:'<path d="M4 10v4h3l7 4V6l-7 4H4z"/><path d="M17.5 9a4 4 0 0 1 0 6"/>',chart:'<path d="M4 20h16M7 20v-6M12 20V8M17 20v-9"/>',flag:'<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',cap:'<path d="M2 9l10-5 10 5-10 5-10-5z"/><path d="M6 11.5V16c0 1.5 3 3 6 3s6-1.5 6-3v-4.5M22 9v6"/>',swords:'<path d="M5 3l10 10M5 3v4M5 3h4M19 3L9 13M19 3v4M19 3h-4M6 16l3 3M4 20l3-3M18 16l-3 3M20 20l-3-3"/>',mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',phones:'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',clip:'<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9zM9 11h6M9 15h6"/>'});
const EMO={'🖨':'print','⬇':'down','💾':'down','✏':'edit','✍':'edit','🗑':'trash','🧹':'trash','📌':'horn','📢':'horn','📣':'horn','📊':'chart','🏁':'flag','🎓':'cap','⚔':'swords','📨':'mail','📤':'mail','🎧':'phones','📋':'clip','🔀':'repeat','🔁':'repeat','🔄':'repeat','🔍':'search','🔐':'shield','👥':'user','🔔':'bell','⏸':'pause','🎙':'mic','🔈':'vol','🔊':'vol','💡':'bulb','🔓':'unlock','🔒':'lock','🎯':'target','🧩':'puzzle','⚙':'gear','📖':'book','📘':'book','⚡':'spark','🙋':'msg','💬':'msg','📝':'exam','🃏':'cards','🏆':'trophy','⭐':'star','🏨':'hotel'};
const EMO_L={print:'Yazdır',edit:'Düzenle',trash:'Sil',repeat:'Tekrarla',unlock:'Kilidi aç',lock:'Kilitle',gear:'Ayarlar',mic:'Seslendir',down:'İndir'};
const EMO_RE=new RegExp('^\\s*('+Object.keys(EMO).join('|')+')\\uFE0F?\\s*','u');
function emoIcons(root){root.querySelectorAll('h1,h2,h3,button,summary,summary>b,.card>b,a.btn,.num,.lnk').forEach(e=>{const n=e.firstChild;if(!n||n.nodeType!=3)return;const m=n.nodeValue.match(EMO_RE);if(!m||!IC[EMO[m[1]]])return;
  if(e.closest('.karne,.rpt,.sheet,.pt2,.cwc,.wa,.opt,.chip,.tile,.mt,.wsc,.bdgc,.lvr,.fx-cele,nav'))return;
  const k=EMO[m[1]],rest=n.nodeValue.slice(m[0].length);n.nodeValue=rest;const solo=!rest.trim()&&e.childNodes.length==1;
  e.insertAdjacentHTML('afterbegin',ico(k,e.classList.contains('num')?'':'eic'+(solo?' solo':'')));
  if(solo&&e.tagName=='BUTTON'&&!e.getAttribute('aria-label')&&!e.title&&EMO_L[k])e.setAttribute('aria-label',EMO_L[k])})}
function segScroll(root){root.querySelectorAll('.seg').forEach(s=>{if(s.scrollWidth<=s.clientWidth+2)return;const a=s.querySelector('.on');if(a)s.scrollLeft=Math.max(0,a.offsetLeft-(s.clientWidth-a.offsetWidth)/2)})}
"""
rep("""/* ===== EGE GÜNEŞİ · Aşama 6: hareket çekirdeği ===== */""", EMO + """/* ===== EGE GÜNEŞİ · Aşama 6: hareket çekirdeği ===== */""")
rep("""if(fx=='ans')try{fxAnswer(app)}catch(e){}""", """try{emoIcons(app);segScroll(app)}catch(e){}if(fx=='ans')try{fxAnswer(app)}catch(e){}""")

# ---------- sınav listesi: basamak kutuları ----------
rep("""<i>${ic[E.lv]}</i><span>${E.lv}. ${['','Seç','Tamamla','Yaz','Serbest'][E.lv]}</span>""",
    """<i class="lvn">${E.lv}</i><span>${['','Seç','Tamamla','Yaz','Serbest'][E.lv]}</span>""")

# ---------- ayarlar: tercihler üstte, yol haritası altta ----------
a = out.index("""  return `<h1 class="pt">Yol Haritası</h1><p class="lead">Yöntem: <b>kadim</b>""")
b = out.index("""  ${acctBox()}${!T.cfg?`<h2>Ekip</h2>""", a)
c = out.index("""<button class="btn ghost danger" onclick="resetS(this)">İlerlemeyi sıfırla</button></div>`}""", b)
head = out[a:b]; rest = out[b:c]
assert head.count('${ph}') == 1 and rest.count('<h2>Ayarlar</h2><div class="card">') == 1 and len(head) < 900
road = head.replace("""  return `<h1 class="pt">Yol Haritası</h1>""", """<h2 class="road-h">Yol haritası</h2>""").rstrip()
rest2 = rest.replace('<h2>Ayarlar</h2><div class="card">', '<h2>Tercihler</h2><div class="card setcard">')
new = """  return `<h1 class="pt">Ayarlar</h1>
""" + rest2 + """<button class="btn ghost danger" onclick="resetS(this)">İlerlemeyi sıfırla</button></div>
  """ + road + """`}"""
out = out[:a] + new + out[c + len("""<button class="btn ghost danger" onclick="resetS(this)">İlerlemeyi sıfırla</button></div>`}"""):]

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('ok bytes', len(out))

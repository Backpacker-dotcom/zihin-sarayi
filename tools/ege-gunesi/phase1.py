#!/usr/bin/env python3
"""Solis · Ege Güneşi Aşama 1: renk değişkenleri, tema, sistem fontu, ikonlar, Pamuk.
Kaynak: git main:index.html  ->  çıktı: zs/index.html (ege-gunesi dalı)"""
import re, json, colorsys, subprocess, collections, sys

ZS = '/home/claude/zs'
B = '/home/claude/build'
src = subprocess.check_output(['git', '-C', ZS, 'show', 'origin/main:index.html']).decode('utf-8')

a = src.index('<style'); a2 = src.index('>', a) + 1; b = src.index('</style>')
css = src[a2:b]
log = collections.Counter(); unmapped = collections.Counter()

# 1) gömülü font çıkar
css, nf = re.subn(r'@font-face\{[^}]*\}', '', css); log['font-face removed'] = nf

# 2) :root blokları
roots = list(re.finditer(r':root\{[^}]*\}', css))
assert len(roots) == 2
css = css[:roots[1].start()] + css[roots[1].end():]
css = css[:roots[0].start()] + open(B + '/tokens.css').read() + css[roots[0].end():]

# 3) renk eşleme
PAPER = re.compile(r'\.karne|\.k(tab|box|avg|info|sig|foot|stamp|btn)\b|\.kn\b|\.kh\b|\.rpt\b|\.sheet\b|\.sh(h|f|info|box)\b|\.pt2\b|\.pw\b|\.pgap\b|\.wl\b|\.dw\b|\.wa\b|\.cwc\b|\.wsc\.c\d|\.asi\b|\.bdg\b')
AEGEAN_SOFT_SEL = re.compile(r'\.gchip|\.fstep\.seen|\.teal\b|\.bdgc\.leg|\.legt')
GOLDISH_SEL = re.compile(r'\.prog\b|\.xp|\.lvl\b|\.ring|\.cal\b|\.bdgc|\.lv[a-z]*\b|\.star')
CR = re.compile(r'#[0-9a-fA-F]{3,8}\b|rgba?\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+\s*(?:,\s*[\d.]+\s*)?\)')

def parse(c):
    c = c.strip().lower()
    if c.startswith('#'):
        h = c[1:]
        if len(h) in (3, 4): h = ''.join(x * 2 for x in h)
        r, g, bl = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        al = int(h[6:8], 16) / 255 if len(h) == 8 else None
        return r, g, bl, al
    n = [float(x) for x in re.findall(r'[\d.]+', c)]
    return int(n[0]), int(n[1]), int(n[2]), (n[3] if len(n) > 3 else None)

def fa(x):
    s = ('%.3f' % x).rstrip('0').rstrip('.')
    return s[1:] if s.startswith('0.') else s

def mapc(c, prop, sel):
    r, g, bl, al = parse(c)
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, bl / 255); hue = h * 360
    A = al
    isbg = prop.startswith('background'); isborder = 'border' in prop or prop in ('stroke', 'outline', 'outline-color')
    iscolor = prop in ('color', 'fill') ; isshadow = 'shadow' in prop
    isdecor = 'decoration' in prop
    tint = lambda name: 'rgba(var(--%s-rgb),%s)' % (name, fa(A))
    # beyaz / siyah
    if r >= 235 and g >= 225 and bl >= 205 and (s < .25 or l > .9):
        if A is None or A >= .99:
            if (r, g, bl) == (255, 255, 255): return None
            return 'var(--ink-primary)' if iscolor else None
        if isshadow or A >= .3: return None
        if isborder: return 'var(--border-default)'
        return 'rgba(var(--veil),%s)' % fa(A)
    if r <= 4 and g <= 4 and bl <= 4 and A is not None:
        if isshadow: return 'rgba(var(--shadow-rgb),calc(%s*var(--shadow-k)))' % fa(A)
        if A >= .5: return None
        return 'rgba(var(--veil),%s)' % fa(A * .3)
    if s < .09:  # gri
        unmapped[(c, prop, sel[:30])] += 1; return None
    # çizgi tonları (açık mavi-gri düşük alfa)
    if A is not None and A <= .2 and 170 <= hue <= 215 and l > .6: return 'var(--border-default)'
    warm = 28 <= hue <= 56; teal = 150 <= hue <= 235; green = 95 <= hue < 150; red = hue < 22 or hue > 338
    goldish = bool(GOLDISH_SEL.search(sel))
    if warm:
        if l > .45:
            name = 'gold' if goldish else 'primary'
            if A is not None and A < .99: return tint(name)
            if iscolor or isdecor: return 'var(--gold-ink)' if (goldish or '.pill.warn' in sel) else 'var(--color-primary)'
            return 'var(--color-%s)' % name
        if iscolor: return 'var(--ink-on-accent)'
        if isborder: return 'rgba(var(--primary-rgb),.35)'
        return 'var(--color-gold-soft)'
    if teal:
        if l < .26:
            if AEGEAN_SOFT_SEL.search(sel) and isbg: return 'var(--color-aegean-soft)'
            if iscolor: return 'var(--ink-on-accent)'
            if isborder: return 'var(--border-default)'
            if A is not None and A < .05: return 'rgba(var(--bg-canvas-rgb),0)'
            if l < .075: return 'var(--bg-canvas)'
            if l < .125: return 'var(--bg-surface)'
            return 'var(--bg-subtle)'
        if l < .46 and s < .5:
            return 'rgba(var(--aegean-rgb),.4)' if (isborder or isbg) else 'var(--aegean-ink)'
        if A is not None and A < .99: return tint('aegean')
        if iscolor or isdecor: return 'var(--aegean-ink)'
        return 'var(--color-aegean)'
    if green:
        if l < .27:
            if iscolor: return 'var(--ink-on-accent)'
            if isborder: return 'rgba(var(--success-rgb),.4)'
            return 'var(--color-success-soft)'
        if A is not None and A < .99: return tint('success')
        return 'var(--color-success)'
    if red:
        if l < .3:
            if isborder: return 'rgba(var(--wrong-rgb),.35)'
            if iscolor: return 'var(--ink-on-accent)'
            return 'var(--color-gentle-wrong-soft)'
        if A is not None and A < .99: return tint('wrong')
        return 'var(--color-gentle-wrong)'
    # mor / diğer koyu nötrler
    if l < .26:
        if iscolor: return 'var(--ink-on-accent)'
        if isborder: return 'var(--border-default)'
        return 'var(--bg-surface)' if l < .125 else 'var(--bg-subtle)'
    unmapped[(c, prop, sel[:30])] += 1; return None

def map_body(sel, body, inprint):
    if inprint or PAPER.search(sel): log['skipped paper/print rules'] += 1; return body
    out = []
    for decl in body.split(';'):
        if ':' not in decl: out.append(decl); continue
        prop, val = decl.split(':', 1); p = prop.strip().lower()
        if p.startswith('--'): out.append(decl); continue
        def rep(m):
            n = mapc(m.group(0), p, sel)
            if n is None: return m.group(0)
            log['colors mapped'] += 1; return n
        out.append(prop + ':' + CR.sub(rep, val))
    return ';'.join(out)

def walk(block, inprint=False):
    res = []; pos = 0; rx = re.compile(r'([^{}]+)\{')
    while True:
        m = rx.search(block, pos)
        if not m: res.append(block[pos:]); break
        res.append(block[pos:m.start()])
        sel = m.group(1); d = 1; j = m.end()
        while d and j < len(block):
            if block[j] == '{': d += 1
            elif block[j] == '}': d -= 1
            j += 1
        body = block[m.end():j - 1]; ss = sel.strip()
        if ss.startswith('@media') or ss.startswith('@supports'):
            res.append(sel + '{' + walk(body, inprint or 'print' in ss) + '}')
        elif ss.startswith('@keyframes'):
            res.append(sel + '{' + body + '}')
        elif ss.startswith(':root') or ss.startswith('[data-theme'):
            res.append(sel + '{' + body + '}')
        else:
            res.append(sel + '{' + map_body(ss, body, inprint) + '}')
        pos = j
    return ''.join(res)

css = walk(css)
css += '\n' + open(B + '/layer1.css').read()

out = src[:a2] + css + src[b:]

# 4) JS tarafı
def rep1(old, new, count=1):
    global out
    n = out.count(old)
    assert n == count, (old[:70], n)
    out = out.replace(old, new)

# tema: boyamadan önce uygula
theme_js = open(B + '/theme.js').read()
rep1('<style', '<script>' + theme_js + '</script>\n<style')
rep1('<meta name="theme-color" content="#071117">', '<meta name="theme-color" content="#FAF6F0">')

# ikonlar + Pamuk + logo
icons = json.load(open('/home/claude/work/icons24.json'))
NAME = {'Güneş (Bugün)': ['sun'], 'Kitap (Ders)': ['book'], 'Sınav': ['exam'], 'Otel Zili': ['hotel'], 'Kelime Kartları': ['cards'],
        'Kupa (Yarış)': ['trophy'], 'Bulmaca': ['puzzle'], 'Ayarlar': ['gear'], 'Ses': ['vol'], 'Mikrofon': ['mic'], 'Kilitli': ['lock'],
        'Kilit Açık': ['unlock'], 'Alev (Seri)': ['flame'], 'Yıldız (XP)': ['star', 'spark'], 'Sağ Ok': ['arrow'], 'Sol Ok': ['back'],
        'Onay': ['check'], 'Çarpı': ['x'], 'Ampul (İpucu)': ['bulb'], 'Arama': ['search'], 'Taç (Unvan)': ['crown'], 'Kalp (Can)': ['heart'],
        'Bavul': ['bag'], 'Konuşma Balonu': ['msg']}
icmap = {}
for n, p in icons:
    assert n in NAME, n
    assert not re.search(r'<script|\son\w+=|javascript:|href=', p)
    for k in NAME[n]: icmap[k] = p
pam = json.load(open('/home/claude/work/pamuk4.json'))
for k, v in pam.items():
    assert not re.search(r'<script|\son\w+=|javascript:|href=', v)
    v = re.sub(r'^<svg[^>]*>', '', v); v = re.sub(r'</svg>$', '', v); pam[k] = v
helpers = ('\nObject.assign(IC,' + json.dumps(icmap, ensure_ascii=False) + ');\n'
           'const PAMUK=' + json.dumps(pam, ensure_ascii=False) + ';\n'
           "const PAMUK_ALT={welcome:'Pamuk seni karşılıyor',celebrate:'Pamuk kutluyor',think:'Pamuk düşünüyor',sleep:'Pamuk uyuyor'};\n"
           "const pamuk=(pose='welcome',sz=96)=>`<svg class=\"pamuk pamuk-${PAMUK[pose]?pose:'welcome'}\" width=\"${sz}\" height=\"${sz}\" viewBox=\"0 0 180 180\" fill=\"none\" role=\"img\" aria-label=\"${PAMUK_ALT[pose]||PAMUK_ALT.welcome}\">${PAMUK[pose]||PAMUK.welcome}</svg>`;\n")
i = out.index('const ico=(n,c=\'\')=>')
out = out[:i] + helpers.lstrip('\n') + out[i:]
# Object.assign IC'den sonra gelmeli: IC tanımı ico'dan önce
assert out.index('const IC={') < out.index('Object.assign(IC,')

# logo: Doğan Hece işareti
m = re.search(r"const solisLogo=\(sz=34\)=>\{.*?\};\n", out, re.S)
assert m, 'solisLogo'
log['old logo len'] = len(m.group(0))
newlogo = ("const solisLogo=(sz=34)=>`<svg class=\"solis-mark\" width=\"${sz}\" height=\"${sz}\" viewBox=\"0 0 100 100\" fill=\"none\" aria-hidden=\"true\">"
           "<rect width=\"100\" height=\"100\" rx=\"22.5\" fill=\"#FCF3E3\"/>"
           "<path d=\"M 29 53 A 21 21 0 0 0 71 53\" stroke=\"#D65A38\" stroke-width=\"10\" stroke-linecap=\"round\"/>"
           "<circle cx=\"50\" cy=\"42\" r=\"12.5\" fill=\"#F4B63D\"/><circle cx=\"65.5\" cy=\"33.5\" r=\"4.8\" fill=\"#4B7048\"/></svg>`;\n")
out = out[:m.start()] + newlogo + out[m.end():]

# grafiklerdeki sabit turkuaz
n = out.count('stop-color="#4fd1c5"'); out = out.replace('stop-color="#4fd1c5"', 'style="stop-color:var(--color-aegean)"'); log['chart stops'] = n

# ayarlar: görünüm seçimi
rep1("<label>Günlük yeni kelime</label>",
     "<label>Görünüm</label><div class=\"seg\">${[['system','Sistem'],['light','Açık'],['dark','Koyu']].map(t=>`<button class=\"${solisTheme.get()==t[0]?'on':''}\" onclick=\"solisTheme.set('${t[0]}');render()\">${t[1]}</button>`).join('')}</div>\n  <label>Günlük yeni kelime</label>")

open(ZS + '/index.html', 'w', encoding='utf-8').write(out)
print('bytes', len(src), '->', len(out))
for k, v in log.items(): print(' ', k, v)
print('unmapped', len(unmapped))
for k, v in unmapped.most_common(40): print('   ', k, v)

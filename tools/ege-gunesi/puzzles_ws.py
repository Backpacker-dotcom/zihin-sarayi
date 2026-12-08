#!/usr/bin/env python3
"""6.0.3 · Yedi yeni kelime avı bulmacası (p13, p14, p15, p16, p18, p21, p23; kimlikler ızgarada istenmeyen rastlantı kelime çıkmayacak şekilde seçildi). Kullanım: puzzles_ws.py <index.html yolu>"""
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
assert "id:'p13'" not in s, 'zaten eklenmiş'
A1 = """{id:'p15',k:'ws',l:'A1',e:'🏖️',t:'Havuz başı',s:'Havuzda ve plajda duyacağın 10 kelime ızgarada saklı.',n:10,dirs:2,
w:`POOL | havuz
BEACH | plaj
SEA | deniz
SAND | kum
SWIM | yüzmek
SUN | güneş
UMBRELLA | şemsiye
SHADE | gölge
WAVE | dalga
BOAT | tekne`},
{id:'p14',k:'ws',l:'A1',e:'⛅',t:'Hava nasıl?',s:'Misafirin ilk sorusu: bugün hava nasıl? 10 kelime saklı.',n:10,dirs:2,
w:`SUNNY | güneşli
RAIN | yağmur
WIND | rüzgâr
CLOUD | bulut
STORM | fırtına
WARM | ılık
COLD | soğuk
HOT | sıcak
SNOW | kar
FOG | sis`},
{id:'p13',k:'ws',l:'A1',e:'🧳',t:'Bavulda ne var?',s:'Misafirin bavulundan çıkan 10 kelime; bazıları çapraz.',n:10,dirs:3,
w:`BAG | çanta
SHIRT | gömlek
SHOES | ayakkabı
DRESS | elbise
JACKET | ceket
SOCKS | çorap
BELT | kemer
COAT | palto
SKIRT | etek
SCARF | atkı`},
"""
A2 = """{id:'p21',k:'ws',l:'A2',e:'🍹',t:'Bar tezgâhı',s:'Barda her gün geçen kelimeler; çaprazlara da bak.',n:10,dirs:4,
w:`COFFEE | kahve
LEMON | limon
SUGAR | şeker
MILK | süt
ICE | buz
WINE | şarap
BEER | bira
STRAW | pipet
BOTTLE | şişe
TRAY | tepsi`},
{id:'p23',k:'ws',l:'A2',e:'🗺️',t:'Otel turu',s:'Misafire oteli gezdirirken geçen yerler; çaprazlara da bak.',n:11,dirs:4,
w:`LOBBY | lobi
GARDEN | bahçe
STAIRS | merdiven
CORRIDOR | koridor
TERRACE | teras
PARKING | otopark
BALCONY | balkon
ENTRANCE | giriş
EXIT | çıkış
GYM | spor salonu`},
"""
B1 = """,
{id:'p18',k:'ws',l:'B1',e:'🧾',t:'Ön büro dosyası',s:'Rezervasyondan faturaya profesyonel kelimeler; ters ve çapraz da saklanmış olabilir.',n:12,dirs:8,
w:`BOOKING | rezervasyon
DEPOSIT | ön ödeme, depozito
INVOICE | fatura
RECEIPT | fiş, makbuz
UPGRADE | üst oda sınıfına geçirme
REFUND | para iadesi
ARRIVAL | varış, otele giriş
PASSPORT | pasaport
SIGNATURE | imza
CURRENCY | para birimi`},
{id:'p16',k:'ws',l:'B1',e:'🔧',t:'Teknik servis',s:'Arıza kaydında geçen kelimeler; her yöne saklanmış olabilir.',n:11,dirs:8,
w:`LEAK | su sızıntısı
BULB | ampul
SOCKET | priz
REMOTE | kumanda
HEATER | ısıtıcı
SHOWER | duş
TAP | musluk
DRAIN | su gideri
FUSE | sigorta
SWITCH | elektrik düğmesi`}"""
a1 = "BUTTER | tereyağı\nTOMATO | domates`},\n"
a2 = "KETTLE | su ısıtıcısı\nSAFE | kasa`},\n"
assert s.count(a1) == 1 and s.count(a2) == 1
s = s.replace(a1, a1 + A1).replace(a2, a2 + A2)
i = s.index('const PUZZLES=['); j = s.index('`}\n];', i)
assert "id:'p12'" in s[i:j] and s[i:j].rfind("{id:'") == s[i:j].find("{id:'p12'"), 'son bulmaca p12 değil'
s = s[:j + 2] + B1 + s[j + 2:]
open(p, 'w', encoding='utf-8').write(s); print('ok', p)

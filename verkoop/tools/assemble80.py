import json, os, sys, re
sys.path.insert(0, '/mnt/files/suerte/tools')
from demo_common import *
exec(open('/mnt/files/suerte/tools/plan80.py').read())
I5 = '/mnt/files/suerte/img5/'
PHYSIO=['1649751361457-01d3a696c7e6','1706353399656-210cca727a33','1645005513713-9e2b92a687d3','1519824145371-296894a0daa9']
GARDEN=['1761637822930-fb1c1a3df94d','1780838446281-9394772d07a8','1761637823622-eaaaee0660db','1761637824276-a75efae3adcf']
AIRCO=['1718203862467-c33159fdc504','1757219525975-03b5984bc6e8','1667983453881-4992fe86ab1b']
WINDOW=['1538903723116-763313165283','1515449634394-7f0f1d7d6543','1509570318531-2d36fbe6cd2d']
KITCHEN=['1610276099118-c929abaaa80a','1541604193435-22287d32c2c2']
GWW=['1503708928676-1cb796a0891e','1583024011792-b165975b52f5','1652303713917-2666b8bee507','1580901369227-308f6f40bdeb']
KRAAM=['1583710457367-47de0ea21fef','1552819289-e14fbbcea868','1535571393765-ea44927160be','1773243086577-5a98bc868a2f','1574706472790-f24ebe0510ba']
FIT=['1534438327276-14e5300c3a48','1521805103424-d8f8430e8933','1778828494354-9b717d36dc99','1544033527-b192daee1f5b','1784798228092-659924b1a15b']
POOLS = {
 'KRAAM': KRAAM, 'FIT': FIT,
 'BOUW': [PAINT2, BATH[1], PAINT[0], ROOF[1], BATH[2], PAINT[1]],
 'DAK': ROOF + [PAINT2, PAINT[0], PAINT[1]],
 'LOOD': PLUMB + BATH[:2],
 'ELEC': ELEC + ELEC2,
 'AIRCO': AIRCO + ELEC2,
 'SCHILDER': PAINT + [PAINT2] + BATH,
 'GARAGE': GARAGE + CLASSIC[:2],
 'DRIVE': DRIVE,
 'PHYSIO': PHYSIO + [CLEAN[3], BEAUTY[3]],
 'MASSAGE': [PHYSIO[3], PHYSIO[1]] + BEAUTY[:4],
 'BEAUTY': BEAUTY,
 'GARDEN': GARDEN + [PAINT2, ROOF[1]],
 'WINDOW': WINDOW + [PAINT2, PAINT[0], BATH[1]],
 'STONE': KITCHEN + [PAINT2, BATH[0], BATH[2]],
 'SLOOP': GWW + [PAINT2, ROOF[1]],
 'BATHB': BATH + [PAINT2, PAINT[0], PLUMB[2]],
 'HAIR': HAIR + BEAUTY[:2],
 'BARBER': BARBER + HAIR[:2],
 'CLEAN': CLEAN,
 'FIRE': KITCHEN + [PAINT2, BATH[1], PAINT[0]],
}
ACC = {'bouw': ['#b45309','#0f766e','#1d4ed8','#7c2d12','#15803d','#334155','#c2410c','#1e3a8a','#a16207','#0e7490'],
       'garage': ['#1e40af','#dc2626','#0369a1','#334155'], 'zorg': ['#0f766e','#2563eb','#0891b2','#4d7c0f'],
       'salon': ['#9d174d','#7e22ce','#b45309','#be185d']}
cnt = {k: 0 for k in ACC}
def L(x, n): return (x or '')[:n]
out = []
for key, (slug, sector, pool, own, mail1) in PLAN.items():
    c = json.load(open(f'/mnt/files/suerte/cfg80/{key}.json'))
    c.update(FIX.get(key, {}))
    c = json.loads(json.dumps(c, ensure_ascii=False).replace('Berschenhoek', 'Bergschenhoek'))
    O = [I5 + f'{key}/%02d.img' % i for i in own if os.path.exists(I5 + f'{key}/%02d.img' % i)]
    P = [U(p) for p in POOLS[pool]]
    imgs = O + P
    while len(imgs) < 8: imgs += P
    acc = ACC[sector][cnt[sector] % len(ACC[sector])]; cnt[sector] += 1
    no = len(O)
    if no >= 4: pm, ph, ga = ('Projecten' if sector=='bouw' else ('Salon' if sector=='salon' else ('Praktijk' if sector=='zorg' else 'Werkplaats'))), ('Ons werk.' if sector in ('bouw','garage') else 'Een kijkje binnen.'), 'Werk van ' + c['name']
    elif no >= 1: pm, ph, ga = 'Impressie', 'Een impressie.', 'Impressie'
    else: pm, ph, ga = 'Sfeer', ('Vakwerk.' if sector in ('bouw','garage') else 'Sfeer.'), 'Sfeerbeeld'
    je = sector == 'salon'
    if no >= 3: extra = "Je eigen foto's staan er al in." if je else "Uw eigen foto's staan er al in."
    elif no >= 1: extra = "Je eigen foto's staan erin, aangevuld met sfeerbeelden." if je else "Uw eigen foto's staan erin, aangevuld met sfeerbeelden."
    else: extra = "Met foto's van je eigen werk wordt het nog persoonlijker." if je else "Met foto's van uw eigen werk wordt het nog persoonlijker."
    about = c.get('about'); about = about if isinstance(about, list) else [about]
    sv = c.get('services', [])[:3]
    while len(sv) < 3: sv.append({'title': 'Advies', 'text': 'Persoonlijk en vrijblijvend.'})
    facts = [tuple(f[:2]) if isinstance(f, (list, tuple)) else (str(f), '') for f in c.get('facts', [])][:3]
    sl = [tuple(f[:2]) if isinstance(f, (list, tuple)) else (str(f), '') for f in c.get('svc_list', [])][:4]
    perks = (c.get('perks') or [])[:2] + [('Bevestiging direct in je mail' if je else 'Bevestiging direct in uw mail')]
    tel = re.sub(r'[^\d+]', '', c.get('tel', ''))
    cfg = dict(slug=slug, name=c['name'], brand=L(c.get('brand') or c['name'], 26), brand_sub=L(c.get('brand_sub'), 36),
        initials=L(re.sub(r'[^A-Z]', '', c.get('initials', 'XX').upper()) or 'XX', 3), title=L(c.get('title'), 80), desc=L(c.get('desc'), 170),
        accent=acc, tel=tel, tel_h=c.get('tel_h', ''), email=c.get('email', ''), cta=L(c.get('cta') or 'Afspraak maken', 22),
        hero=imgs[0], hero_alt=c['name'], eyebrow=L(c.get('eyebrow'), 60), h1a=L(c.get('h1a'), 30), h1b=L(c.get('h1b'), 40), lead=L(c.get('lead'), 190),
        facts=facts, intro_h2=L(c.get('intro_h2'), 40), intro_soft=L(c.get('intro_soft'), 50), intro_big=L(c.get('intro_big'), 230), intro_span=L(c.get('intro_span'), 110),
        svc_sub=L(c.get('svc_sub'), 70), services=[dict(img=imgs[1 + i], title=L(s.get('title'), 34), text=L(s.get('text'), 60)) for i, s in enumerate(sv)],
        svc_list=sl, proj_menu=pm, proj_h2=ph, proj_link=L(c.get('cta') or 'Plan een afspraak', 26), gallery=[imgs[i] for i in (0, 4, 5, 2, 6)], gal_alt=ga,
        about_img=imgs[3] if no < 4 else imgs[min(no - 1, 4)], about_h2=L(c.get('about_h2'), 50), about=[L(a, 260) for a in about[:2]], sign=L(c.get('sign') or c['name'], 40),
        cta_label=L(c.get('cta_label'), 60), cta_h2=L(c.get('cta_h2'), 60), perks=perks, chips=[L(x, 22) for x in (c.get('chips') or [])[:5]],
        area_html=c.get('area_html') or c.get('city', ''), city=c.get('city', ''), mail=[c.get('mail0', ''), mail1, c.get('mail2', '')], extra=extra)
    if sector == 'zorg': cfg['contact_h2'] = 'Een vraag?<br>Neem contact op.'
    if sector == 'garage' and ('rijs' in c['name'].lower() or 'verkeers' in c['name'].lower()):
        cfg.update(contact_h2='Een vraag?<br>Neem contact op.', book_menu='Proefles', textarea='Heeft u al rijervaring?')
    out.append((sector, cfg, key))
json.dump(out, open('/mnt/files/suerte/cfg80_final.json', 'w'), ensure_ascii=False)
json.dump(out, open('/mnt/files/suerte/tools/cfg80_final.json', 'w'), ensure_ascii=False)
print(len(out))

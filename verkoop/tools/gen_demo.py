"""Demo-generator (Suerte Marketing).

Bouwt een demo-homepage op basis van het sjabloon van de laatste demo's
(warmtecompleet-rijswijk). Draait in de Composio-werkomgeving:
    build(cfg) -> schrijft /mnt/files/suerte/demos/<slug>/index.html
Foto's worden als data-URI ingebouwd (veel sites blokkeren hotlinken).
"""
import base64, io, os, re, html, requests
from PIL import Image

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
TPL = '/mnt/files/suerte/ref/warmtecompleet-rijswijk.html'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
e = html.escape
_cache = {}


def img(src, maxw=1600, q=78):
    """Lokaal pad of URL -> data-URI (jpeg, max breedte)."""
    if src in _cache:
        return _cache[src]
    if src.startswith('http'):
        data = requests.get(src, headers=UA, timeout=40).content
        im = Image.open(io.BytesIO(data))
    else:
        im = Image.open(src)
    try:
        from PIL import ImageOps
        im = ImageOps.exif_transpose(im)
    except Exception:
        pass
    im = im.convert('RGB')
    im.thumbnail((maxw, maxw), Image.LANCZOS)  # begrens de langste zijde
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=q, optimize=True, progressive=True)
    uri = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    _cache[src] = uri
    return uri


def mark(c):
    a = c['accent']
    ini = e(c['initials'])
    fs = 19 if len(c['initials']) <= 2 else 14.5
    return (f'<svg viewBox="0 0 48 48" fill="none" aria-hidden="true"><rect width="48" height="48" rx="11" fill="{a}"/>'
            f'<text x="24" y="31" text-anchor="middle" font-family="Geist, ui-sans-serif, system-ui, sans-serif" '
            f'font-weight="600" font-size="{fs}" letter-spacing="-1" fill="#ffffff">{ini}</text></svg>')


def head(c):
    t = open(TPL).read()
    h = t[:t.index('</head>')]
    h = re.sub(r'<title>.*?</title>', f'<title>{e(c["title"])}</title>', h, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(c["desc"])}">', h)
    h = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(c["name"])}">', h)
    h = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(c["desc"])}">', h)
    fav = 'data:image/svg+xml,' + requests.utils.quote(mark(c).replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"'), safe='')
    h = re.sub(r'<link rel="icon" href="[^"]*">', f'<link rel="icon" href="{fav}">', h)
    v = c['vars']
    theme = (f':root{{--ink:{v["ink"]};--paper:{v.get("paper","#f4f2ee")};--stone:{v.get("stone","#e7e3dc")};'
             f'--accent:{c["accent"]};--accent-2:{v["accent2"]};--hilite:{v["hilite"]};--accent-text:{v["accent_text"]};'
             f'--accent-dark:{v["accent_dark"]};--on-accent:#ffffff;--on-accent-dark:#0d0f12}}</style>')
    h = re.sub(r':root\{--ink:[^}]*\}</style>', theme, h)
    assert 'noindex' in h
    return h + '</head>\n'


def body(c):
    tel, telh, mail = c['tel'], c['tel_h'], c['email']
    menu = '<a href="#diensten">Diensten</a><a href="#projecten">%s</a><a href="#over">Over ons</a><a href="#boeken">%s</a><a href="#contact">Contact</a>' % (e(c.get('proj_menu', 'Vakwerk')), e(c.get('book_menu', 'Afspraak')))
    facts = ''.join(f'<div><b>{e(b)}</b>{e(t)}</div>' for b, t in c['facts'])
    stats = ''.join(f'<div class="r up"{f" style=\"--d:{i*0.1}s\"" if i else ""}><b>{e(b)}</b><span>{e(t)}</span></div>' for i, (b, t) in enumerate(c['facts']))
    svcs = ''
    for i, s in enumerate(c['services']):
        d = f' style="--d:{i*0.1}s"' if i else ''
        svcs += (f'<a href="#contact" class="r up"{d}><img src="{img(s["img"], 1100)}" alt="{e(s["title"])}"><span class="go">{ARROW}</span>'
                 f'<div class="txt"><span class="num">0{i+1}</span><h3>{e(s["title"])}</h3><p>{e(s["text"])}</p></div></a>')
    svl = ''.join(f'<div class="r up"{f" style=\"--d:{i*0.08:.2f}s\"" if i else ""}><b>{e(b)}</b>{e(t)}</div>' for i, (b, t) in enumerate(c['svc_list']))
    gal = ''
    for i, (g, cls) in enumerate(zip(c['gallery'], 'abcde')):
        d = [0, 0.08, 0.16, 0, 0.08][i]
        ds = f' style="--d:{d}s"' if d else ''
        gal += f'<button class="{cls} r up"{ds} aria-label="Foto vergroten"><img src="{img(g, 1300)}" alt="{e(c.get("gal_alt","Vakwerk"))}"></button>'
    about = ''.join(f'<p class="body r up" style="--d:{0.2+i*0.05:.2f}s">{e(p)}</p>' for i, p in enumerate(c['about']))
    steps = ''.join(f'<div class="step r up"{f" style=\"--d:{i*0.08:.2f}s\"" if i else ""}><span class="n">0{i+1}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(c['steps']))
    revs = ''.join(f'<div class="review r up"{f" style=\"--d:{i*0.08:.2f}s\"" if i else ""}><span class="q" aria-hidden="true">&ldquo;</span><p>{e(t)}</p><b>Naam klant · plaats</b></div>' for i, t in enumerate(c['reviews']))
    perks = ''.join(f'<div>{CHECK}<span>{e(p)}</span></div>' for p in c['perks'])
    chips = ''.join(f'<button type="button" class="chip" data-g="svc" aria-pressed="{"true" if i == 0 else "false"}">{e(x)}</button>' for i, x in enumerate(c['chips']))
    opts = ''.join(f'<option>{e(x)}</option>' for x in c['chips'] + ['Iets anders'])
    fsvc = ''.join(f'<a href="#diensten">{e(s["title"])}</a>' for s in c['services']) + f'<a href="#diensten">{e(c["facts"][0][0])}</a>'
    area = c['area_html']
    closed = c.get('closed', '[0, 6]')
    slots = c.get('slots', '["08:00", "09:30", "11:00", "13:00", "14:30", "16:00"]')
    tpl = open(TPL).read()
    tail_script = tpl[tpl.rindex('<div class="lb" id="lb"'):]
    book_js = re.search(r'<script>\(function\(\)\{var b=document.getElementById\(\'bk\'\).*?</script>', tpl, re.S).group(0)
    book_js = re.sub(r'c=\[[^\]]*\]', 'c=' + closed, book_js)
    book_js = re.sub(r'S=\[[^\]]*\]', 'S=' + slots, book_js)
    fw = c.get('fword_vw', 10.0)

    return f'''<body class="t-modern">

<div class="progress" aria-hidden="true"></div>
<div class="demo-bar"><strong>Voorbeeld</strong> van een nieuwe website, speciaal gemaakt voor {e(c["name"])}. Vrijblijvend.</div>

<header class="nav" id="nav">
  <div class="wrap in">
    <a href="#top" class="brand" aria-label="{e(c["name"])}, naar boven">{mark(c)}<span><b>{e(c["brand"])}</b><small>{e(c["brand_sub"])}</small></span></a>
    <nav class="menu" aria-label="Hoofdmenu">{menu}</nav>
    <a href="#boeken" class="btn btn-light">{e(c["cta"])} {ARROW}</a>
    <button class="burger" id="burger" aria-label="Menu openen"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 8h16M4 16h16"/></svg></button>
  </div>
</header>
<div class="mobile-menu" id="mmenu">
  <button class="burger close" id="mclose" aria-label="Menu sluiten"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
  {menu}
  <a href="tel:{tel}" class="btn btn-light" style="margin-top:2rem;font-size:1rem">Bel {telh}</a>
</div>

<main id="top">
<section class="hero">
  <img class="hero-bg r zoom" src="{img(c["hero"], 1800)}" alt="{e(c["hero_alt"])}" style="object-position:{c.get("hero_pos","center")}">
  <div class="wrap">
    <div>
      <p class="eyebrow r" style="--d:.15s"><i class="dot"></i>{e(c["eyebrow"])} <span aria-hidden="true">-&gt;</span></p>
      <h1 class="r" style="--d:.25s"><span>{e(c["h1a"])}</span><span>{c["h1b"]}</span></h1>
      <p class="lead r" style="--d:.35s">{e(c["lead"])}</p>
      <div class="ctas">
        <a href="#boeken" class="btn btn-light r up" style="--d:.5s">{e(c["cta"])}</a>
        <a href="#diensten" class="link r up" style="--d:.6s">Bekijk de diensten {ARROW}</a>
      </div>
    </div>
  </div>
  <div class="hero-foot">
    <div class="wrap">
      <div class="facts r up" style="--d:.75s">{facts}</div>
      <a href="#intro" class="scroll r" style="--d:.85s">Scroll verder <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a>
    </div>
  </div>
</section>

<section class="sec intro" id="intro">
  <div class="wrap">
    <div class="grid">
      <div>
        <span class="label r">Over {e(c["brand"])}</span>
        <h2 class="h2 r" style="--d:.1s">{e(c["intro_h2"])} <span class="soft">{e(c["intro_soft"])}</span></h2>
      </div>
      <p class="big r up" style="--d:.2s">{e(c["intro_big"])} <span>{e(c["intro_span"])}</span></p>
    </div>
    <div class="stats">{stats}</div>
  </div>
</section>

<section class="sec services" id="diensten">
  <div class="wrap">
    <div class="head-row">
      <div>
        <span class="label r">Diensten</span>
        <h2 class="h2 r" style="--d:.1s">{c.get("svc_h2", "Wat we<br>voor u doen.")}</h2>
      </div>
      <p class="sub r up" style="--d:.2s">{e(c["svc_sub"])}</p>
    </div>
    <div class="svc">{svcs}</div>
    <div class="svc-list">{svl}</div>
  </div>
</section>

<section class="sec projects" id="projecten" style="padding-top:clamp(5rem,9vw,8.5rem)">
  <div class="wrap">
    <div class="head-row">
      <div>
        <span class="label r">{e(c.get("proj_menu", "Vakwerk"))}</span>
        <h2 class="h2 r" style="--d:.1s">{e(c["proj_h2"])}</h2>
      </div>
      <a href="#boeken" class="link r up" style="--d:.2s">{e(c["proj_link"])} {ARROW}</a>
    </div>
    <div class="pgrid">{gal}</div>
  </div>
</section>

<section class="sec about" id="over">
  <div class="wrap">
    <div class="grid">
      <div class="pic r zoom"><img src="{img(c["about_img"], 1200)}" alt="{e(c["name"])}" style="object-position:{c.get("about_pos","center")}"></div>
      <div>
        <span class="label r">Over ons</span>
        <h2 class="h2 r" style="--d:.1s">{e(c["about_h2"])}</h2>
        {about}
        <div class="sign r up" style="--d:.35s"><span class="av">{e(c["initials"])}</span><div><b>{e(c["sign"])}</b><span>{e(c["name"])}</span></div></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="werkwijze">
  <div class="wrap">
    <span class="label r">Werkwijze</span>
    <h2 class="h2 r" style="--d:.1s">{e(c.get("steps_h2", "Zo werken we."))}</h2>
    <div class="steps">{steps}</div>
  </div>
</section>

<section class="sec reviews" style="padding-top:0">
  <div class="wrap">
    <span class="label r">Ervaringen</span>
    <h2 class="h2 r" style="--d:.1s">Wat klanten zeggen.</h2>
    <div class="row">{revs}</div>
  </div>
</section>

<section class="cta r up">
  <img src="{img(c["cta_img"], 1800)}" alt="">
  <span class="label" style="color:rgba(255,255,255,.6)">{e(c["cta_label"])}</span>
  <h2 class="h2">{e(c["cta_h2"])}</h2>
  <p>Of bel {telh}.</p>
  <div class="ctas">
    <a href="#boeken" class="btn btn-light">{e(c["cta"])}</a>
    <a href="tel:{tel}" class="link">Of bel direct {telh} {ARROW}</a>
  </div>
</section>

<section class="sec booking" id="boeken">
  <div class="wrap">
    <div class="bk">
      <div>
        <span class="label r">{e(c["book_label"])}</span>
        <h2 class="h2 r" style="--d:.1s">{e(c["book_h2"])}</h2>
        <p class="sub r up" style="--d:.2s">{e(c["book_sub"])}</p>
        <div class="perks r up" style="--d:.25s">{perks}</div>
      </div>
      <form class="box r up" id="bk" style="--d:.15s">
        <p class="step-t">1. {e(c.get("chip_t", "Wat moet er gebeuren"))}</p><div class="chips">{chips}</div>
        <p class="step-t">2. Dag</p><div class="chips days"></div>
        <p class="step-t">3. Tijd</p><div class="chips times"></div>
        <p class="step-t">4. Uw gegevens</p>
        <div class="who"><input required placeholder="Naam" aria-label="Naam"><input type="tel" required placeholder="Telefoon" aria-label="Telefoon"></div>
        <div class="go"><span class="sum"></span><button class="btn btn-dark">Afspraak vastleggen {ARROW}</button></div>
        <div class="done">Dit is een voorbeeld. Op de echte website komt de afspraak direct in uw agenda en krijgt de klant automatisch een bevestiging.</div>
      </form>
    </div>
  </div>
  {book_js}
</section>
<section class="sec contact" id="contact">
  <div class="wrap">
    <div class="grid">
      <div>
        <span class="label r">Contact</span>
        <h2 class="h2 r" style="--d:.1s">{c.get("contact_h2", "Vraag of offerte?<br>Neem contact op.")}</h2>
        <p class="sub r up" style="--d:.2s">{e(c.get("contact_sub", "Bel, mail of plan online. U hoort snel van ons."))}</p>
        <div class="cinfo r up" style="--d:.25s"><a href="tel:{tel}"><span>Telefoon</span><b>{telh}</b></a><a href="mailto:{mail}"><span>E-mail</span><b>{mail}</b></a><div><span>{e(c.get("area_t", "Werkgebied"))}</span><b>{area}</b></div></div>
      </div>
      <form class="r up" style="--d:.15s" onsubmit="event.preventDefault();this.querySelector('.send small').textContent='Dit is een voorbeeld: het formulier verstuurt nog niets.'">
        <label>Naam<input required placeholder="Uw naam"></label>
        <label>Telefoon<input type="tel" placeholder="06 ..."></label>
        <label class="full">E-mail<input type="email" required placeholder="naam@voorbeeld.nl"></label>
        <label class="full">Waar gaat het om?<select>{opts}</select></label>
        <label class="full">Omschrijving<textarea placeholder="{e(c.get("textarea", "Wat wilt u laten doen?"))}"></textarea></label>
        {'' if c.get('no_upload') else '<label class="file full"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3M12 4v12M7 9l5-5 5 5"/></svg>Foto\'s toevoegen (optioneel)<input type="file" accept="image/*" multiple></label>'}
        <div class="send"><small>Wij reageren binnen een werkdag.</small><button class="btn btn-dark">Verstuur aanvraag {ARROW}</button></div>
      </form>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <div class="f-top">
      <div>
        <h2 class="h2">{e(c["h1a"])}</h2>
        <a href="#boeken" class="btn btn-light">{e(c["cta"])} {ARROW}</a>
      </div>
      <div class="f-col"><h4>Diensten</h4>{fsvc}</div>
      <div class="f-col"><h4>Bedrijf</h4><a href="#projecten">{e(c.get("proj_menu", "Vakwerk"))}</a><a href="#over">Over ons</a><a href="#boeken">{e(c.get("book_menu", "Afspraak"))}</a><a href="#werkwijze">Werkwijze</a></div>
      <div class="f-col"><h4>Contact</h4><a href="tel:{tel}">{telh}</a><a href="mailto:{mail}">{mail}</a></div>
    </div>
    <div class="f-word" aria-hidden="true">{mark(c)}<span style="font-size:min(15rem,15.5vw,{fw}vw)">{e(c["brand"])}</span></div>
  </div>
  <div class="f-bot"><div class="wrap" style="display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap"><span>© 2026 {e(c["name"])}</span><span>{e(c["city"])}</span></div></div>
</footer>

<div class="callbar">
  <a href="tel:{tel}" class="btn btn-dark">Bel {telh}</a>
  <a href="#boeken" class="btn btn-light">{e(c.get("book_menu", "Afspraak"))}</a>
</div>

{tail_script}'''


def build(c):
    out = f'/mnt/files/suerte/demos/{c["slug"]}'
    os.makedirs(out, exist_ok=True)
    doc = head(c) + body(c)
    open(f'{out}/index.html', 'w').write(doc)
    return f'{out}/index.html', len(doc)

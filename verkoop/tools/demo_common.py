"""Gedeelde helpers voor demo-configs: kleuren, stappen, boekteksten, mk() en Unsplash-lijsten."""
import colorsys
U = lambda pid: f'https://images.unsplash.com/photo-{pid}?w=1800&q=80&fm=jpg&fit=max'

def _shade(h, l_mul=1.0, s_mul=1.0, l_set=None):
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
    hh, l, s = colorsys.rgb_to_hls(r, g, b)
    l = l_set if l_set is not None else min(1, l * l_mul)
    r, g, b = colorsys.hls_to_rgb(hh, l, min(1, s * s_mul))
    return '#%02x%02x%02x' % (int(r * 255), int(g * 255), int(b * 255))

STEPS = {
    'bouw': [('Contact', 'Bel, mail of plan online.'), ('Opname', 'We bekijken de situatie bij u.'), ('Offerte', 'Een duidelijke prijs vooraf.'), ('Uitvoering', 'Vakkundig gedaan en netjes opgeleverd.')],
    'salon': [('Afspraak', 'Online, per telefoon of app.'), ('Advies', 'We bespreken wat bij je past.'), ('Behandeling', 'Met tijd en aandacht.'), ('Nazorg', 'Tips om het resultaat lang mooi te houden.')],
    'garage': [('Afspraak', 'Online of telefonisch.'), ('Werkplaats', 'Keuring, onderhoud of reparatie.'), ('Uitleg', 'Wat er is gedaan en waarom.'), ('Klaar', 'Een eerlijke rekening.')],
}
BOOK = {
    'bouw': ('Online afspraak', 'Plan een opname of advies online.', 'Kies wat er moet gebeuren en wanneer het u uitkomt. U krijgt direct een bevestiging.'),
    'salon': ('Online afspraak', 'Boek je afspraak online.', 'Kies je behandeling en een moment dat je uitkomt. Je krijgt direct een bevestiging.'),
    'garage': ('Online afspraak', 'Plan APK of onderhoud online.', 'Kies wat er moet gebeuren en wanneer het u uitkomt. U krijgt direct een bevestiging.'),
}

def mk(sector='bouw', **c):
    a = c['accent']
    c.setdefault('vars', dict(ink=_shade(a, l_set=0.07), accent2=_shade(a, 0.8), hilite=_shade(a, l_set=0.88),
                              accent_text=_shade(a, 0.95), accent_dark=_shade(a, l_set=0.72)))
    c.setdefault('steps', STEPS[sector])
    lab, h2, sub = BOOK[sector]
    c.setdefault('book_label', lab); c.setdefault('book_h2', h2); c.setdefault('book_sub', sub)
    if sector == 'salon':
        c.setdefault('chip_t', 'Wat wil je'); c.setdefault('textarea', 'Wat wil je laten doen?'); c.setdefault('no_upload', True)
        c.setdefault('contact_sub', 'Bel, app of plan online. Je hoort snel van ons.'); c.setdefault('contact_h2', 'Een vraag?<br>Neem contact op.')
        c.setdefault('closed', '[0, 1]'); c.setdefault('slots', '["09:00", "10:30", "12:00", "13:30", "15:00", "16:30"]')
    rv = c.pop('rv', ('een behandeling', 'het resultaat') if sector == 'salon' else ('het werk', 'de service'))
    c.setdefault('reviews', [f'Plek voor een ervaring van een klant over {rv[0]}.', f'Plek voor een ervaring van een klant over {rv[1]}.',
                             'Op deze plek komen uw klantervaringen, bijvoorbeeld uw Google-reviews.'])
    c.setdefault('cta_img', c['hero'])
    c.setdefault('gal_alt', 'Sfeerbeeld')
    c.setdefault('proj_link', 'Plan een afspraak')
    c.setdefault('cta', 'Afspraak maken')
    c.setdefault('name', c['brand'])
    c.setdefault('sign', c['name'])
    return c

BARBER = ['1585747860715-2ba37e788b70', '1503951914875-452162b0f3f1', '1781455793310-8427c96454c7', '1621605815971-fbc98d665033']
HAIR = ['1634449571010-02389ed0f9b0', '1580618672591-eb180b1a973f', '1761839256791-6a93f89fb8b0', '1595475884562-073c30d45670']
GARAGE = ['1702146713858-8e7d1cc29fe8', '1676018366904-c083ed678e60', '1771340012319-0b4fca008b54', '1599256872237-5dcc0fbe9668']
PLUMB = ['1676210134190-3f2c0d5cf58d', '1676210134188-4c05dd172f89', '1620653713380-7a34b773fef8', '1732660513320-a6b489f3fece']
BATH = ['1584622650111-993a426fbf0a', '1631889993959-41b4e9c6e3c5', '1771681278369-e2a5480b8c29']
ROOF = ['1654531015087-8cc3d04d1b2d', '1677945451878-de79f98149c9', '1601651545102-82b9d8a27ef0']
PAINT = ['1786295866839-d17f879c65cd', '1786295866816-89841e942221']
ELEC = ['1758101755915-462eddc23f57', '1635335874521-7987db781153', '1660330589693-99889d60181e']
DRIVE = ['1527593167147-e9c94a5883e6', '1611508106567-6218ae6c5f6a', '1515086828834-023d61380316', '1588192754695-ea55aef5117f', '1636012474705-b91610743811', '1613771750144-9f2177c60fb0']
CLASSIC = ['1444012830796-83db7e1db0d3', '1534093607318-f025413f49cb', '1474039369477-5e74ff1f0e57']


STEPS['zorg'] = [('Aanmelden', 'Online of telefonisch, ook zonder verwijzing.'), ('Intake', 'Onderzoek en een helder plan.'), ('Behandeling', 'Gericht op uw klacht en doel.'), ('Evaluatie', 'We kijken samen naar het resultaat.')]
BOOK['zorg'] = ('Online afspraak', 'Plan uw afspraak online.', 'Kies het soort afspraak en een moment dat u uitkomt. U krijgt direct een bevestiging.')
STEPS['schoon'] = [('Aanvraag', 'Bel, mail of plan online.'), ('Opname', 'We bekijken wat er moet gebeuren.'), ('Offerte', 'Een duidelijke prijs vooraf.'), ('Schoon', 'Vakkundig en op de afgesproken tijd.')]
BOOK['schoon'] = ('Online afspraak', 'Plan een opname of offerte online.', 'Kies wat er schoon moet en wanneer het u uitkomt. U krijgt direct een bevestiging.')

CLEAN = ['1482449609509-eae2a7ea42b7', '1563453392212-326f5e854473', '1627905646269-7f034dcc5738', '1497366754035-f200968a6e72', '1781637590564-01c65dbf2039', '1581578731548-c64695cc6952']
BEAUTY = ['1717160675158-fdd75b8595cf', '1741934023052-26baf5535088', '1683408640631-2c99fff964d7', '1595871151608-bc7abd1caca3', '1785852790570-0d2858068c70', '1611169035510-f9af52e6dbe2']
CURLY = ['1729106719547-2c6f565313ba', '1712641966810-611ff1503c6d', '1783512785019-8bcb76a68d5a', '1619718633303-3e73266c5b6c', '1709675154074-d33d811cd553']
ELEC2 = ['1646640381839-02748ae8ddf0', '1751486289945-989724789188', '1717096945404-e6f12be85849']
PAINT2 = '1777984947115-05de206fd91d'


def zorg(**c):
    c.setdefault('cta', 'Afspraak maken'); c.setdefault('proj_link', 'Plan een afspraak')
    c.setdefault('chip_t', 'Waarvoor komt u'); c.setdefault('textarea', 'Waar heeft u last van?'); c.setdefault('no_upload', True)
    c.setdefault('contact_h2', 'Een vraag?<br>Neem contact op.'); c.setdefault('rv', ('de behandeling', 'het herstel'))
    return mk('zorg', **c)


def schoon(**c):
    c.setdefault('cta', 'Offerte aanvragen'); c.setdefault('proj_link', 'Vraag een offerte aan'); c.setdefault('rv', ('het resultaat', 'de service'))
    return mk('schoon', **c)



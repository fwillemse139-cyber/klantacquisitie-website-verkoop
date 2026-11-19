import json,sys,re,urllib.parse
meta=json.load(open('/mnt/files/suerte/scan/meta.json'))
VIS=['lorem ipsum','dolor sit amet','consectetur adipiscing','john doe','jane doe','@example\\.com','info@example\\.com','click here to change','tekst veranderen','your company name','123-456-7890','\\+1[- ]?\\(?\\d{3}','construction template','dummy text']
HID=re.compile(r'hello-world|hallo-wereld|sample-page|voorbeeld-pagina|uncategorized|/author/|/20\d\d/|privacy|cookie|\?p=1|/tag/|/feed|disclaimer|voorwaarden',re.I)
BIG=re.compile(r'westinghouse|rovasta|jurriens|redbetonbouw|dmn|wilms|leenpost|bandencity|quickpaint|airco2go|schipperkozijnen|newton|beerselektro|lohmann|karholding|vanlochem',re.I)
rows=[]
for f in sys.argv[1:]:
    for l in open(f):
        r=json.loads(l)
        if BIG.search(r['site']): continue
        sc=0; best=None
        home=(r.get('final') or r['site']).rstrip('/')
        for h in r['hits']:
            if h['m']=='\\+1[- ]?\\(?\\d{3}' and 'U+' in h['ctx']: continue
            if h['m'] in VIS:
                u=h['url'].rstrip('/')
                if HID.search(u): w=0.5
                elif u==home: w=3
                else: w=2
            elif h['m'] in ('hallo wereld','hello world!','voorbeeldpagina','sample page'): w=0.5
            else: continue
            if not best or w>best[0]: best=(w,h)
            sc=max(sc,w)
        if sc==0: continue
        m=meta.get(r['site'],[None,'?','', '', ''])
        em=[e for e in r.get('emails',[]) if not re.search(r'@\d|jquery|bootstrap|aos@|wght@|example|voorbeeld|cpanel|knsmedia|digibouz|bsconnect|mikado|email\.nl',e)]
        rows.append((sc,m[1],r['site'],m[3],m[4],';'.join(em[:2]),';'.join(r.get('tels',[])[:1]),best[1]['url'][:80],re.sub(r'\s+',' ',best[1]['ctx'])[100:260]))
rows.sort(key=lambda x:-x[0])
for x in rows: print(' | '.join(str(y) for y in x))

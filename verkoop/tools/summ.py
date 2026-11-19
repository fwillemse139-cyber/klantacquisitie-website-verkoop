import json,sys,re
STRONG=['lorem ipsum','dolor sit amet','consectetur adipiscing','john doe','jane doe','@example\\.com','info@example\\.com','click here to change','tekst veranderen','your company name','uw bedrijfsnaam','123-456-7890','\\+1[- ]?\\(?\\d{3}','construction template','dummy text','hallo wereld','hello world!','voorbeeldpagina','sample page']
for f in sys.argv[1:]:
    for l in open(f):
        r=json.loads(l)
        hs=[h for h in r['hits'] if h['m'] in STRONG]
        if not hs: continue
        ms=sorted(set(h['m'] for h in hs))
        print('##',r['site'],'| pages',r['pages'],'|',','.join(ms),'|',';'.join(r.get('emails',[])[:3]),'|',';'.join(r.get('tels',[])[:2]))
        for h in hs[:1]: print('   ',h['url'][:90],'::',re.sub(r'\s+',' ',h['ctx'])[:200])

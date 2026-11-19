import json, re, sys, requests, urllib.parse, time
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36','Accept-Language':'nl-NL,nl;q=0.9'}
MARK=[r'lorem ipsum',r'dolor sit amet',r'consectetur adipiscing',r'john doe',r'jane doe',r'info@example\.com',r'@example\.com',r'click here to change',r'tekst veranderen',r'hallo wereld',r'hello world!',r'voorbeeldpagina',r'sample page',r'just another wordpress site',r'nog een wordpress',r'your company name',r'uw bedrijfsnaam',r'123-456-7890',r'\+1[- ]?\(?\d{3}',r'construction template',r'demo content',r'placeholder tekst',r'dummy text']
def clean(h):
    h=re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>',' ',h)
    return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h))
def get(u):
    try:
        t0=time.time()
        with requests.get(u,headers=UA,timeout=(6,8),allow_redirects=True,stream=True) as r:
            if r.status_code!=200 or 'html' not in r.headers.get('content-type',''): return None,None
            buf=b''
            for ch in r.iter_content(32768):
                buf+=ch
                if len(buf)>300000 or time.time()-t0>15: break
            return r.url, buf.decode(r.encoding or 'utf-8','ignore')
    except Exception: pass
    return None, None
def probe(site):
    out={'site':site,'hits':[],'pages':0}
    u0,h=get(site)
    if not h: out['err']='down'; return out
    host=urllib.parse.urlparse(u0).netloc
    out['final']=u0
    links=set()
    for m in re.findall(r'href=["\']([^"\'#]+)',h):
        a=urllib.parse.urljoin(u0,m); p=urllib.parse.urlparse(a)
        if p.netloc==host and not re.search(r'\.(jpg|jpeg|png|gif|webp|pdf|svg|css|js|zip|xml)(\?|$)',p.path,re.I) and 'wp-json' not in a and 'feed' not in p.path:
            links.add(a.split('?')[0])
    for s in ['/sitemap.xml','/wp-sitemap.xml','/sitemap_index.xml','/page-sitemap.xml','/post-sitemap.xml']:
        try:
            r=requests.get(urllib.parse.urljoin(u0,s),headers=UA,timeout=8)
            if r.status_code==200 and '<loc>' in r.text:
                locs=re.findall(r'<loc>\s*([^<\s]+)',r.text)
                for l in locs[:40]:
                    if l.endswith('.xml'):
                        try:
                            r2=requests.get(l,headers=UA,timeout=8); links.update(x for x in re.findall(r'<loc>\s*([^<\s]+)',r2.text)[:80] if not x.endswith('.xml') and not re.search(r'\.(jpg|png|webp|jpeg)$',x))
                        except Exception: pass
                    else: links.add(l)
        except Exception: pass
    for s in ['/?p=1','/sample-page/','/voorbeeld-pagina/']: links.add(urllib.parse.urljoin(u0,s))
    pages=[(u0,h)]
    ls=[l for l in sorted(links,key=len) if l.rstrip('/')!=u0.rstrip('/')][:24]
    with ThreadPoolExecutor(8) as px:
        for uu,hh in px.map(get,ls):
            if hh: pages.append((uu,hh))
    out['pages']=len(pages)
    seen=set()
    for uu,hh in pages:
        t=clean(hh); tl=t.lower()
        title=re.search(r'(?is)<title[^>]*>(.*?)</title>',hh); title=title.group(1).strip()[:120] if title else ''
        for mk in MARK:
            for m in re.finditer(mk,tl):
                k=(mk,uu)
                if k in seen: break
                seen.add(k)
                out['hits'].append({'m':mk,'url':uu,'title':title,'ctx':t[max(0,m.start()-140):m.end()+140]})
                break
    hh=h
    out['emails']=sorted(set(e.lower() for e in re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+',' '.join(x[1][:300000] for x in pages[:6])) if not re.search(r'\.(png|jpg|webp|gif)$|example|sentry|wixpress|domain\.|email\.com|yourmail',e,re.I)))[:8]
    out['tels']=sorted(set(re.findall(r'href=["\']tel:([^"\']+)',' '.join(x[1] for x in pages[:6]))))[:5]
    return out
if __name__=='__main__':
    from concurrent.futures import as_completed
    sites=[l.strip() for l in open(sys.argv[1]) if l.strip()]
    done=set()
    try:
        for l in open(sys.argv[2]): done.add(json.loads(l)['site'])
    except Exception: pass
    sites=[x for x in sites if x not in done]
    outf=open(sys.argv[2],'a')
    with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 10) as ex:
        fs=[ex.submit(probe,x) for x in sites]
        for f in as_completed(fs):
            try: r=f.result()
            except Exception as e: continue
            outf.write(json.dumps(r,ensure_ascii=False)+'\n'); outf.flush()
    print('DONE',flush=True)

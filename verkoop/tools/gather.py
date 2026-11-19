import json, re, sys, os, requests, urllib.parse, hashlib, io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36','Accept-Language':'nl-NL,nl;q=0.9'}
STOCK=re.compile(r'dmtmpl|pexels|unsplash|shutterstock|adobestock|istock|getty|depositphotos|freepik|pixabay|dreamstime|stock|placeholder|dummy|demo|sample|avatar|gravatar|logo|icon|favicon|sprite|flag|payment|whatsapp|facebook|instagram|google|badge|keurmerk|review|trustpilot|kiyoh|cropped-|banner-?bg|pattern|bg-|background|themes/|plugins/|elementor/assets|revslider/assets|wp-includes',re.I)
def clean(h):
    h=re.sub(r'(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>',' ',h)
    return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',h)).strip()
class R: pass
def get(u,t=15,cap=3000000):
    import time
    try:
        t0=time.time()
        with requests.get(u,headers=UA,timeout=(6,8),stream=True) as r:
            if r.status_code!=200: return None
            buf=b''
            for ch in r.iter_content(65536):
                buf+=ch
                if len(buf)>cap or time.time()-t0>t: return None
            o=R(); o.content=buf; o.url=r.url; o.headers=r.headers; o.text=buf.decode(r.encoding or 'utf-8','ignore'); return o
    except Exception: pass
def gather(site, outdir, pages):
    os.makedirs(outdir,exist_ok=True)
    texts=[]; imgs=[]
    for u in pages:
        r=get(u)
        if not r or 'html' not in r.headers.get('content-type',''): continue
        h=r.text
        texts.append({'url':r.url,'title':(re.search(r'(?is)<title[^>]*>(.*?)</title>',h) or [None,''])[1].strip()[:150],'text':clean(h)[:9000]})
        cand=[]
        for m in re.finditer(r'<img[^>]+>',h,re.I):
            tag=m.group(0)
            ss=re.search(r'srcset=["\']([^"\']+)',tag)
            src=None
            if ss:
                parts=[p.strip().split(' ') for p in ss.group(1).split(',') if p.strip()]
                def w(p):
                    try: return int(p[1].rstrip('w'))
                    except Exception: return 0
                parts.sort(key=w); src=parts[-1][0]
            if not src:
                s2=re.search(r'(?:data-src|data-lazy-src|src)=["\']([^"\']+)',tag); src=s2.group(1) if s2 else None
            if src: cand.append(src)
        cand+=re.findall(r'url\(["\']?([^"\')]+\.(?:jpe?g|png|webp))',h,re.I)
        for c in cand:
            a=urllib.parse.urljoin(r.url,c.replace('&amp;','&'))
            if a.startswith('data:') or a.lower().endswith('.svg'): continue
            imgs.append(a)
    seen=set(); res=[]
    uniq=[]
    for a in imgs:
        k=re.sub(r'-\d+x\d+(?=\.\w+$)','',a.split('?')[0])
        if k in seen: continue
        seen.add(k); uniq.append(a)
    def dl(a):
        if STOCK.search(a.split('?')[0]): return None
        r=get(a,20)
        if not r or len(r.content)<25000: return None
        try:
            im=Image.open(io.BytesIO(r.content)); w,h=im.size
        except Exception: return None
        if w<500 or h<350: return None
        return (a,w,h,r.content)
    with ThreadPoolExecutor(6) as ex: got=[x for x in ex.map(dl,uniq[:45]) if x]
    for i,(a,w,h,b) in enumerate(got[:28]):
        fn=os.path.join(outdir,'%02d.img'%i); open(fn,'wb').write(b)
        res.append({'i':i,'src':a,'w':w,'h':h,'kb':len(b)//1024})
    json.dump({'site':site,'texts':texts,'imgs':res},open(os.path.join(outdir,'gather.json'),'w'),ensure_ascii=False)
    return len(texts),len(res)
if __name__=='__main__':
    jobs=json.load(open(sys.argv[1]))
    def one(j):
        if os.path.exists('/mnt/files/suerte/img5/'+j['slug']+'/gather.json'): return j['slug']+' skip'
        try: return '%s %s'%(j['slug'],gather(j['site'],'/mnt/files/suerte/img5/'+j['slug'],j['pages']))
        except Exception as ex: return 'FAIL %s %r'%(j['slug'],ex)
    with ThreadPoolExecutor(3) as ex:
        for x in ex.map(one,jobs): print(x,flush=True)
    print('DONE',flush=True)

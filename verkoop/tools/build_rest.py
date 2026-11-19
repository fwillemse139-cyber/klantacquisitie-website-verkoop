import sys, os, gc, importlib.util
sys.path.insert(0, '/mnt/files/suerte/tools')
import gen_demo
MW = int(os.environ.get('MW', '0')); Q = int(os.environ.get('Q', '0'))
if MW or Q:
    orig = gen_demo.img
    def img(src, maxw=1600, q=72):
        return orig(src, min(maxw, MW) if MW else maxw, Q or q)
    gen_demo.img = img
s = importlib.util.spec_from_file_location('cfg', sys.argv[1]); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
want = set(sys.argv[2:])
for c in m.CONFIGS:
    if want and c['slug'] not in want: continue
    try:
        gen_demo.build(c)
        p = '/mnt/files/suerte/demos/%s/index.html' % c['slug']
        print(c['slug'], os.path.getsize(p), flush=True)
    except Exception as ex:
        print('FAIL', c['slug'], repr(ex), flush=True)
    getattr(gen_demo, '_cache', {}).clear() if isinstance(getattr(gen_demo, '_cache', None), dict) else None
    gc.collect()
print('DONE', flush=True)

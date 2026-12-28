import sys,time,pathlib
from playwright.sync_api import sync_playwright
def open_page(p):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('console',lambda m:print('LOG',m.text[:200])); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///home/claude/michelangelo/index.html'); pg.evaluate("Promise.all(['800 100px Bric','700 40px DMS','500 40px DMS','600 40px DMS'].map(f=>document.fonts.load(f)))"); return b,pg
if __name__=='__main__':
    with sync_playwright() as p:
        b,pg=open_page(p)
        for t in map(float,sys.argv[1:]):
            s=time.time(); pg.evaluate(f'seek({t})'); pg.screenshot(path=f'/tmp/look/f{t:05.2f}.jpg',type='jpeg',quality=92); print(t,round(time.time()-s,2))
        b.close()

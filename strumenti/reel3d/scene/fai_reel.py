#!/usr/bin/env python3
"""Costruisce un reel della serie "Scene di studio".
  python3 fai_reel.py <nome> --prova 0 1.5 3      fotogrammi di prova in lavoro/<nome>/prova.jpg
  python3 fai_reel.py <nome>                      video + copertina: ../../../reel/scena-<nome>.mp4, ../../../copertine/scena-<nome>.jpg
Il file della scena e' scene/<nome>.js. Serve: npm i (esbuild, three), playwright con Chromium, ffmpeg, numpy, pillow."""
import sys,os,subprocess,io,pathlib,shutil
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
Q=pathlib.Path(__file__).resolve().parent; RAD=Q.parents[2]; FPS=30; SR=48000
def apri(p,nome):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('ERRORE',e)); pg.on('console',lambda m:m.type=='error' and print('LOG',m.text[:300]))
    pg.goto(f'file://{Q}/lavoro/{nome}/index.html'); pg.evaluate("Promise.all(['800 100px Bric','700 46px DMS'].map(f=>document.fonts.load(f)))"); return b,pg
def prepara(nome):
    d=Q/'lavoro'/nome; d.mkdir(parents=True,exist_ok=True)
    subprocess.run(['npx','esbuild',f'scene/{nome}.js','--bundle','--minify',f'--outfile={d}/bundle.js','--log-level=error'],cwd=Q,check=True)
    (d/'index.html').write_text((Q/'index.html').read_text().replace('../../fonts',str(Q.parents[1]/'fonts'))); return d
def pezzo(a):
    nome,k,i0,i1=a; f=Q/'lavoro'/nome/f'p{k}.mp4'
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','16','-preset','veryfast','-threads','1',str(f)],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b,pg=apri(p,nome)
        for i in range(i0,i1): pg.evaluate(f'seek({i/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=94))
        b.close()
    ff.stdin.close(); assert ff.wait()==0; return str(f)
def suono(tipo):
    S=Q.parent/'big-ben'/'snd'
    t=lambda d:np.arange(int(SR*d))/SR
    wav={'tic':'tic','mattina':'clepsi_tocco_mattina','pomeriggio':'clepsi_tocco_pomeriggio','notifica':'clepsi_notifica','giornata':'clepsi_giornata_registrata'}
    if tipo in wav:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(S/(wav[tipo]+'.wav')),'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    elif tipo=='tonfo': u=t(.28); x=np.sin(2*np.pi*(72*u+16*(1-np.exp(-u*30))/15))*np.exp(-u*17)
    elif tipo=='colpo': u=t(.12); x=np.sin(2*np.pi*(190*u+10*(1-np.exp(-u*60))/20))*np.exp(-u*42)+.25*np.random.default_rng(1).normal(size=len(u))*np.exp(-u*160)
    elif tipo=='legno': u=t(.16); x=(np.sin(2*np.pi*620*u)+.5*np.sin(2*np.pi*1310*u))*np.exp(-u*55)
    elif tipo=='soffio': u=t(.75); n=np.random.default_rng(2).normal(size=len(u)); n=np.convolve(n,np.ones(24)/24,'same'); x=n*np.sin(np.pi*np.clip(u/.75,0,1))**2
    elif tipo=='crollo':
        x=np.zeros(int(SR*.9)); r=np.random.default_rng(5)
        for i in range(16): c=suono('colpo' if i%3 else 'tonfo'); o=int(SR*(.03+.5*(i/16)**1.2+.02*r.random())); n=min(len(c),len(x)-o); x[o:o+n]+=c[:n]*(1-i/22)
    elif tipo=='vibra': u=t(.5); x=np.sign(np.sin(2*np.pi*78*u))*.5*((u%.25)<.17)*1.0; x=np.convolve(x,np.ones(30)/30,'same')
    else: raise SystemExit(f'suono sconosciuto: {tipo}')
    x=np.asarray(x,np.float32); return x/np.abs(x).max()
def main():
    nome=sys.argv[1]; d=prepara(nome)
    if '--prova' in sys.argv:
        tt=[float(x) for x in sys.argv[sys.argv.index('--prova')+1:]]
        with sync_playwright() as p:
            b,pg=apri(p,nome); ims=[]
            for t in tt: pg.evaluate(f'seek({t})'); ims.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).resize((432,768)))
            b.close()
        n=min(5,len(ims)); r=-(-len(ims)//n); s=Image.new('RGB',(n*440,r*776),'#888'); [s.paste(im,((i%n)*440,(i//n)*776)) for i,im in enumerate(ims)]; s.save(d/'prova.jpg',quality=88); print(d/'prova.jpg'); return
    with sync_playwright() as p:
        b,pg=apri(p,nome); D=pg.evaluate('DURATA'); su=pg.evaluate('SUONI'); c=pg.evaluate('COPERTINA')
        pg.evaluate(f"seek({c['t']})"); pg.evaluate("""c=>{document.getElementById('testi').style.display='none';document.getElementById('marchio').style.opacity=0;const e=document.getElementById('cop');e.style.display='block';e.innerHTML=`<div style="position:absolute;left:70px;right:70px;top:300px"><div style="font:700 34px DMS;letter-spacing:.14em;text-transform:uppercase">Scene di studio</div><div style="font:800 ${c.px||118}px/.98 Bric;letter-spacing:-.035em;margin-top:26px">${c.html}</div></div>`}""",c)
        cop=RAD/'copertine'/f'scena-{nome}.jpg'; pg.screenshot(path=str(cop),type='jpeg',quality=94); b.close()
    N=round(D*FPS); P=os.cpu_count() or 2; g=[(nome,k,N*k//P,N*(k+1)//P) for k in range(P)]
    with ProcessPoolExecutor(P) as ex: pz=list(ex.map(pezzo,g))
    (d/'l.txt').write_text(''.join(f"file '{x}'\n" for x in pz))
    mix=np.zeros(int(SR*D),np.float32); cache={}
    for t,tipo,gain in su:
        x=cache.setdefault(tipo,suono(tipo)); i=int(t*SR); n=min(len(x),len(mix)-i)
        if n>0: mix[i:i+n]+=x[:n]*gain
    f=int(.06*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.tanh(mix*.95)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2',str(d/'a.wav')],input=mix.tobytes(),check=True)
    o=RAD/'reel'/f'scena-{nome}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(d/'l.txt'),'-i',str(d/'a.wav'),'-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(o)],check=True)
    print(o,cop,f'{D}s')
if __name__=='__main__': main()

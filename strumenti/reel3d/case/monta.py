"""Montaggio: camera a mano, testi nello stile di Clepsi, suoni, chiusura nera."""
import math,subprocess,io,sys,json
import numpy as np
from PIL import Image,ImageFilter
FPS=30; SR=48000; W,H=1080,1920; GIU=84 # la scena scende per lasciare posto al testo
def tempi(n):
    # per ogni casa: comparsa della frase, inizio del passaggio, casa pronta
    t=[]; x=0
    for i in range(n):
        if i==0: t.append((0,0,0)); x=1.75
        else: t.append((x,x+.42,x+.42+.87)); x=x+.42+.87+1.35
    fin=x+.05; return t,fin,fin+2.0,fin+3.7   # finale, nero, durata
CSS="""@font-face{font-family:Bric;src:url(FONT/bricolage-grotesque-latin-opsz.woff2);font-weight:200 800}@font-face{font-family:DMS;src:url(FONT/DMSans-variable.ttf);font-weight:100 1000}
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:transparent;-webkit-font-smoothing:antialiased}
.t{position:absolute;left:40px;right:40px;top:180px;text-align:center;font-family:Bric;font-weight:800;font-size:112px;line-height:1.02;letter-spacing:-.025em;color:#F6F5F1;white-space:nowrap}.t i{font-style:normal;color:#D4FF3A}.t small{display:block;font:500 44px/1.25 DMS;letter-spacing:0;margin-bottom:20px;color:#DEDCD5}.g{font-size:215px;line-height:.95;letter-spacing:-.04em}
.f{position:absolute;inset:0;background:#0A0A0B}"""
LOGO='<svg width="88" height="88" viewBox="0 0 22 22" style="display:block"><circle cx="11" cy="11" r="9.6" fill="none" stroke="#D4FF3A" stroke-width="1.6"/><path d="M11 1.4A9.6 9.6 0 0 0 11 20.6Z" fill="#D4FF3A"/></svg>'
FIN=f'<div class="f"><div style="position:absolute;left:0;right:0;top:620px;text-align:center;font:800 150px/1.04 Bric;letter-spacing:-.025em;color:#F6F5F1">Ogni sera<br><span style="color:#D4FF3A">due tap.</span></div><div style="position:absolute;left:0;right:0;top:1082px;display:flex;gap:28px;align-items:center;justify-content:center;font:800 88px/1 Bric;letter-spacing:-.02em;color:#F6F5F1">{LOGO}Clepsi</div><div style="position:absolute;left:0;right:0;top:1208px;text-align:center;font:500 38px DMS;color:#8d8c93">clepsi.it</div></div>'
def tavole(cfg,D,RAD):
    from playwright.sync_api import sync_playwright
    v=[f'<div class="t"><small>Il cliente</small>{c["testo"]}</div>' for c in cfg['case']]+[f'<div class="t">{cfg["finale"]}</div>',FIN,f'<div class="t" style="font-size:104px;top:290px">{cfg["copertina"]}</div>']; o=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':W,'height':H})
        for h in v:
            (D/'t.html').write_text('<meta charset="utf-8"><style>'+CSS.replace('FONT','file://'+str(RAD/'strumenti/fonts'))+'</style>'+h); g.goto('file://'+str(D/'t.html')); g.evaluate("Promise.all(['800 100px Bric','500 40px DMS'].map(f=>document.fonts.load(f)))"); g.wait_for_timeout(150)
            larg=g.evaluate("Math.max(0,...[...document.querySelectorAll('.t')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width}))"); assert larg<=1010,(larg,h[:80]); o.append(Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA'))
        b.close()
    return o
def foto(im):
    a=im.convert('RGB').resize((W,H),3).filter(ImageFilter.UnsharpMask(1.6,70,2)); x=np.asarray(a,np.float32)/255; g=np.asarray(a.resize((270,480)).filter(ImageFilter.GaussianBlur(7)).resize((W,H),2),np.float32)/255
    x=1-(1-x)*(1-np.clip(g-.72,0,1)*.4); return np.concatenate([x[1:GIU+1][::-1],x[:-GIU]])
def carica(D,CASE,NT):
    F=[Image.open(D/f'f{i}.png').convert('RGB') for i in range(len(CASE))]; w,h=F[0].size; y0,y1=round(h*.1)+2,round(h*.8)-2
    def su(base,n): p=Image.open(D/f'{n}.png').convert('RGB'); o=base.copy(); m=Image.new('L',(w,h),0); a=np.zeros((h,w),np.uint8); a[y0:y1]=255; r=14; a[y0:y0+r]=np.linspace(0,255,r)[:,None]; a[y1-r:y1]=np.linspace(255,0,r)[:,None]; o.paste(p,(0,0),Image.fromarray(a)); return o
    return [foto(x) for x in F],[[foto(su(F[i],f't{i}_{q}')) for q in range(NT)] for i in range(len(CASE)-1)],[foto(su(F[-1],f'ciglia{z}')) for z in(1,2)]
def suoni(T,fin,nero,dur,RAD):
    sys.path.insert(0,str(RAD/'strumenti/reel3d/scene')); import fai_reel as S; mix=np.zeros(int(SR*dur),np.float32); r=np.random.default_rng(4)
    def m(t,n,g): x=c.setdefault(n,S.suono(n)); i=int(t*SR); k=min(len(x),len(mix)-i); mix[i:i+k]+=x[:k]*g if k>0 else 0
    c={}; m(0,'mattina',.4)
    for i,(a,b,z) in enumerate(T[1:]):
        m(a,'pomeriggio' if i%2 else 'mattina',.4); m(b,'soffio',.5)
        for q in range(34): u=q/34; m(b+.05+.8*u+.012*r.random(),'colpo' if q%4 else 'legno',.12+.2*math.sin(math.pi*u))
        m(z-.02,'tonfo',.8)
    m(fin,'tonfo',.9); m(fin+.02,'crollo',.12); m(nero,'giornata',.45); return np.tanh(mix*.95)
def monta(cfg,D,RAD,CASE,NT):
    T,fin,nero,dur=tempi(len(CASE)); tv=[np.asarray(x,np.float32)/255 for x in tavole(cfg,D,RAD)]; ferme,volo,cig=carica(D,CASE,NT); N=round(dur*FPS)
    yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j].astype(np.float32); vig=(1-.13*(xx**2*.6+yy**2)**1.3)[...,None]; q=np.arange(H)/H; vel=np.clip(1-(q-.12)/.32,0,1); vel=(.74*vel*vel*(3-2*vel))[:,None,None].astype(np.float32); buio=np.array([.047,.047,.055],np.float32)
    rg=np.random.default_rng(7); grana=[(rg.normal(size=(H,W,1))*.012+rg.normal(size=(H,W,3))*.005).astype(np.float32) for _ in range(5)]
    al=lambda a:a[...,3:]; out=RAD/'reel'/f"casa-{cfg['nome']}.mp4"
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','17','-preset','medium',str(D/'v.mp4')],stdin=subprocess.PIPE)
    def testo(x,a,k,dy=0):
        if k<=0: return x
        if dy: a=np.roll(a,dy,0)
        return x*(1-al(a)*k)+a[...,:3]*k*al(a)
    for f in range(N):
        t=f/FPS
        i=max(j for j in range(len(T)) if t>=T[j][0]-1e-6); im=ferme[i] if t>=T[i][2] else (ferme[i-1] if t<T[i][1] else volo[i-1][min(NT-1,int((t-T[i][1])*15))])
        if fin<=t: u=t-fin; im=cig[0] if u<.07 else cig[1] if u<1.5 else cig[0] if u<1.57 else ferme[-1]
        # camera a mano: lenta spinta in avanti, respiro, colpo quando la casa atterra
        z=1.018+.0052*t; dx=2.6*math.sin(t*1.9)+1.5*math.sin(t*3.7+1); dy=2.2*math.sin(t*1.5+.6)+1.2*math.sin(t*4.3)
        for _,_,b in T[1:]:
            if t>=b: s=math.exp(-(t-b)*13)*10; dx+=s*math.sin((t-b)*75); dy+=s*math.cos((t-b)*62)
        if t>=fin: s=math.exp(-(t-fin)*13)*9; dy+=s*math.cos((t-fin)*62)
        P=Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)); cx,cy=W/2,H*.62; P=P.transform((W,H),Image.AFFINE,(1/z,0,cx-(cx+dx)/z,0,1/z,cy-(cy+dy)/z),Image.BICUBIC); x=np.asarray(P,np.float32)/255*vig+grana[f%5]; x=x*(1-vel)+buio*vel
        if t<fin:
            k=1 if i==0 else min(1,(t-T[i][0])/.13); x=testo(x,tv[i],k,round((1-k)*26))
        elif t<nero: k=min(1,(t-fin)/.1); x=testo(x,tv[-3],k)
        else: k=min(1,(t-nero)/.22); x=testo(x,tv[-3],1); x=testo(x,tv[-2],k)
        ff.stdin.write((np.clip(x,0,1)*255).astype(np.uint8).tobytes())
    ff.stdin.close(); assert ff.wait()==0
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2',str(D/'a.wav')],input=suoni(T,fin,nero,dur,RAD).astype(np.float32).tobytes(),check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(D/'v.mp4'),'-i',str(D/'a.wav'),'-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(out)],check=True)
    x=ferme[-1]*vig; x=x*(1-vel)+buio*vel; x=testo(x,tv[-1],1); Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).save(RAD/'copertine'/f"casa-{cfg['nome']}.jpg",quality=94)
    print(out,round(dur,2),'s',[tuple(round(v,2) for v in a) for a in T],round(fin,2),round(nero,2))

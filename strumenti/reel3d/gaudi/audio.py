import numpy as np, subprocess, json
from playwright.sync_api import sync_playwright
from shot import open_page
SR=48000; D=19.9; mix=np.zeros((int(SR*(D+.01)),),np.float32)
def load(f,sp=1.0): 
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'asetrate={int((44100 if "clepsi" in f else 48000)*sp)},aresample={SR}','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); return x
def put(x,t,g): 
    i=int(t*SR); n=min(len(x),len(mix)-i); mix[i:i+n]+=x[:n]*g
with sync_playwright() as p:
    b,pg=open_page(p); steps=pg.evaluate('steps'); T=pg.evaluate('T'); b.close()
def thud(f,d=.16): 
    t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*30))/30*2))*np.exp(-t*26)).astype(np.float32)
tic=load('snd/tic.wav'); tic/=np.abs(tic).max()
m=load('snd/clepsi_tocco_mattina.wav'); m/=np.abs(m).max(); put(m,0,.5)
rng=np.random.default_rng(3)
for k,(s,late) in enumerate(steps):
    put(tic,s+.04,.24 if late else .32); put(thud((88+k*2.2) if not late else 70+k*.9),s+.04,.26 if late else .34)
t15=load('snd/tic.wav',1.5)
for i in range(16): put(t15,T['rew0']+.08+(T['rew1']-T['rew0']-.12)*(i+.5)/16,.5)
b=load('snd/clepsi_tocco_pomeriggio.wav'); b/=np.abs(b).max(); put(b,T['g1']+.02,.4)
put(thud(58,.3),T['morph']+.02,.7)
for i in range(18): put(tic,T['logo']-.42+.022*i,.12)
t2=load('snd/tic.wav',1.25); t2/=np.abs(t2).max()
for i in range(40): put(t2,T['land0']+i/40*.38+(T['land1']-T['land0']-.42)*.93,.16)
n=load('snd/clepsi_notifica.wav'); n/=np.abs(n).max(); put(n,T['close']+.05,.6)
f=int(.12*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.tanh(mix*.9); print('peak',np.abs(mix).max())
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','a.wav'],input=mix.tobytes(),check=True)

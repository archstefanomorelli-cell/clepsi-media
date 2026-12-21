import numpy as np, subprocess, json
from playwright.sync_api import sync_playwright
from shot import open_page
SR=48000; D=18.8; mix=np.zeros((int(SR*(D+.01)),),np.float32)
def load(f,sp=1.0): 
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',f'asetrate={int((44100 if "clepsi" in f else 48000)*sp)},aresample={SR}','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); return x
def put(x,t,g): 
    i=int(t*SR); n=min(len(x),len(mix)-i); mix[i:i+n]+=x[:n]*g
with sync_playwright() as p:
    b,pg=open_page(p); steps=pg.evaluate('steps'); T=pg.evaluate('T'); b.close()
def thud(f,d=.16): 
    t=np.arange(int(SR*d))/SR; return (np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*30))/30*2))*np.exp(-t*26)).astype(np.float32)
tic=load('snd/tic.wav'); tic/=np.abs(tic).max()
for i,(s,d) in enumerate(steps): put(tic,s+.05,.35); put(thud(92+i*3.2),s+.05,.42 if i<6 else .5)
rng=np.random.default_rng(3)
for i in range(16): k=(i+.5)/16; put(load('snd/tic.wav',1.5) ,T['rew0']+.1+(T['rew1']-T['rew0']-.15)*k,.5)
t2=load('snd/tic.wav',1.25); t2/=np.abs(t2).max()
for i in range(40): put(t2,T['land0']+ i/40*.38 + (T['land1']-T['land0']-.42)*.93,.16)
for i in range(18): put(tic,T['house']-.42+.022*i,.12)
n=load('snd/clepsi_notifica.wav'); n/=np.abs(n).max(); put(n,T['close']+.05,.6)
f=int(.12*SR); mix[-f:]*=np.linspace(1,0,f); mix=np.tanh(mix*.9); print('peak',np.abs(mix).max())
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ac','2','a.wav'],input=mix.tobytes(),check=True)

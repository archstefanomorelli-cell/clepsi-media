#!/usr/bin/env python3
"""Serie "Il cliente vorrebbe": la stessa strada, la casa si smonta e si rimonta a blocchi a ogni richiesta.
  python3 anima.py puntate/<nome>.json render    fotogrammi 3D (riprende da dove si era fermato)
  python3 anima.py puntate/<nome>.json prova K   un solo fotogramma di passaggio, veloce
  python3 anima.py puntate/<nome>.json monta     testi, suoni, copertina e video finale"""
import sys,json,math,time,pathlib,subprocess,io
import numpy as np
Q=pathlib.Path(__file__).resolve().parent; RAD=Q.parents[2]; FPS=30; NT=13  # fotogrammi 3D per passaggio, a 15 al secondo
cfg=json.loads(pathlib.Path(sys.argv[2-1]).read_text()) if len(sys.argv)>1 else {}
D=Q/'lavoro'/cfg.get('nome','x'); D.mkdir(parents=True,exist_ok=True); CASE=[c['forma'] for c in cfg['case']]
def scena(scala,camp):
    import bpy,casa as C; src=pathlib.Path(C.__file__).read_text()
    g={}; exec(compile(src.split("if __name__=='__main__'")[0].replace("bpy.ops.render.render(write_still=True); foto(out); print('FATTO',nome,n,'blocchi',round(time.time()-t,1),'s')","pass").replace("n=casa(nome); ambiente(); cancello(); dettagli(nome)","ambiente(); cancello(); n=0"),'casa','exec'),g)
    g['rendi']('normale',str(D/'x.png'),scala,camp); s=bpy.context.scene; s.render.use_persistent_data=True; y=s.cycles; y.denoising_quality='BALANCED'; y.max_bounces=3
    H={}
    for n in CASE:
        prima=set(bpy.data.objects); blocchi={}; vecchio=g['da_array']
        def cattura(nome,co,fa,mat,var=None,_b=blocchi): 
            o=vecchio(nome,co,fa,mat,var); 
            if nome in g['MAT'] and nome!='vetro': _b[nome]=o
            return o
        g['da_array']=cattura; g['casa'](n); g['da_array']=vecchio; g['dettagli'](n)
        nuovi=[o for o in bpy.data.objects if o not in prima]; extra=[o for o in nuovi if o not in blocchi.values()]
        P=[];M=[]
        for m,o in blocchi.items():
            v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,24,3) if len(o.data.vertices)%24==0 else None; c=v.mean(1); P.append(c); M.append((m,o,v-c[:,None]))
        A=np.concatenate(P); H[n]=dict(P=A,M=M,extra=extra); [setattr(o,'hide_render',True) for o in nuovi]
    return s,H
def ordine(P): # stesso giro per tutte le case: per fasce d'altezza, poi per angolo
    return np.lexsort((np.arctan2(P[:,1],P[:,0]),np.round(P[:,2]/P[:,2].max()*18)))
def coppia(H,a,b):
    A,B=H[a]['P'],H[b]['P']; oa,ob=ordine(A),ordine(B); na,nb=len(A),len(B); ta=np.empty((na,3),np.float32); sb=np.empty((nb,3),np.float32); ta[oa]=B[ob[np.arange(na)*nb//na]]; sb[ob]=A[oa[np.arange(nb)*na//nb]]; return ta,sb
def posa(H,n,da,al,k,met,seme):
    """blocchi della casa n in volo da 'da' ad 'al'; met 0: visibili nella prima meta', 1: nella seconda"""
    N=len(da); r=np.random.default_rng(seme); alt=(da[:,2] if met==0 else al[:,2]); rit=.42*(1-alt/alt.max() if False else alt/alt.max())+.13*r.random(N); q=np.clip((k-rit)/.45,0,1); e=q*q*(3-2*q)
    if met==1: pass
    C=da+(al-da)*e[:,None]; rad=C[:,:2]/(np.linalg.norm(C[:,:2],axis=1)[:,None]+.4); sp=np.sin(np.pi*q); C[:,:2]+=rad*(sp*(1.1+2.2*r.random(N)))[:,None]; C[:,1]-=sp*.6; C[:,2]+=sp*(.3+1.5*r.random(N)); vis=(q<.5) if met==0 else (q>=.5)
    ax=r.normal(size=(N,3)); ax/=np.linalg.norm(ax,axis=1)[:,None]; an=sp*(1.2+1.6*r.random(N)); c,s_=np.cos(an)[:,None,None],np.sin(an)[:,None,None]
    i=0
    for m,o,L in H[n]['M']:
        j=i+len(L); a_=ax[i:j,None,:]; R=L*c[i:j]+np.cross(np.broadcast_to(a_,L.shape),L)*s_[i:j]+a_*(L*a_).sum(2,keepdims=True)*(1-c[i:j]); W=(R+C[i:j,None]); W[~vis[i:j]]=(0,0,-60); o.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); o.data.update(); o.hide_render=not vis[i:j].any(); i=j
def ferma(H,n,alza=0):
    for k,h in H.items():
        for m,o,L in h['M']: o.hide_render=k!=n
        for o in h['extra']: o.hide_render=k!=n
    i=0
    for m,o,L in H[n]['M']:
        j=i+len(L); W=L+H[n]['P'][i:j,None]
        if alza and m=='baffi': su=H[n]['P'][i:j,2]>8.2; W[su,:,2]+=alza
        o.data.vertices.foreach_set('co',W.astype(np.float32).ravel()); o.data.update(); i=j
def render(prova=None):
    import bpy; sc,cp=(62,14) if prova is None else (30,8); s,H=scena(sc,cp); r=s.render
    def vai(nome,parte=False):
        f=D/f'{nome}.png'
        if f.exists() and prova is None: return
        r.use_border=parte; r.use_crop_to_border=False
        if parte: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=0,1,.2,.9
        r.filepath=str(f); t=time.time(); bpy.ops.render.render(write_still=True); print('OK',nome,round(time.time()-t,1),flush=True)
    if prova is not None:
        ta,sb=coppia(H,CASE[0],CASE[1]); [setattr(o,'hide_render',True) for h in H.values() for o in h['extra']]
        [setattr(o,'hide_render',True) for h in H.values() for _,o,_ in h['M']]; k=float(prova); posa(H,CASE[0],H[CASE[0]]['P'].copy(),ta,k,0,1); posa(H,CASE[1],sb,H[CASE[1]]['P'].copy(),k,1,1); vai(f'prova{prova}',True); return
    for i,n in enumerate(CASE): ferma(H,n); vai(f'f{i}')
    for z in(1,2): ferma(H,CASE[-1],alza=.26*z); vai(f'ciglia{z}',True)
    for i in range(len(CASE)-1):
        a,b=CASE[i],CASE[i+1]; ta,sb=coppia(H,a,b)
        for q in range(NT):
            if (D/f't{i}_{q}.png').exists(): continue
            [setattr(o,'hide_render',True) for h in H.values() for o in h['extra']]; [setattr(o,'hide_render',True) for h in H.values() for _,o,_ in h['M']]
            k=(q+.6)/NT; posa(H,a,H[a]['P'].copy(),ta,k,0,i+1); posa(H,b,sb,H[b]['P'].copy(),k,1,i+1); vai(f't{i}_{q}',True)
    print('RENDER FINITO',flush=True)
if __name__=='__main__':
    if sys.argv[2]=='render': render()
    elif sys.argv[2]=='prova': render(sys.argv[3])
    else: import monta; monta.monta(cfg,D,RAD,CASE,NT)

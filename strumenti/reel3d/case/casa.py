#!/usr/bin/env python3
"""Case a blocchetti dalle forme assurde, in un quartiere realistico (Blender Cycles).
  python3 casa.py <coppa|joypad|cliente|normale> uscita.png [scala%] [campioni]"""
import sys,math,time,random
import numpy as np, bpy, bmesh
from mathutils import Vector
V=.26; K=V/.4; U=.4; NUV=6.5; ESP=-.22 # V lato del blocco; le forme sono disegnate in moduli da U
def lin(h): h=h.lstrip('#'); return tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
# ---- forme: funzione (x,y,z) -> materiale o None; y negativa = facciata
def coppa(x,y,z):
    r=math.hypot(x,y)
    if z<=4:
        if max(abs(x),abs(y))<=7: return ('porta' if abs(x)<=1.1 and y<=-6.5 and z<4 else 'vetro' if 3.5<=abs(x)<=5 and y<=-6.5 and 1<=z<=3 else 'pietra')
        return None
    def R(z):
        if z<=6: return 5.2
        if z<=12: return 2.3+abs(z-9)*.35
        if z<=27: return 4+math.sqrt(z-12)*1.75
        return 11.9
    for s in(-1,1):
        q=math.hypot((x-s*10.5)/1.0,(z-20.5)/1.25)
        if abs(math.hypot(q-4.6,y))<=1.25 and s*x>8: return 'oro'
    if z<=28 and r<=R(z) and not(z>24 and r<R(z)-2):
        if (15.4<=z<=18.6 or 21.6<=z<=24.6) and r>R(z)-1.9:
            a=math.atan2(x,-y)*180/math.pi; k=(a+360+15)%30
            if 6<=k<=24: return 'vetro'
        return 'oro'
def joypad(x,y,z):
    if abs(y)<=3.5:
        dentro=False
        dx=max(abs(x)-10,0); dz=max(abs(z-17)-3.5,0)
        if math.hypot(dx/4.6,dz/3.6)<=1: dentro=True
        for s in(-1,1):
            if z<=17:
                k=(17-z)/17; cx=s*(10+2.6*k); rr=5.0-1.6*k
                if abs(x-cx)<=rr: dentro=True
        if dentro:
            f=y<=-3
            if f:
                a,b=x+8.5,z-18
                if (abs(a)<=1 and abs(b)<=3) or (abs(b)<=1 and abs(a)<=3): return 'vetro'
                for ox,oz,m in((0,2.6,'verde'),(0,-2.6,'blu'),(2.6,0,'rosso'),(-2.6,0,'giallo')):
                    if math.hypot(x-8.5-ox,z-18-oz)<=1.25: return m
                if abs(x)<=2.6 and 18<=z<=20: return 'vetro'
                if abs(abs(x)-12.5)<=1.1 and z<=4: return 'porta'
            return 'bianco'
    if -6.5<=y<-3.5:
        for s in(-1,1):
            q=math.hypot(x-s*4,z-12.4)
            if q<=2.7: return 'scuro' if (q>1.7 or y>-6) else 'grigio'
def cliente(x,y,z):
    # il cliente in persona: baffi, occhiali, naso a bovindo, tetto per capelli
    if z<=4:
        if math.hypot(x,y)<=6: return 'porta' if abs(x)<=1.1 and y<-4.5 and z<4 else 'pelle'
        return None
    e=(abs(x)/9.2)**4+(abs(y)/8.6)**4+(abs(z-17.5)/13.2)**4
    f=y<=-6.5
    if 12<=z<=17 and abs(x)<=1.6+(z<14) and -11.5<=y<=-7: return 'pelle'
    if 10<=z<=11.6 and abs(x)<=6 and -10<=y<=-7.2: return 'baffi'
    if 9<=z<10 and 3.4<=abs(x)<=7 and -10<=y<=-7.2: return 'baffi'
    if 15.5<=z<=20.5 and -9.8<=y<=-7.6:
        a=abs(abs(x)-4.5); b=abs(z-18)
        if max(a,b)<=2.5: return 'vetro' if max(a,b)<=1.6 else 'scuro'
        if abs(x)<2 and b<=.6: return 'scuro'
    if 22<=z<=22.9 and 2.4<=abs(x)<=7 and -9.6<=y<=-7.4: return 'baffi'
    if 13.5<=z<=19 and 9<=abs(x)<=10.6 and -1.5<=y<=2: return 'pelle'
    if e<=1.0:
        if z>=26 or (z>=22 and y>-3) or (z>=19 and y>4): return 'tegola'
        if f and abs(x)<=3.2 and 6.5<=z<=8.5: return 'rosso'
        return 'pelle'
    if z>=26 and e<=1.25: return 'tegola'
def normale(x,y,z):
    # villetta qualunque: due piani, persiane verdi, tetto di coppi
    if abs(x)<=9 and abs(y)<=7 and z<=11.6:
        if y<=-6.4:
            if abs(x)<=1.1 and z<=3.9: return 'porta'
            for c,za,zb in((-5.4,1.5,4),(5.4,1.5,4),(-5.4,7.4,10),(5.4,7.4,10),(0,6.2,10)):
                if za<=z<=zb:
                    if abs(x-c)<=1.0: return 'vetro'
                    if abs(x-c)<=2.0: return 'persiana'
        return 'giallino'
    if 11.6<z<=20 and abs(y)<=8.2:
        q=10.6-(z-11.6)*1.32
        if abs(x)<=q: return 'tegola' if abs(x)>q-1.9 else ('giallino' if abs(y)<=7 else None)
FORME=dict(coppa=coppa,joypad=joypad,cliente=cliente,normale=normale)
MAT=dict(giallino=('#E3C184',.8,0),persiana=('#3F6148',.6,0),oro=('#E2A72E',.32,.75),pietra=('#CFC7B8',.8,0),bianco=('#EFEBE2',.75,0),pelle=('#E3A983',.75,0),tegola=('#A8472B',.7,0),baffi=('#3A2415',.7,0),scuro=('#1B1B1E',.45,0),grigio=('#77777D',.5,0),porta=('#5A3320',.5,0),vetro=('#0E1C28',.06,0),rosso=('#D43A2A',.3,0),verde=('#3FA34D',.3,0),blu=('#2F6FD0',.3,0),giallo=('#F0C22E',.3,0))
def materiale(n,c,r,m,var=.24):
    k=bpy.data.materials.new(n); k.use_nodes=True; N=k.node_tree.nodes; L=k.node_tree.links; p=N['Principled BSDF']; p.inputs['Roughness'].default_value=r; p.inputs['Metallic'].default_value=m
    a=N.new('ShaderNodeAttribute'); a.attribute_name='v'; h=N.new('ShaderNodeHueSaturation'); h.inputs['Color'].default_value=lin(c); mr=N.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-var; mr.inputs['To Max'].default_value=1+var*.6
    L.new(a.outputs['Fac'],mr.inputs['Value']); L.new(mr.outputs[0],h.inputs['Value']); L.new(h.outputs[0],p.inputs['Base Color'])
    if n not in('ferro','luce','posta','vetrov'):
        g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.7,1.7,.22); n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.3; n1.inputs['Detail'].default_value=8; n1.inputs['Roughness'].default_value=.65; r1=N.new('ShaderNodeMapRange'); r1.inputs['From Min'].default_value=.4; r1.inputs['From Max'].default_value=.74; r1.inputs['To Max'].default_value=.0 if n in('erba','foglia') else .62
        sx=N.new('ShaderNodeSeparateXYZ'); r2=N.new('ShaderNodeMapRange'); r2.inputs['From Min'].default_value=0; r2.inputs['From Max'].default_value=1.1; r2.inputs['To Min'].default_value=0 if n in('erba',) else .45; r2.inputs['To Max'].default_value=0; ad=N.new('ShaderNodeMath'); ad.use_clamp=True; mx=N.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[2].default_value=(.23,.19,.14,1)
        L.new(g.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n1.inputs['Vector']); L.new(n1.outputs[0],r1.inputs[0]); L.new(g.outputs['Position'],sx.inputs[0]); L.new(sx.outputs[2],r2.inputs[0]); L.new(r1.outputs[0],ad.inputs[0]); L.new(r2.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],mx.inputs[0]); L.new(h.outputs[0],mx.inputs[1]); L.new(mx.outputs[0],p.inputs['Base Color'])
        rr=N.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value=max(.05,r-.1); rr.inputs['To Max'].default_value=min(1,r+.22); L.new(n1.outputs[0],rr.inputs[0]); L.new(rr.outputs[0],p.inputs['Roughness'])
    if r>.5 or m>.5:
        t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=38; t.inputs['Detail'].default_value=6; b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.02; L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    return k
def da_array(nome,co,fa,mat,var=None):
    me=bpy.data.meshes.new(nome); n=fa.shape[1]; me.vertices.add(len(co)); me.vertices.foreach_set('co',co.astype(np.float32).ravel()); me.loops.add(fa.size); me.loops.foreach_set('vertex_index',fa.astype(np.int32).ravel()); me.polygons.add(len(fa)); me.polygons.foreach_set('loop_start',np.arange(0,fa.size,n,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.zeros(len(fa),dtype=bool)); me.update(calc_edges=True)
    if var is not None: at=me.attributes.new('v','FLOAT','POINT'); at.data.foreach_set('value',var.astype(np.float32))
    me.materials.append(mat); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); return o
def cubetto():
    b=bmesh.new(); bmesh.ops.create_cube(b,size=V*.995); bmesh.ops.bevel(b,geom=list(b.edges),offset=V*.04,segments=1,affect='EDGES'); bmesh.ops.triangulate(b,faces=b.faces); b.verts.ensure_lookup_table(); co=np.array([v.co[:] for v in b.verts]); fa=np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); return co,fa
def finestre(l,g):
    # lastra di vetro continua, arretrata, con telaio bianco e traversi
    gl=[]; te=[]
    def b(L,x,y,z,w,d,h): L.append(np.array([[a*w/2+x,q*d/2+y,k*h/2+z] for a in(-1,1) for q in(-1,1) for k in(-1,1)]))
    S=set(l)
    for x,y,z in l:
        if (x,y-1,z) in g and g[(x,y-1,z)]!='vetro': continue
        X,Y,Z=x*V,y*V,(z+.5)*V; b(gl,X,Y+.05,Z,V*1.001,V*.7,V*1.001); yf=Y-V*.36
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            if not any((x+dx,y+q,z+dz) in S for q in(-2,-1,0,1,2)): b(te,X+dx*(V/2-.03),yf,Z+dz*(V/2-.03),V if dz else .07,.09,V if dx else .07)
        if x%4==0: b(te,X,yf+.02,Z,.035,.05,V)
        if z%6==0: b(te,X,yf+.02,Z,V,.05,.035)
    fa=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]])
    for n,L in(('vetro',gl),('telaio',te)):
        if L: C=np.concatenate(L); da_array(n,C,(fa[None]+np.arange(len(L))[:,None,None]*8).reshape(-1,4),materiale(n,*(('#101a20',.03,0,0) if n=='vetro' else ('#E9E6DF',.45,0,.05))),np.full(len(C),.5))
def casa(nome,pos=(0,0,0)):
    f=FORME[nome]; g={}
    for x in range(int(-17/K),int(17/K)+1):
        for y in range(int(-13/K),int(13/K)+1):
            for z in range(0,int(33/K)):
                m=f(x*K,y*K,(z+.5)*K-.5)
                if m: g[(x,y,z)]=m
    vis={}
    for (x,y,z),m in g.items():
        if any((x+a,y+b,z+c) not in g for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))): vis.setdefault(m,[]).append((x,y,z))
    co,fa=cubetto(); r=np.random.default_rng(3); tot=0
    for m,l in vis.items():
        P=(np.array(l)+np.array([0,0,.5]))*V+np.array(pos); 
        if m=='vetro': finestre(l,g); continue
        P=P+r.normal(size=P.shape)*.0035; C=(co[None]+P[:,None]).reshape(-1,3); F=(fa[None]+np.arange(len(P))[:,None,None]*len(co)).reshape(-1,3); da_array(m,C,F,materiale(m,*MAT[m]),np.repeat(r.random(len(P)),len(co))); tot+=len(P)
    return tot
def ambiente():
    r=np.random.default_rng(8)
    def piano(n,x0,x1,y0,y1,z,m): return da_array(n,np.array([[x0,y0,z],[x1,y0,z],[x1,y1,z],[x0,y1,z]],float),np.array([[0,1,2,3]]),m,np.full(4,.5))
    def terra(n,c1,c2,sc,rough=.95,bump=.6):
        k=bpy.data.materials.new(n); k.use_nodes=True; N=k.node_tree.nodes; L=k.node_tree.links; p=N['Principled BSDF']; p.inputs['Roughness'].default_value=rough; g=N.new('ShaderNodeNewGeometry'); t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=9; cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.35; cr.color_ramp.elements[1].position=.68; cr.color_ramp.elements[0].color=lin(c1); cr.color_ramp.elements[1].color=lin(c2); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.05
        L.new(g.outputs['Position'],t.inputs['Vector']); L.new(t.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],p.inputs['Base Color']); L.new(t.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal']); return k
    prato=terra('prato','#4A5A2A','#75803F',.9); piano('prato',-90,90,-14,140,0,prato)
    piano('strada',-90,90,-60,-16.9,-.12,terra('asfalto','#4A4A4C','#66666A',9)); piano('marciapiede',-90,90,-17,-14,.03,terra('cemento','#A9A499','#C6C1B5',5,.9,.3)); piano('vialetto',-1.5,1.5,-14,-2,.035,terra('ghiaia','#B8AB94','#D9CFBB',24))
    for x0 in np.arange(-40,40,1.0): da_array('cordolo',np.array([[a*.4925+x0+.49,q*.1-17.08,.05*k-.13*(1-k)] for a in(-1,1) for q in(-1,1) for k in(0,1)]),np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]]),bpy.data.materials.get('cordolo') or materiale('cordolo','#A9A498',.85,0,.25),np.full(8,float(r.random())))
    for x0 in np.arange(-40,40,.6): piano('fuga',x0,x0+.012,-16.98,-14,.034,bpy.data.materials.get('fuga') or materiale('fuga','#5d584e',.9,0,0))
    for y0 in(-14.75,-15.5,-16.25): piano('fuga2',-40,40,y0,y0+.012,.0345,bpy.data.materials['fuga'])
    piano('riga',-40,40,-17.75,-17.63,-.116,materiale('riga','#D9D6CC',.8,0,0))
    # palo e cavi, come in ogni via italiana
    a=np.linspace(0,2*np.pi,13)[:-1]
    def tubo(p,q,ra,m,freccia=0,n=14):
        T=np.linspace(0,1,n); c=np.outer(1-T,p)+np.outer(T,q); c[:,2]-=freccia*4*T*(1-T); d=np.array(q)-np.array(p); d=d/np.linalg.norm(d); u=np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); C=(c[:,None]+ra*(np.cos(a)[None,:,None]*u+np.sin(a)[None,:,None]*v)).reshape(-1,3); F=[[i*12+j,i*12+(j+1)%12,(i+1)*12+(j+1)%12,(i+1)*12+j] for i in range(n-1) for j in range(12)]; da_array('tubo',C,np.array(F),m,np.full(len(C),.5))
    pl=materiale('palo','#8C8578',.9,0,0); nr=materiale('cavo','#161616',.6,0,0); tubo((-8.6,-14.3,0),(-8.6,-14.3,9.5),.13,pl); tubo((-9.3,-14.3,9.1),(-7.9,-14.3,9.1),.05,nr)
    for dx,dz in((-.6,9.15),(0,9.5),(.6,9.15)): tubo((-8.6+dx,-14.3,dz),(30,-12+dx,dz+1.2),.016,nr,.9,30); tubo((-8.6+dx,-14.3,dz),(-40,-16+dx,dz),.016,nr,.9,30)
    # erba vera
    n=560000; x=r.uniform(-19,19,n); y=-14+30*r.uniform(0,1,n)**1.7; k=(abs(x)>1.55)|(y>-2); x,y=x[k],y[k]; n=len(x); h=r.uniform(.05,.15,n)*(1+.9*np.clip(np.sin(x*1.3+2)*np.sin(y*1.7)+.4*np.sin(x*4+y*3),0,1)); a=r.uniform(0,6.28,n); w=.007; lx,ly=r.normal(0,.045,n),r.normal(0,.045,n)
    C=np.stack([np.stack([x-np.cos(a)*w,y-np.sin(a)*w,0*x],1),np.stack([x+np.cos(a)*w,y+np.sin(a)*w,0*x],1),np.stack([x+lx,y+ly,h],1)],1).reshape(-1,3); da_array('erba',C,np.arange(3*n).reshape(-1,3),materiale('erba','#6B8638',.65,0,.6),np.repeat(r.random(n),3))
    # vicini normali, che guardano
    def scatola(cx,cy,cz,w,d,h): 
        c=np.array([[a*w/2+cx,b*d/2+cy,c_*h+cz] for a in(-1,1) for b in(-1,1) for c_ in(0,1)]); return c,np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]])
    def vicino(cx,cy,col,s):
        st=terra('int'+str(s),col,col,8,.9,.25); c,f=scatola(cx,cy,0,10,9,6.2); da_array('v',c,f,st)
        t=np.array([[cx-5.7,cy-5.2,6.2],[cx+5.7,cy-5.2,6.2],[cx+5.7,cy+5.2,6.2],[cx-5.7,cy+5.2,6.2],[cx-5.7,cy,9.3],[cx+5.7,cy,9.3]]); o=da_array('t',t,np.array([[0,1,5],[0,5,4],[2,3,4],[2,4,5],[0,4,3],[1,2,5]]),terra('teg'+str(s),'#8E3E27','#B5603F',5,.85,.8))
        for wx in(-3,0,3):
            for wz in(1.1,3.9):
                c,f=scatola(cx+wx,cy-4.5,wz,1.15,.08,1.5); da_array('f',c,f,bpy.data.materials.get('vetrov') or materiale('vetrov','#22313C',.08,0,0),np.full(8,.5))
                for sx in(-1,1): c,f=scatola(cx+wx+sx*.88,cy-4.55,wz,.55,.08,1.5); da_array('p',c,f,bpy.data.materials.get('pers') or materiale('pers','#3E5B45',.7,0,0),np.full(8,.5))
    vicino(-17,9,'#E7D2A4',1); vicino(17,10,'#E3B79A',2); vicino(-31,16,'#EDE6D6',3); vicino(32,15,'#E9DFA9',4); vicino(-6,34,'#E6CBB0',5); vicino(9,36,'#E9E2CF',6)
    # siepi e cipressi: foglie sparse su un volume
    def fogliame(cx,cy,z0,rx,ry,h,n,tipo,col):
        u=r.uniform(0,1,n); a=r.uniform(0,6.283,n)
        if tipo=='cip': k=np.sin(np.pi*np.clip(u*.93+.05,0,1))**.6*(1-u*.35)*r.uniform(.72,1.05,n); P=np.stack([cx+np.cos(a)*rx*k,cy+np.sin(a)*ry*k,z0+u*h],1)
        elif tipo=='chioma': d=r.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; q=r.uniform(.7,1.05,n)[:,None]*(1+.22*np.sin(d[:,:1]*7)+.18*np.sin(d[:,1:2]*9+2)); P=np.array([cx,cy,z0+h/2])+d*q*np.array([rx,ry,h/2])
        else: P=np.stack([r.uniform(cx-rx,cx+rx,n),r.uniform(cy-ry,cy+ry,n),z0+h*np.sqrt(u)*r.uniform(.9,1.04,n)],1)
        s=.075; A=r.normal(size=(n,3))*s; B=r.normal(size=(n,3))*s; C=np.stack([P,P+A,P+B],1).reshape(-1,3); da_array('fo',C,np.arange(3*n).reshape(-1,3),bpy.data.materials.get(col) or materiale(col,col,.75,0,.5),np.repeat(r.random(n),3))
    for sx in(-1,1): fogliame(sx*9.9,-13.2,0,6.9,.42,.7,90000,'siepe','#4F6E2C')
    for cx,cy,h in((-10.5,2,9),(-11.8,6,8),(11,3,8.4),(24,2,9.5),(-24.5,4,9)): fogliame(cx,cy,.2,1.0,1.0,h,60000,'cip','#2F4A24')
    for cx,cy,q in((-8,20,3.6),(9.5,22,4.2),(0,27,4.5),(-22,28,5),(24,27,5)): fogliame(cx,cy,2,q,q,q*1.7,90000,'chioma','#56752F')
def cancello():
    bi=materiale('pietra2','#D8D2C6',.8,0,.05)
    def b(x,y,z,w,d,h,m): c=np.array([[a*w/2+x,q*d/2+y,k*h+z] for a in(-1,1) for q in(-1,1) for k in(0,1)]); da_array('d',c,np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]]),m,np.full(8,.5))
    # cancelletto, cassetta delle lettere
    for sx in(-1,1): b(sx*2.5,-13.2,0,.42,.42,1.25,bi); b(sx*2.5,-13.2,1.25,.55,.55,.1,bi)
    b(2.5,-13.45,.72,.3,.16,.26,materiale('posta','#C6322A',.4,0,0))
def dettagli(nome):
    fe=materiale('ferro','#1d1d20',.4,.6,0); bi=materiale('pietra2','#D8D2C6',.8,0,.05); lu=bpy.data.materials.new('luce'); lu.use_nodes=True; lu.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.75,.4,1); lu.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=6
    def b(x,y,z,w,d,h,m): c=np.array([[a*w/2+x,q*d/2+y,k*h+z] for a in(-1,1) for q in(-1,1) for k in(0,1)]); da_array('d',c,np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[1,5,7,3],[0,2,6,4]]),m,np.full(8,.5))
    def ringhiera(x0,x1,y0,y1,z):
        for xa,ya,xb,yb in((x0,y0,x1,y0),(x0,y0,x0,y1),(x1,y0,x1,y1)):
            L=math.hypot(xb-xa,yb-ya); n=max(2,int(L/.16)); b((xa+xb)/2,(ya+yb)/2,z+.85,abs(xb-xa)+.05,abs(yb-ya)+.05,.05,fe)
            for i in range(n+1): b(xa+(xb-xa)*i/n,ya+(yb-ya)*i/n,z,.025,.025,.86,fe)
    def comignolo(x,y,z): b(x,y,z,.9,.9,1.5,materiale('mat','#9C5238',.85,0,0)); b(x,y,z+1.5,1.15,1.15,.14,bi); b(x,y,z+1.64,.6,.6,.35,fe)
    def antenna(x,y,z):
        b(x,y,z,.05,.05,2.4,fe)
        for i in range(5): b(x,y,z+1.5+i*.19,1.3-i*.17,.03,.03,fe)
    def ingresso(x,y,w=1.5):
        for i in range(3): b(x,y-.25-i*.3,0,w+.6,.3*(3-i)+.3,.13*(3-i)*.6,bi)
        b(x,y-.45,2.05,w+.5,1.0,.09,fe)
        for sx in(-1,1): b(x+sx*(w/2+.3),y-.12,1.45,.16,.16,.3,lu)
    if nome=='cliente': ingresso(0,-2.35); ringhiera(-2.75,2.75,-4.2,-2.9,12*U-.1); comignolo(2.0,1.2,12.2); antenna(-1.8,1.5,12.1)
    if nome=='coppa': ingresso(0,-2.95); ringhiera(-2.8,2.8,-2.8,-1.9,5*U); antenna(3.2,2,11.2)
    if nome=='joypad': ingresso(-5.05,-1.5,1.2); ingresso(5.05,-1.5,1.2); ringhiera(-1.35,1.35,-2.2,-1.4,17.6*U); comignolo(3.2,.4,8.6); antenna(-3.4,.4,8.6)
    if nome=='normale': ingresso(0,-2.95); ringhiera(-1.0,1.0,-3.7,-2.9,6.0*U); b(0,-3.3,5.7*U,2.1,1.0,.12,bi); comignolo(2.2,1.4,5.9); antenna(-1.6,1.2,6.6)
def foto(f):
    # aspetto da foto di telefono: alone, nitidezza, bordi scuri, grana
    from PIL import Image,ImageFilter
    a=Image.open(f).convert('RGB').resize((1080,1920),3).filter(ImageFilter.UnsharpMask(1.6,70,2)); x=np.asarray(a,float)/255; g=np.asarray(a.filter(ImageFilter.GaussianBlur(26)),float)/255; x=1-(1-x)*(1-np.clip(g-.72,0,1)*.45); yy,xx=np.mgrid[-1:1:1920j,-1:1:1080j]; x*=(1-.13*(xx**2*.6+yy**2)**1.3)[...,None]; q=np.random.default_rng(1).normal(size=(1920,1080,1)); x+=q*.013+np.random.default_rng(2).normal(size=x.shape)*.006; Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).save(f)
def rendi(nome,out,scala=50,camp=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; n=casa(nome); ambiente(); cancello(); dettagli(nome)
    w=bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; N=w.node_tree.nodes; sk=N.new('ShaderNodeTexSky'); sk.sky_type='MULTIPLE_SCATTERING'; sk.sun_elevation=math.radians(27); sk.sun_rotation=math.radians(222); sk.sun_size=math.radians(1.2); sk.sun_intensity=.55; LW=w.node_tree.links; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); LW.new(tc.outputs['Generated'],sp.inputs[0]); az=N.new('ShaderNodeMath'); az.operation='ADD'; az.inputs[1].default_value=.16; LW.new(sp.outputs[2],az.inputs[0]); co=N.new('ShaderNodeCombineXYZ')
    for i in(0,1): q=N.new('ShaderNodeMath'); q.operation='DIVIDE'; LW.new(sp.outputs[i],q.inputs[0]); LW.new(az.outputs[0],q.inputs[1]); LW.new(q.outputs[0],co.inputs[i])
    nv=N.new('ShaderNodeTexNoise'); nv.inputs['Scale'].default_value=1.15; nv.inputs['Detail'].default_value=12; nv.inputs['Roughness'].default_value=.58; nv.inputs['Distortion'].default_value=.25; LW.new(co.outputs[0],nv.inputs['Vector']); rn=N.new('ShaderNodeMapRange'); rn.interpolation_type='SMOOTHSTEP'; rn.inputs['From Min'].default_value=.47; rn.inputs['From Max'].default_value=.72; rn.inputs['To Max'].default_value=.88; LW.new(nv.outputs[0],rn.inputs[0]); mx=N.new('ShaderNodeMixRGB'); mx.inputs[2].default_value=(NUV,NUV*.985,NUV*.96,1); LW.new(rn.outputs[0],mx.inputs[0]); LW.new(sk.outputs[0],mx.inputs[1]); LW.new(mx.outputs[0],N['Background'].inputs[0]); N['Background'].inputs[1].default_value=.15
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c; c.location=(3.4,-26.5,1.65); m=Vector((0,0,6.7)); c.rotation_euler=(m-c.location).to_track_quat('-Z','Y').to_euler(); c.data.sensor_fit='VERTICAL'; c.data.angle=math.radians(50); c.data.dof.use_dof=True; c.data.dof.focus_distance=27; c.data.dof.aperture_fstop=2.2
    r=s.render; r.engine='CYCLES'; r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=scala; r.filepath=out; y=s.cycles; y.device='CPU'; y.samples=camp; y.use_adaptive_sampling=False; y.use_denoising=True; y.max_bounces=4; y.diffuse_bounces=2; y.glossy_bounces=3; y.transmission_bounces=0
    s.view_settings.view_transform='AgX'; 
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    s.view_settings.exposure=ESP
    t=time.time(); bpy.ops.render.render(write_still=True); foto(out); print('FATTO',nome,n,'blocchi',round(time.time()-t,1),'s')
if __name__=='__main__': a=sys.argv; rendi(a[1],a[2],int(a[3]) if len(a)>3 else 50,int(a[4]) if len(a)>4 else 24)

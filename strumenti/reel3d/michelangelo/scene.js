import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const W=1080,H=1920;
const CREAM=new THREE.Color('#EFEDE6'), RED=new THREE.Color('#DC2F18'), BLACK=new THREE.Color('#121214'), GREY=new THREE.Color('#E0DED6'), LIME=new THREE.Color('#D4FF3A');
const T={ hookEnd:2.95, rew0:2.65, rew1:3.35, g0:3.45, g1:6.0, r0:7.3, r1:8.9, q0:10.2, morph:12.3, logo:13.5, land0:14.3, land1:15.45, scr0:16.05, scr1:16.6, close:18.6, end:20.2 };
window.T=T;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k, seg=(t,a,b)=>cl((t-a)/(b-a));
const ss=k=>k*k*(3-2*k), io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2, out=k=>1-Math.pow(1-k,3), back=k=>{const c=1.4;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2);};
const rnd=i=>{const s=Math.sin(i*91.7+3.1)*43758.5;return s-Math.floor(s);};

const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true,canvas:document.getElementById('gl')});
renderer.setPixelRatio(1); renderer.setSize(W,H,false); renderer.setClearColor(0,0); renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFShadowMap; renderer.toneMapping=THREE.NoToneMapping;
const scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(30,W/H,1,400);
scene.add(new THREE.HemisphereLight('#ffffff','#26262c',.9));
const key=new THREE.DirectionalLight('#fff8ee',2.75); key.position.set(-30,40,40); key.castShadow=true; key.shadow.mapSize.set(2048,2048); Object.assign(key.shadow.camera,{left:-30,right:30,top:32,bottom:-22,near:1,far:140}); key.shadow.bias=-.0006; key.shadow.normalBias=.03; key.target.position.set(0,10,0); scene.add(key,key.target);
const rim=new THREE.DirectionalLight('#cfd6ff',1.1); rim.position.set(30,24,-30); scene.add(rim);
const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.82,metalness:0,...o});
const box=(w,h,d,x=0,y=0,z=0)=>new THREE.BoxGeometry(w,h,d).translate(x,y,z);
const sh=(g,m)=>{const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;return o;};
{ const c=document.createElement('canvas'); c.width=c.height=512; const x=c.getContext('2d'); const g=x.createRadialGradient(256,256,20,256,256,256); g.addColorStop(0,'#fff'); g.addColorStop(.35,'#999'); g.addColorStop(1,'#000'); x.fillStyle=g; x.fillRect(0,0,512,512);
  var ground=new THREE.Mesh(new THREE.PlaneGeometry(110,110),std('#34343b',{alphaMap:new THREE.CanvasTexture(c),transparent:true,depthWrite:false,dithering:true})); ground.rotation.x=-Math.PI/2; ground.receiveShadow=true; scene.add(ground); }

// ---- San Pietro dal lato di Michelangelo, stilizzata, disegnata da zero
const temple=new THREE.Group(); scene.add(temple);
const matC=std('#EFEDE6'), matL=std('#D4FF3A',{emissive:'#D4FF3A',emissiveIntensity:.05}), dark=std('#26262B'), darkL=std('#39460C'), old=std('#A9A6A0'), matH=std('#BDBAB3');
const ni=g=>g.index?g.toNonIndexed():g;
// pianta: quadrato smussato con tre absidi
const plan=(o=0)=>{ const S=5.6+o, A=3.5+o, c=1.5, p=[]; const arc=(cx,cy,a0,a1)=>{ for(let i=0;i<=16;i++){ const a=a0+(a1-a0)*i/16; p.push([cx+Math.cos(a)*A,cy+Math.sin(a)*A]); } };
  const P=Math.PI; p.push([-S+c,-S]); arc(0,-S-.6,P,2*P); p.push([S-c,-S],[S,-S+c]); arc(S+.6,0,-P/2,P/2); p.push([S,S-c],[S-c,S],[-S+c,S],[-S,S-c]); arc(-S-.6,0,P/2,3*P/2); p.push([-S,-S+c]); return p; };
const shp=p=>new THREE.Shape(p.map(a=>new THREE.Vector2(...a)));
const slab=(o,h)=>ni(new THREE.ExtrudeGeometry(shp(plan(o)),{depth:h,bevelEnabled:false}).rotateX(-Math.PI/2)); // z pianta -> -z mondo: abside verso +z
const per=(()=>{ const p=plan(0), out=[]; let L=0; const seg2=[]; for(let i=0;i<p.length;i++){ const a=p[i], b=p[(i+1)%p.length], l=Math.hypot(b[0]-a[0],b[1]-a[1]); seg2.push([a,b,l]); L+=l; } const N=52; for(let k=0;k<N;k++){ let d=(k+.5)*L/N; for(const [a,b,l] of seg2){ if(d<=l&&l>0){ const f=d/l; out.push({x:a[0]+(b[0]-a[0])*f,y:a[1]+(b[1]-a[1])*f,a:Math.atan2(b[1]-a[1],b[0]-a[0])}); break; } d-=l; } } return out; })();
const onPer=(w,h,d,y,f)=>per.filter((_,k)=>f(k)).map(o=>ni(new THREE.BoxGeometry(w,h,d).rotateY(o.a).translate(o.x,y,-o.y)));
const CH=.92, DC=.56, Y0=.5, NB=9, ND=8, courses=[];
const mk=(g,dk,y,h)=>{ const G=new THREE.Group(); G.position.y=y; const a=sh(mergeGeometries(g),matL); G.add(a); let b=null; if(dk&&dk.length){ b=sh(mergeGeometries(dk),darkL); G.add(b);} temple.add(G); courses.push({G,a,b,y,h}); };
for(let i=0;i<NB;i++){ const top=i===6, att=i>6; const g=[slab(top?.42:att?.05:0,CH)]; if(top) g.push(slab(.6,.22).translate(0,CH-.22,0)); if(i<6) g.push(...onPer(.62,CH,.34,CH/2,k=>k%2===0)); if(att) g.push(...onPer(.5,CH,.2,CH/2,k=>k%2===0)); if(i===8) g.push(slab(.22,.18).translate(0,CH-.18,0)); const dk=(i===1||i===2||i===4)?onPer(.55,i===4?.62:CH*(i===1?.9:1),.16,CH/2,k=>k%4===1):(i===7?onPer(.6,.4,.24,CH/2,k=>k%4===1):null); mk(g,dk,Y0+i*CH,CH); }
const YD=Y0+NB*CH, R=4.35;
for(let i=0;i<ND;i++){ const g=[], h=DC, ring=(r,hh,y)=>g.push(ni(new THREE.CylinderGeometry(r,r,hh,64).translate(0,y,0))); const dk=[]; if(i===0){ ring(R+1.25,h,h/2); } else if(i===6){ ring(R+.2,h,h/2); for(let k=0;k<16;k++) g.push(ni(box(1.12,h,1.5,0,h/2,R+.42).rotateY(k*Math.PI/8))); ring(R+.45,.14,h-.07); } else if(i===7){ ring(R+.12,h,h/2); for(let k=0;k<16;k++) g.push(ni(box(.55,h,.4,0,h/2,R+.15).rotateY(k*Math.PI/8))); ring(R+.3,.12,h-.06); }
  else { ring(R-.05,h,h/2); for(let k=0;k<16;k++){ const a=k*Math.PI/8; g.push(ni(box(.62,h,.9,0,h/2,R+.3).rotateY(a))); for(const s of[-1,1]) g.push(ni(new THREE.CylinderGeometry(.19,.19,h,12).translate(s*.33,h/2,R+.95).rotateY(a))); if(i>=2&&i<=4) dk.push(ni(box(.62,h,.14,0,h/2,R-.02).rotateY(a+Math.PI/16))); if(i===5) g.push(ni(box(.95,.16,.3,0,.1,R+.05).rotateY(a+Math.PI/16))); } } mk(g,dk,YD+i*DC,h); }
// cantiere trovato nel 1547: basamento e pilastri
{ const g=[slab(1.0,.25),slab(.6,Y0)]; temple.add(sh(mergeGeometries(g),matC)); }
const found=new THREE.Group(); temple.add(found); { const g=[]; for(const a of[-1,1])for(const b of[-1,1]) g.push(ni(box(2.3,5.2,2.3,a*3.1,Y0+2.6,b*3.1)),ni(box(2.65,.4,2.65,a*3.1,Y0+5.2,b*3.1))); found.add(sh(mergeGeometries(g),old)); }
// cupola (dopo Michelangelo)
const YC=YD+ND*DC, DHh=6.0, rd=f=>4.2*Math.pow(1-Math.pow(f*.93,2.15),.62), NR=12, dome=[];
for(let i=0;i<NR;i++){ const f0=i/NR,f1=(i+1)/NR, h=DHh/NR; const pts=[]; for(let k=0;k<=3;k++){ const f=f0+(f1-f0)*k/3; pts.push(new THREE.Vector2(rd(f),k/3*h)); } const G=new THREE.Group(); G.position.y=YC+i*h; const m=sh(new THREE.LatheGeometry(pts,96),matC); m.material=matCd(); G.add(m); const g=[]; const r0=rd(f0),r1=rd(f1), L=Math.hypot(h,r0-r1), an=Math.atan2(r0-r1,h); for(let k=0;k<16;k++) g.push(ni(new THREE.BoxGeometry(.42*(1-.45*f0),L*1.03,.26).rotateX(-an).translate(0,h/2,(r0+r1)/2+.08).rotateY(k*Math.PI/8))); if(i===2||i===5||i===8) for(let k=0;k<16;k++){ const z=.34*(1-.4*f0); g.push(ni(box(z*1.2,z*1.5,.4,0,h/2,(r0+r1)/2+.12).rotateY((k+.5)*Math.PI/8))); } G.add(sh(mergeGeometries(g),matC)); temple.add(G); dome.push(G); }
function matCd(){ return std('#DAD7CF',{side:THREE.DoubleSide}); }
const lant=new THREE.Group(); lant.position.y=YC+DHh-.02; temple.add(lant); const ballM=std('#D4FF3A',{emissive:'#D4FF3A',emissiveIntensity:.3});
{ const g=[]; const cyl=(a,b,h,y,n=32)=>g.push(ni(new THREE.CylinderGeometry(a,b,h,n).translate(0,y+h/2,0))); cyl(1.35,1.5,.3,0); cyl(.62,.62,1.5,.3); for(let k=0;k<16;k++) g.push(ni(new THREE.CylinderGeometry(.075,.075,1.5,8).translate(0,1.05,1.0).rotateY(k*Math.PI/8))); cyl(1.2,1.2,.2,1.8); cyl(1.0,1.1,.18,2); lant.add(sh(mergeGeometries(g),matC)); lant.add(sh(new THREE.ConeGeometry(.85,1.5,32).translate(0,2.93,0),ballM)); lant.add(sh(new THREE.SphereGeometry(.36,24,18).translate(0,3.85,0),ballM)); }
const HTOT=YC+DHh+4.3, NM=NB+ND;

const NW=40, NT=40, CUBE=1.28; const bodyG=new RoundedBoxGeometry(1,1,1,3,.07), blocks=[];
for(let i=0;i<NW;i++){ const m=std('#D4FF3A',{transparent:true}); const b=sh(bodyG,m); scene.add(b); const a=rnd(i+20)*Math.PI*2, dr=i%2, rr=dr?4.6:5.2+rnd(i)*2.4, y=dr?YD+rnd(i+3)*4:Y0+.6+rnd(i+3)*7.4; blocks.push({b,m,p:new THREE.Vector3(Math.cos(a)*rr,y,Math.sin(a)*rr*.95)}); }
// logo
const logo=[]; { const p=(x,y)=>logo.push(new THREE.Vector3((x-3.5)*CUBE,(y+.5)*CUBE+.25,0)); const hw=[2,3,4,4,4,4,3,2], ar=[[0,1],[1,2],[2,3],[3],[3],[2,3],[1,2],[0,1]]; for(let y=0;y<8;y++){ for(let i=0;i<hw[y];i++) p(3-i,y); ar[y].forEach(i=>p(4+i,y)); } }
const cells=[...document.querySelectorAll('.cell')], kind=cells.map(c=>c.dataset.k), hs=[...Array(40).keys()].sort((a,b)=>((a*17+5)%40)-((b*17+5)%40));

const build=t=>{ // g: fase Gaudi' 0..1, r: dopo il 1926 0..1
  if(t<T.rew0) return {g:1,r:0,all:1}; if(t<T.g0){ const k=1-io(seg(t,T.rew0,T.rew1)); return {g:k,r:0,all:k}; }
  return {g:seg(t,T.g0,T.g1),r:seg(t,T.r0,T.r1),all:0}; };
window.steps=[]; for(let i=0;i<NM;i++) steps.push([T.g0+i*(T.g1-T.g0)/NM,0]); for(let i=0;i<13;i++) steps.push([T.r0+(T.r1-T.r0)*i/13,1]);

function frame(t){ const mix=(a,b,k)=>({d:Math.exp(lerp(Math.log(a.d),Math.log(b.d),k)),y:lerp(a.y,b.y,k),az:lerp(a.az,b.az,k),el:lerp(a.el,b.el,k),x:lerp(a.x,b.x,k)});
  const full=Ht=>{ const h=Ht/.9; return {d:h/Math.tan(Math.PI/12)+3,y:.5625*h*.98,az:0,el:5,x:0}; };
  const gk=t<T.rew0?1:t<T.g0?1-.1*io(seg(t,T.rew0,T.g0)):.9+.1*ss(seg(t,T.r0-.1,T.r1-.1)); let c=full(HTOT*gk); c.az=lerp(34,-26,ss(seg(t,.6,12.2))); c.el=8;
  const tip={d:lerp(43,40,seg(t,0,1)),y:YC+2.4,az:lerp(-60,0,seg(t,0,1.6)),el:lerp(68,56,seg(t,0,1)),x:0}; c=mix(tip,c,io(seg(t,.2,2.1)));
  const L={d:74,y:6.6,az:lerp(40,13,out(seg(t,12.5,14.2)))+lerp(5,-5,seg(t,13.2,15.5)),el:6,x:0}; return mix(c,L,io(seg(t,T.morph-.1,T.logo-.05))); }
const v=new THREE.Vector3(), q=new THREE.Quaternion(), e=new THREE.Euler(), tC=new THREE.Color(), $=id=>document.getElementById(id);
const show=(el,t,a,b,fi=.22,fo=.18,dy=26)=>{ const i=fi?out(seg(t,a,a+fi)):(t>=a?1:0), o=fo?seg(t,b-fo,b):(t>=b?1:0); el.style.opacity=(t<a&&fi)||t>=b?0:i*(1-o); el.style.transform=`translateY(${(1-i)*dy}px)`; };

window.seek=function(t){
  const f=frame(t), az=f.az*Math.PI/180, el=f.el*Math.PI/180; cam.position.set(f.x+Math.sin(az)*Math.cos(el)*f.d,f.y+Math.sin(el)*f.d,Math.cos(az)*Math.cos(el)*f.d); cam.lookAt(f.x,f.y,0); { const s=250*(1-io(seg(t,.2,2.1))); if(s>.5) cam.setViewOffset(W,H,0,-s,W,H); else cam.clearViewOffset(); } cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  const B=build(t), landed=t>=T.land1&&t<T.close, closing=t>=T.close-.01; const gone=io(seg(t,T.morph,T.morph+.75));
  temple.visible=gone<.999&&!closing; temple.scale.y=Math.max(1-gone,.001); temple.position.y=-gone*2;
  if(temple.visible){ const nM=B.all?NM*cl(B.all*1.9):NM*B.g; const hook=!!B.all; courses.forEach((c,i)=>{ const p=cl(nM-i), pb=hook?p:back(p); c.G.visible=p>.01; c.G.scale.set(1+.05*(1-p),Math.max(pb,.01)*.945,1+.05*(1-p)); c.a.material=hook?matH:matL; if(c.b) c.b.material=hook?dark:darkL; });
    found.visible=!hook||B.all<.6; const dn=hook?NR*cl((B.all-.5)*2.4):NR*cl(B.r*1.18); dome.forEach((d,i)=>{ const p=cl(dn-i); d.visible=p>.01; d.scale.y=Math.max(p,.01); });
    const lp=hook?cl((B.all-.8)*5):back(seg(B.r,.84,1)); lant.visible=lp>.01; lant.scale.setScalar(Math.max(lp,.01)); ballM.color.copy(hook?LIME:CREAM); ballM.emissive.copy(hook?LIME:CREAM); ballM.emissiveIntensity=hook?.3:.05; }
  const light=ss(seg(t,T.land0+.32,T.land1-.42)); ground.material.opacity=1-ss(seg(t,T.land0,T.land0+.4)); ground.visible=ground.material.opacity>.01&&!closing;
  let bg=tC.set('#101012').lerp(new THREE.Color('#F3F2EE'),light); if(t>=T.close-.22) bg.lerp(new THREE.Color('#0B0B0D'),seg(t,T.close-.22,T.close)); document.body.style.background='#'+bg.getHexString();
  const D=60, hh=D*Math.tan(cam.fov*Math.PI/360), pw=2*hh/H;
  blocks.forEach((bl,i)=>{ const {b,m}=bl; if(closing||landed||t<T.morph){ b.visible=false; return; } b.visible=true; m.opacity=1; m.emissive.set(0); m.color.copy(LIME); b.castShadow=b.receiveShadow=true;
    const lp=logo[hs[i]]; const a=cl((t-T.morph-rnd(i)*.32)/(T.logo-T.morph-.35)), ka=io(a), arc=Math.sin(a*Math.PI), an=i*2.4;
    b.position.set(lerp(bl.p.x,lp.x,ka)+Math.cos(an)*arc*4,lerp(bl.p.y,lp.y,ka)+arc*2,lerp(bl.p.z,lp.z,ka)+Math.sin(an)*arc*4); e.set(arc*(rnd(i)*4-2),arc*(rnd(i+5)*4-2),arc*(rnd(i+7)*3-1.5)); b.quaternion.setFromEuler(e);
    const cz=CUBE*.965; let S=[0,0,0].fill(lerp(1.75,cz,out(cl(a*1.6)))*out(cl((t-T.morph)/.16+.25))); let col=tC.copy(LIME), fl=0; const cell=i, kd=kind[cell], fin=kd==='r'?RED:kd==='b'?BLACK:GREY;
    const r=cells[cell].getBoundingClientRect(), dl=(cell/40)*.38, k0=cl((t-T.land0-dl)/(T.land1-T.land0-.42));
    if(k0>0){ const kb=io(k0); const tg=new THREE.Vector3((r.left+r.width/2-W/2)*pw,-(r.top+r.height/2-H/2)*pw,-D).applyMatrix4(cam.matrixWorld); const ar2=Math.sin(k0*Math.PI); b.position.lerp(tg,kb); b.position.addScaledVector(v.set(0,0,1).applyQuaternion(cam.quaternion),ar2*5*(.4+rnd(i+2))); b.quaternion.slerp(q.copy(cam.quaternion),kb); b.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(rnd(i)-.5,rnd(i+1)-.5,0).normalize(),(1-kb)*k0*5)); const sz=r.width*pw; S=[lerp(cz,sz,kb),lerp(cz,sz,kb),lerp(cz,sz*.06,kb**3)]; col.lerp(fin,ss(seg(k0,.45,.9))); fl=ss(seg(k0,.6,1)); }
    b.scale.set(...S); b.castShadow=k0<.3; b.receiveShadow=k0<.6; m.color.copy(col).multiplyScalar(1-fl); m.emissive.copy(col).multiplyScalar(Math.max(fl,.3*ss(ka)*(1-fl))); });
  renderer.render(scene,cam); $('gl').style.opacity=landed||closing?0:1;
  const ap=closing?0:ss(seg(t,T.land0+.55,T.land1-.1)); $('app').style.opacity=ap*(1-seg(t,T.close-.22,T.close)); cells.forEach(c=>c.style.background=landed?({r:'#DC2F18',b:'#121214',g:'#E0DED6'})[c.dataset.k]:'transparent');
  $('scroll').style.transform=`translateY(${io(seg(t,T.scr0,T.scr1))*window.SCROLL}px)`; { const k=out(seg(t,T.scr1-.05,T.scr1+.3)); $('comp').style.boxShadow=`0 0 0 ${2.2*k}px #D4FF3A`; $('comp').style.background=`rgba(212,255,58,${.14*k})`; }
  // testi
  show($('t1'),t,0,T.hookEnd,0,.2); $('scrim').style.opacity=1-seg(t,1.2,2);
  const inG=t>=T.g0&&t<T.q0-.05, yr=t<T.r0?Math.min(1564,1547+Math.floor(17*B.g+.2)):Math.round(1564+26*B.r); $('num').textContent=yr; $('num').style.color=yr>1564?'#F6F5F1':'#D4FF3A'; $('count').style.opacity=inG?out(seg(t,T.g0,T.g0+.15))*(1-seg(t,T.q0-.25,T.q0-.05)):0;
  show($('n1'),t,T.g1+.05,T.r0+.05); show($('n2'),t,T.r1+.02,T.q0-.05);
  show($('t2'),t,T.q0,T.morph-.02); show($('t3'),t,T.morph+.1,T.land0+.35); show($('t4'),t,T.land1-.25,T.close-.02); show($('t5'),t,T.close+.02,T.end+9,.28,0); show($('marchio'),t,T.close+.2,T.end+9,.3,0); $('veil').style.opacity=closing&&t>=T.close?1:0;
  return true; };

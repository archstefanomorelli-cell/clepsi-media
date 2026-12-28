import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const W=1080,H=1920;
const CREAM=new THREE.Color('#EFEDE6'), RED=new THREE.Color('#DC2F18'), BLACK=new THREE.Color('#121214'), GREY=new THREE.Color('#E0DED6'), LIME=new THREE.Color('#D4FF3A');
const T={ hookEnd:2.85, rew0:2.55, rew1:3.3, g0:3.4, g1:5.6, r0:7.0, r1:9.1, q0:10.3, morph:12.4, logo:13.65, land0:14.35, land1:15.5, scr0:16.25, scr1:16.8, close:18.3, end:19.9 };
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

// ---- facciata della Nativita' (Gaudi'), stilizzata e senza sculture
const temple=new THREE.Group(); scene.add(temple);
const DH=.95, matC=std('#EFEDE6'), matR=std('#DC2F18'), dark=std('#26262B'), darkR=std('#3A110B');
const ribs=(()=>{ const g=[]; for(let i=0;i<12;i++){ g.push(box(.17,1,.2,0,0,.93).rotateY(i*Math.PI/6)); g.push(box(.36,.13,.14,0,-.16,.86).rotateY((i+.5)*Math.PI/6)); g.push(box(.36,.13,.14,0,.2,.86).rotateY((i+.5)*Math.PI/6)); } g.push(new THREE.CylinderGeometry(1.03,1.03,.15,24).toNonIndexed()); g[g.length-1].translate(0,.425,0); return mergeGeometries(g.map(a=>a.index?a.toNonIndexed():a)); })();
const core=new THREE.CylinderGeometry(.8,.8,1,20);
const square=mergeGeometries([box(1.9,1,1.9),box(.26,1,.26,-.92,0,.92),box(.26,1,.26,.92,0,.92),box(.26,1,.26,.92,0,-.92),box(.26,1,.26,-.92,0,-.92),box(2.02,.12,2.02,0,.44,0)]);
const TW=[{x:-5.3,n:19,g:19},{x:-1.85,n:21,g:14},{x:1.85,n:21,g:13},{x:5.3,n:19,g:12}];
const pinG=(()=>{ const g=[]; const a=x=>g.push(x.index?x.toNonIndexed():x); a(new THREE.CylinderGeometry(.3,.46,1.3,12).translate(0,.65,0)); a(new THREE.SphereGeometry(.42,18,14).translate(0,1.45,0)); a(new THREE.CylinderGeometry(.2,.3,.7,12).translate(0,2,0)); return mergeGeometries(g); })();
const shieldG=mergeGeometries([new THREE.CylinderGeometry(.98,.98,.36,8).rotateY(Math.PI/8).rotateX(Math.PI/2).translate(0,3.15,0).toNonIndexed(), new THREE.CylinderGeometry(.42,.7,.3,8).rotateY(Math.PI/8).rotateX(Math.PI/2).translate(0,3.15,.2).toNonIndexed()]);
const beadG=(()=>{ const g=[]; for(let i=0;i<8;i++) g.push(new THREE.SphereGeometry(.2,14,10).translate(Math.cos((i+.5)*Math.PI/4)*1.05,3.15+Math.sin((i+.5)*Math.PI/4)*1.05,0)); g.push(new THREE.SphereGeometry(.16,12,10).translate(0,4.45,0)); return mergeGeometries(g); })();
const towers=TW.map((tw,k)=>{ const G=new THREE.Group(); G.position.x=tw.x; temple.add(G); const H0=tw.n*DH; const ds=[]; for(let i=0;i<tw.n;i++){ const y=(i+.5)/tw.n; const r=1.62*(1-.70*Math.pow(y,2.3)); const g=new THREE.Group(); g.position.y=i*DH; const sq=i<6; const a=sh(sq?square:ribs,matC), b=sq?null:sh(core,dark); a.scale.set(sq?1.62:r,DH,sq?1.62:r); a.position.y=DH/2; if(b){ b.scale.set(r,DH,r); b.position.y=DH/2; g.add(b); a.rotation.y=i*.13; } g.add(a); G.add(g); ds.push({g,a,b,i}); }
  const pin=new THREE.Group(); const pm=std('#EFEDE6'), sm=std('#D4FF3A',{emissive:'#D4FF3A',emissiveIntensity:.28}); const p1=sh(pinG,pm), p2=sh(shieldG,sm), p3=sh(beadG,pm); pin.add(p1,p2,p3); pin.scale.setScalar(k===1||k===2?1.05:.98); G.add(pin); return {G,ds,pin,pm,sm,...tw}; });
// portali
const arch=(w,h)=>{ const p=new THREE.Path(); p.moveTo(-w/2,0); p.lineTo(-w/2,h*.35); p.quadraticCurveTo(-w/2*.9,h*.8,0,h); p.quadraticCurveTo(w/2*.9,h*.8,w/2,h*.35); p.lineTo(w/2,0); return p; };
const portal=new THREE.Group(); temple.add(portal);
const mkPortal=(x,w,h,z,aw,ah,seed)=>{ for(let l=0;l<3;l++){ const k=1-l*.13; const s=new THREE.Shape(); const W2=w*k/2,HH=h*(1-l*.12); s.moveTo(-W2,0); const N=9; for(let i=0;i<=N;i++){ const f=i/N; const j=(i%2?.16:-.04)*(1-f*.6); s.lineTo(-W2*(1-Math.pow(f,1.15))-j,HH*(.3+.7*f)); } for(let i=N;i>=0;i--){ const f=i/N; const j=(i%2?.16:-.04)*(1-f*.6); s.lineTo(W2*(1-Math.pow(f,1.15))+j,HH*(.3+.7*f)); } s.lineTo(W2,0); s.closePath(); const g0=(1+ (2-l)*.0); s.holes.push(arch(aw*(1.28-l*.14)*g0,ah*(1.16-l*.08)));
    const g=new THREE.ExtrudeGeometry(s,{depth:.62,bevelEnabled:true,bevelSize:.07,bevelThickness:.07,bevelSegments:1,curveSegments:14}); const m=sh(g,matC); m.position.set(x,0,z+(l===0?0:l*.55)); portal.add(m); }
  const bk=new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(arch(aw*1.3,ah*1.18).getPoints(14))),dark); bk.position.set(x,0,z+.02); portal.add(bk);
  const dr=[]; for(let i=0;i<26;i++){ const f=.08+.84*rnd(seed+i), sd=i%2?1:-1; const yy=h*(.3+.7*f), xx=sd*w/2*(1-Math.pow(f,1.15)); const L=.5+rnd(seed+i+40)*.75; dr.push(new THREE.ConeGeometry(.13+.06*rnd(i+seed*2),L,6).rotateX(Math.PI).translate(x+xx*.92,yy-L/2+.05,z+.75+.2*rnd(i))); } portal.add(sh(mergeGeometries(dr),matC)); };
mkPortal(0,6.2,13.4,1.15,2.6,5.6,11); mkPortal(-4.55,4.3,9.4,1.0,1.7,4.1,57); mkPortal(4.55,4.3,9.4,1.0,1.7,4.1,93);
{ const st=[]; for(let i=0;i<8;i++) st.push(box(.16,1.5,.16).rotateZ(i*Math.PI/8)); const s=sh(mergeGeometries(st),std('#D4FF3A',{emissive:'#D4FF3A',emissiveIntensity:.25})); s.position.set(0,8.4,2.75); s.scale.setScalar(.95); portal.add(s); }
portal.add(sh(mergeGeometries([box(12.6,6.6,1.9,0,3.3,-.2),box(13.4,.3,4.6,0,.15,1.2),box(14.2,.18,5.6,0,.06,1.4)]),matC));

// cento cubi rossi: uno per anno, 1927-2026
const NW=100, NT=40, CUBE=1.28, WC=2.3; const bodyG=new RoundedBoxGeometry(1,1,1,3,.07), blocks=[];
const wallPos=i=>new THREE.Vector3((i%10-4.5)*WC,(Math.floor(i/10)+.5)*WC,-6.2);
const pick=[...Array(NW).keys()].sort((a,b)=>((a*37+11)%NW)-((b*37+11)%NW));
for(let i=0;i<NW;i++){ const m=std('#DC2F18',{transparent:true}); const b=sh(bodyG,m); scene.add(b); blocks.push({b,m,w:pick[i],p:wallPos(pick[i])}); }
// logo
const logo=[]; { const p=(x,y)=>logo.push(new THREE.Vector3((x-3.5)*CUBE,(y+.5)*CUBE+.25,0)); const hw=[2,3,4,4,4,4,3,2], ar=[[0,1],[1,2],[2,3],[3],[3],[2,3],[1,2],[0,1]]; for(let y=0;y<8;y++){ for(let i=0;i<hw[y];i++) p(3-i,y); ar[y].forEach(i=>p(4+i,y)); } }
const cells=[...document.querySelectorAll('.cell')], kind=cells.map(c=>c.dataset.k), hs=[...Array(40).keys()].sort((a,b)=>((a*17+5)%40)-((b*17+5)%40));

const build=t=>{ // g: fase Gaudi' 0..1, r: dopo il 1926 0..1
  if(t<T.rew0) return {g:1,r:0,all:1}; if(t<T.g0){ const k=1-io(seg(t,T.rew0,T.rew1)); return {g:k,r:0,all:k}; }
  return {g:seg(t,T.g0,T.g1),r:seg(t,T.r0,T.r1),all:0}; };
window.steps=[]; { const n=22; for(let i=0;i<n;i++) steps.push([T.g0+i*(T.g1-T.g0)/n,0]); const m=30; for(let i=0;i<m;i++) steps.push([T.r0+(T.r1-T.r0)*Math.pow(i/m,.85),1]); }

function frame(t){ const mix=(a,b,k)=>({d:Math.exp(lerp(Math.log(a.d),Math.log(b.d),k)),y:lerp(a.y,b.y,k),az:lerp(a.az,b.az,k),el:lerp(a.el,b.el,k),x:lerp(a.x,b.x,k)});
  const full=Ht=>{ const h=Ht/.9; return {d:h/Math.tan(Math.PI/12)+3,y:.5625*h*.98,az:0,el:5,x:0}; };
  const gk=t<T.rew0?1:t<T.g0?1-.55*io(seg(t,T.rew0,T.g0)):.45+.55*ss(seg(t,T.g0,T.g1-.2)); let c=full(24.8*gk); c.az=lerp(26,-24,ss(seg(t,.6,12.2)));
  const tip={d:lerp(13.2,16,seg(t,0,.6)),y:21.55,az:lerp(-20,-6,seg(t,0,.9)),el:-6,x:-5.3}; c=mix(tip,c,io(seg(t,.15,2.0)));
  const L={d:74,y:6.6,az:lerp(40,13,out(seg(t,12.5,14.2)))+lerp(5,-5,seg(t,13.2,15.5)),el:6,x:0}; return mix(c,L,io(seg(t,T.morph-.1,T.logo-.05))); }
const v=new THREE.Vector3(), q=new THREE.Quaternion(), e=new THREE.Euler(), tC=new THREE.Color(), $=id=>document.getElementById(id);
const show=(el,t,a,b,fi=.22,fo=.18,dy=26)=>{ const i=fi?out(seg(t,a,a+fi)):(t>=a?1:0), o=fo?seg(t,b-fo,b):(t>=b?1:0); el.style.opacity=(t<a&&fi)||t>=b?0:i*(1-o); el.style.transform=`translateY(${(1-i)*dy}px)`; };

window.seek=function(t){
  const f=frame(t), az=f.az*Math.PI/180, el=f.el*Math.PI/180; cam.position.set(f.x+Math.sin(az)*Math.cos(el)*f.d,f.y+Math.sin(el)*f.d,Math.cos(az)*Math.cos(el)*f.d); cam.lookAt(f.x,f.y,0); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  const B=build(t), landed=t>=T.land1&&t<T.close, closing=t>=T.close-.01; const gone=io(seg(t,T.morph,T.morph+.75));
  temple.visible=gone<.999&&!closing; temple.scale.y=Math.max(1-gone,.001); temple.position.y=-gone*2;
  if(temple.visible){ const pp=B.all?B.all:ss(seg(B.g,0,.5)); portal.scale.y=Math.max(pp,.002); portal.visible=pp>.004;
    towers.forEach((w,k)=>{ const total=w.n; const nG=B.all?total*B.all:w.g*cl(B.g*1.04); const extra=(total-w.g)*cl(B.r*1.9-k*.12); const n=B.all?nG:nG+extra;
      w.ds.forEach(d=>{ const p=cl(n-d.i); d.g.visible=p>.01; if(!d.g.visible) return; d.g.scale.set(1+.08*(1-p),p,1+.08*(1-p)); const red=!B.all&&d.i>=w.g; d.a.material=red?matR:matC; if(d.b) d.b.material=red?darkR:dark; });
      const done=B.all?B.all:cl((n-(total-.2))/.2); const pk=B.all?ss(seg(B.all,.55,1)):back(cl(k===0?seg(B.g,.93,1):seg(B.r,.55+k*.06,.72+k*.06))); w.pin.visible=done>.01&&pk>.01; w.pin.scale.setScalar(Math.max(pk,.001)*(k===1||k===2?1.05:.98)); w.pin.position.y=Math.min(n,total)*DH-.05;
      const redTip=!B.all&&k>0; w.pm.color.copy(redTip?RED:CREAM); w.sm.color.copy(redTip?RED:LIME); w.sm.emissive.copy(redTip?RED:LIME); }); }
  const light=ss(seg(t,T.land0+.32,T.land1-.42)); ground.material.opacity=1-ss(seg(t,T.land0,T.land0+.4)); ground.visible=ground.material.opacity>.01&&!closing;
  let bg=tC.set('#101012').lerp(new THREE.Color('#F3F2EE'),light); if(t>=T.close-.22) bg.lerp(new THREE.Color('#0B0B0D'),seg(t,T.close-.22,T.close)); document.body.style.background='#'+bg.getHexString();
  const D=60, hh=D*Math.tan(cam.fov*Math.PI/360), pw=2*hh/H;
  blocks.forEach((bl,i)=>{ const {b,m}=bl; const born=B.all?0:cl((B.r*1.06*NW-bl.w)/7); if(closing||landed||born<=.01){ b.visible=false; return; } b.visible=true; m.opacity=1; m.emissive.set(0); m.color.copy(RED); b.castShadow=b.receiveShadow=true;
    if(t<T.morph){ const k=back(born); b.position.copy(bl.p); b.position.y+=(1-born)*2.4; b.quaternion.identity(); b.scale.setScalar(WC*.955*Math.max(k,.01)); return; }
    if(i>=NT){ const a=cl((t-T.morph-rnd(i)*.25)/.6); b.position.copy(bl.p); b.position.y=Math.max(bl.p.y-26*a*a,0); b.scale.setScalar(WC*.955*(1-ss(a))+.001); b.rotation.set(a*2*(rnd(i)-.5),0,a*3*(rnd(i+1)-.5)); b.visible=a<.99; return; }
    const lp=logo[hs[i]]; const a=cl((t-T.morph-rnd(i)*.32)/(T.logo-T.morph-.35)), ka=io(a), arc=Math.sin(a*Math.PI), an=i*2.4;
    b.position.set(lerp(bl.p.x,lp.x,ka)+Math.cos(an)*arc*4,lerp(bl.p.y,lp.y,ka)+arc*2,lerp(bl.p.z,lp.z,ka)+Math.sin(an)*arc*4); e.set(arc*(rnd(i)*4-2),arc*(rnd(i+5)*4-2),arc*(rnd(i+7)*3-1.5)); b.quaternion.setFromEuler(e);
    const cz=CUBE*.965; let S=[0,0,0].fill(lerp(WC*.955,cz,out(cl(a*1.6)))); let col=tC.copy(RED).lerp(LIME,ss(cl(ka*1.2))), fl=0; const cell=i, kd=kind[cell], fin=kd==='r'?RED:kd==='b'?BLACK:GREY;
    const r=cells[cell].getBoundingClientRect(), dl=(cell/40)*.38, k0=cl((t-T.land0-dl)/(T.land1-T.land0-.42));
    if(k0>0){ const kb=io(k0); const tg=new THREE.Vector3((r.left+r.width/2-W/2)*pw,-(r.top+r.height/2-H/2)*pw,-D).applyMatrix4(cam.matrixWorld); const ar2=Math.sin(k0*Math.PI); b.position.lerp(tg,kb); b.position.addScaledVector(v.set(0,0,1).applyQuaternion(cam.quaternion),ar2*5*(.4+rnd(i+2))); b.quaternion.slerp(q.copy(cam.quaternion),kb); b.quaternion.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(rnd(i)-.5,rnd(i+1)-.5,0).normalize(),(1-kb)*k0*5)); const sz=r.width*pw; S=[lerp(cz,sz,kb),lerp(cz,sz,kb),lerp(cz,sz*.06,kb**3)]; col.lerp(fin,ss(seg(k0,.45,.9))); fl=ss(seg(k0,.6,1)); }
    b.scale.set(...S); b.castShadow=k0<.3; b.receiveShadow=k0<.6; m.color.copy(col).multiplyScalar(1-fl); m.emissive.copy(col).multiplyScalar(Math.max(fl,.3*ss(ka)*(1-fl))); });
  renderer.render(scene,cam); $('gl').style.opacity=landed||closing?0:1;
  const ap=closing?0:ss(seg(t,T.land0+.55,T.land1-.1)); $('app').style.opacity=ap*(1-seg(t,T.close-.22,T.close)); cells.forEach(c=>c.style.background=landed?({r:'#DC2F18',b:'#121214',g:'#E0DED6'})[c.dataset.k]:'transparent');
  $('scroll').style.transform=`translateY(${io(seg(t,T.scr0,T.scr1))*window.SCROLL}px)`; $('comp').style.background=t>T.scr1-.1?`rgba(212,255,58,${out(seg(t,T.scr1-.1,T.scr1+.2))})`:'transparent';
  // testi
  show($('t1'),t,0,T.hookEnd,0,.2); $('scrim').style.opacity=1-seg(t,1.2,2);
  const inG=t>=T.g0&&t<T.q0-.05, yr=t<T.r0?Math.round(1883+43*cl(B.g*1.02)):Math.round(1926+100*B.r); $('num').textContent=yr; $('num').style.color=yr>1926?'#FF4A2E':'#D4FF3A'; $('count').style.opacity=inG?out(seg(t,T.g0,T.g0+.15))*(1-seg(t,T.q0-.25,T.q0-.05)):0;
  show($('n1'),t,T.g1+.05,T.r0+.05); show($('n2'),t,T.r1+.02,T.q0-.05);
  const P=v.set(TW[0].x+1.3,19*DH+3.4,0).project(cam); const la=out(seg(t,T.g1+.15,T.g1+.4))*(1-seg(t,T.r0+.1,T.r0+.3)); $('lim').style.opacity=la; $('lim').style.left=((P.x+1)/2*W+14)+'px'; $('lim').style.top=((1-P.y)/2*H-40)+'px';
  show($('t2'),t,T.q0,T.morph-.02); show($('t3'),t,T.morph+.1,T.land0+.35); show($('t4'),t,T.land1-.25,T.close-.02); show($('t5'),t,T.close+.02,T.end+9,.28,0); show($('marchio'),t,T.close+.2,T.end+9,.3,0); $('veil').style.opacity=closing&&t>=T.close?1:0;
  return true; };

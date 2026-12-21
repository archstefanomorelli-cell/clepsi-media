import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const W=1080,H=1920, BH=0.85, BW=3.0, NB=24, CAPH=13.2, CUBE=1.28;
const CREAM=new THREE.Color('#EFEDE6'), RED=new THREE.Color('#DC2F18'), BLACK=new THREE.Color('#121214'), GREY=new THREE.Color('#E0DED6'), LIME=new THREE.Color('#D4FF3A');
const T={ hookEnd:2.95, rew0:2.65, rew1:3.35, b0:3.45, b6:5.2, red0:6.35, red1:9.0, morph:11.0, house:12.25, land0:13.35, land1:14.55, scr0:15.45, scr1:16.0, close:17.2, end:18.8 };
window.T=T;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,b)=>cl((t-a)/(b-a));
const ss=k=>k*k*(3-2*k), io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2, out=k=>1-Math.pow(1-k,3);
const back=k=>{const c=1.4;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2);};

// tempi dei blocchi
const steps=[]; for(let i=0;i<6;i++) steps.push([T.b0+i*(T.b6-T.b0)/6,(T.b6-T.b0)/6]);
{ const r=.9; let s=0; for(let i=0;i<18;i++) s+=Math.pow(r,i); let t=T.red0; for(let i=0;i<18;i++){const d=(T.red1-T.red0)*Math.pow(r,i)/s; steps.push([t,d]); t+=d;} }
window.steps=steps;
function nAt(t){
  if(t<T.rew0) return 24;
  if(t<T.b0) return 24*(1-io(seg(t,T.rew0,T.rew1)));
  if(t>=T.close-.01) return 24;
  let n=0; for(const [s,d] of steps){ if(t<=s) break; n+= back(cl((t-s)/Math.min(d,.3))); }
  return n;
}
function nSmooth(t){ // per l'inquadratura
  if(t<T.rew0) return 24; if(t<T.b0) return 24*(1-io(seg(t,T.rew0,T.b0)));
  if(t<T.red0) return 6*ss(seg(t,T.b0,T.b6));
  return 6+18*ss(seg(t,T.red0-.1,T.red1+.25));
}

const renderer=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true,canvas:document.getElementById('gl')});
renderer.setPixelRatio(1); renderer.setSize(W,H,false); renderer.setClearColor(0,0);
renderer.shadowMap.enabled=true; renderer.shadowMap.type=THREE.PCFShadowMap; renderer.toneMapping=THREE.NoToneMapping;
const scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(30,W/H,1,400);
const hemi=new THREE.HemisphereLight('#ffffff','#26262c',.95); scene.add(hemi);
const key=new THREE.DirectionalLight('#fff8ee',2.75); key.position.set(-26,46,34); key.castShadow=true; key.shadow.mapSize.set(2048,2048);
Object.assign(key.shadow.camera,{left:-32,right:32,top:42,bottom:-24,near:1,far:140}); key.shadow.bias=-.0006; key.shadow.normalBias=.03; key.shadow.radius=5; scene.add(key); scene.add(key.target); key.target.position.set(0,12,0);
const rim=new THREE.DirectionalLight('#cfd6ff',1.1); rim.position.set(30,24,-30); scene.add(rim);

const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.82,metalness:0,...o});
const box=(w,h,d,x=0,y=0,z=0)=>new THREE.BoxGeometry(w,h,d).translate(x,y,z);
const sh=(g,m)=>{const o=new THREE.Mesh(g,m);o.castShadow=o.receiveShadow=true;return o;};

// terreno sfumato
{ const c=document.createElement('canvas'); c.width=c.height=512; const x=c.getContext('2d'); const g=x.createRadialGradient(256,256,20,256,256,256); g.addColorStop(0,'#fff'); g.addColorStop(.35,'#999'); g.addColorStop(1,'#000'); x.fillStyle=g; x.fillRect(0,0,512,512);
  var ground=new THREE.Mesh(new THREE.PlaneGeometry(110,110),std('#34343b',{alphaMap:new THREE.CanvasTexture(c),transparent:true,depthWrite:false,dithering:true})); ground.rotation.x=-Math.PI/2; ground.receiveShadow=true; scene.add(ground); }

// blocchi
const bodyG=new RoundedBoxGeometry(1,1,1,3,.07);
const slabDet=(()=>{ const gs=[]; const w=BW; for(const sx of[-1,1])for(const sz of[-1,1]) gs.push(box(.52,BH,.52,sx*(w/2-.08),0,sz*(w/2-.08)));
  for(let i=0;i<5;i++){ const p=-.95+i*.475; for(const s of[-1,1]){ gs.push(box(.13,BH,.16,p,0,s*w/2)); gs.push(box(.16,BH,.13,s*w/2,0,p)); } }
  gs.push(box(w+.2,.09,w+.2,0,BH/2-.045,0)); return mergeGeometries(gs); })();
const NT=40, blocks=[];
for(let i=0;i<NT;i++){ const m=std(CREAM.clone(),{transparent:true}); const g=new THREE.Group(); const b=sh(bodyG,m); g.add(b); let d=null; if(i<NB){ d=sh(slabDet,m); g.add(d);} scene.add(g); blocks.push({g,b,d,m}); }

// testa della torre
const cap=new THREE.Group(); scene.add(cap);
const capM=std('#EFEDE6'), roofM=std('#8B8A87',{roughness:.6}), darkM=std('#2B2B30');
const clockTex=(()=>{ const S=1024,c=document.createElement('canvas'); c.width=c.height=S; const x=c.getContext('2d'); x.fillStyle='#D4FF3A'; x.fillRect(0,0,S,S); x.translate(S/2,S/2); x.strokeStyle=x.fillStyle='#121214';
  x.lineWidth=16; x.beginPath(); x.arc(0,0,492,0,7); x.stroke(); x.lineWidth=5; x.beginPath(); x.arc(0,0,440,0,7); x.stroke(); x.beginPath(); x.arc(0,0,300,0,7); x.stroke(); x.beginPath(); x.arc(0,0,96,0,7); x.stroke();
  for(let i=0;i<60;i++){ x.save(); x.rotate(i*Math.PI/30); x.fillRect(i%5?-3:-8,-484,i%5?6:16,40); x.restore(); }
  for(let i=0;i<24;i++){ x.save(); x.rotate(i*Math.PI/12); x.globalAlpha=.28; x.fillRect(-1.5,-298,3,200); x.restore(); }
  const R=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']; x.font='600 92px "Libre Baskerville","Liberation Serif",Georgia,serif'; x.textAlign='center'; x.textBaseline='middle'; R.forEach((r,i)=>{ x.save(); x.rotate(i*Math.PI/6); x.translate(0,-370); x.scale(.86,1.12); x.fillText(r,0,4); x.restore(); });
  const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; t.generateMipmaps=true; return t; })();
const faceM=new THREE.MeshBasicMaterial({map:clockTex}); const handM=new THREE.MeshBasicMaterial({color:'#121214'});
const hands=[];
{ let y=0; const add=(g,m)=>cap.add(sh(g,m)); const lay=(w,h,m=capM)=>{ add(box(w,h,w,0,y+h/2,0),m); y+=h; };
  lay(3.55,.18); lay(3.8,.2); const y0=y, h=3.6; add(box(3.4,h,3.4,0,y+h/2,0),capM);
  const post=[]; for(const a of[-1,1])for(const b of[-1,1]) post.push(box(.36,h,.36,a*1.73,y+h/2,b*1.73)); add(mergeGeometries(post),capM);
  for(let f=0;f<4;f++){ const G=new THREE.Group(); G.rotation.y=f*Math.PI/2; G.position.y=y0+h/2; cap.add(G);
    const fr=sh(mergeGeometries([box(2.95,.14,.2,0,1.5,0),box(2.95,.14,.2,0,-1.5,0),box(.14,2.95,.2,1.5,0,0),box(.14,2.95,.2,-1.5,0,0)]),capM); fr.position.z=1.74; G.add(fr);
    const d=new THREE.Mesh(new THREE.CircleGeometry(1.36,96),faceM); d.position.z=1.76; G.add(d);
    const ring=sh(new THREE.TorusGeometry(1.39,.07,12,96),capM); ring.position.z=1.77; G.add(ring);
    const hG=new THREE.ShapeGeometry(new THREE.Shape([[-.07,-.22],[.07,-.22],[.095,.45],[0,.86],[-.095,.45]].map(p=>new THREE.Vector2(...p))));
    const mG=new THREE.ShapeGeometry(new THREE.Shape([[-.05,-.3],[.05,-.3],[.045,1.0],[0,1.2],[-.045,1.0]].map(p=>new THREE.Vector2(...p))));
    const hh=new THREE.Mesh(hG,handM), mm=new THREE.Mesh(mG,handM), pin=new THREE.Mesh(new THREE.CircleGeometry(.12,32),handM); hh.position.z=1.79; mm.position.z=1.8; pin.position.z=1.805; G.add(hh,mm,pin); hands.push([hh,mm]); }
  y+=h; lay(3.9,.16); lay(4.1,.18);
  const pin=[]; for(const a of[-1,1])for(const b of[-1,1]){ pin.push(box(.34,.9,.34,a*1.8,y+.45,b*1.8).toNonIndexed()); pin.push(new THREE.ConeGeometry(.27,.95,4).rotateY(Math.PI/4).translate(a*1.8,y+1.37,b*1.8).toNonIndexed()); } add(mergeGeometries(pin),capM);
  const bh=1.7; add(box(2.6,bh,2.6,0,y+bh/2,0),darkM); const col=[]; for(let i=0;i<7;i++){ const p=-1.35+i*.45; for(const s of[-1,1]){ col.push(box(.15,bh,.15,p,y+bh/2,s*1.42)); col.push(box(.15,bh,.15,s*1.42,y+bh/2,p)); } } add(mergeGeometries(col),capM); y+=bh;
  lay(3.25,.2);
  const fr=(a,b,h,m)=>{ add(new THREE.CylinderGeometry(b/Math.SQRT2,a/Math.SQRT2,h,4,1).rotateY(Math.PI/4).translate(0,y+h/2,0),m); y+=h; };
  fr(3.25,1.75,2.1,roofM); lay(1.95,.14);
  { const bh=.85; add(box(1.2,bh,1.2,0,y+bh/2,0),darkM); const c=[]; for(let i=0;i<4;i++){const p=-.72+i*.48; for(const s of[-1,1]){c.push(box(.13,bh,.13,p,y+bh/2,s*.76));c.push(box(.13,bh,.13,s*.76,y+bh/2,p));}} add(mergeGeometries(c),capM); y+=bh; }
  lay(1.85,.14); fr(1.75,.1,3.1,roofM); add(new THREE.CylinderGeometry(.04,.05,.8,8).translate(0,y+.35,0),capM); add(new THREE.SphereGeometry(.14,16,12).translate(0,y+.3,0),capM);
  window.capTop=y+.7; }

// palazzo in secondo piano
const wing=new THREE.Group(); scene.add(wing);
{ const m=std('#4A4A53'), m2=std('#33333A'), dk=std('#17171A'); const L=36, X=2.4, zf=-1.2, mid=L/2+X;
  wing.add(sh(box(L,4.4,5,mid,2.2,zf-2.5),m));
  const rib=[],win=[],pin=[]; for(let i=0;i<=24;i++){ const x=X+i*1.5; rib.push(box(.3,4.9,.4,x,2.45,zf+.1)); if(i%4===0){ pin.push(box(.55,6.2,.55,x,3.1,zf+.1).toNonIndexed()); pin.push(new THREE.ConeGeometry(.42,1.5,4).rotateY(Math.PI/4).translate(x,6.95,zf+.1).toNonIndexed()); } if(i<24) for(let k=0;k<2;k++) for(let j=0;j<2;j++) win.push(box(.38,1.35,.06,x+.5+j*.5,1.15+k*2.0,zf+.02)); }
  for(let k=0;k<3;k++) rib.push(box(L,.16,.3,mid,.12+k*2.02,zf+.08)); rib.push(box(L,.3,.36,mid,4.45,zf+.08));
  wing.add(sh(mergeGeometries(rib),m),sh(mergeGeometries(pin),m),new THREE.Mesh(mergeGeometries(win),dk));
  const sp=new THREE.Shape([[-2.4,0],[2.4,0],[0,2.1]].map(p=>new THREE.Vector2(...p))); wing.add(sh(new THREE.ExtrudeGeometry(sp,{depth:L,bevelEnabled:false}).rotateY(Math.PI/2).translate(X,4.4,zf-2.5),m2));
  const c=(x,w,h,hs)=>{ wing.add(sh(new THREE.CylinderGeometry(w,w*1.05,h,8).translate(x,h/2,zf-3),m)); wing.add(sh(new THREE.ConeGeometry(w*1.02,hs,8).translate(x,h+hs/2,zf-3),m2)); }; c(12.5,1.5,8.2,6.5);
  wing.add(sh(box(4.6,14.5,4.6,30,7.25,zf-2.6),m)); }

// limite dei 6 anni
const limM=new THREE.MeshBasicMaterial({color:LIME,transparent:true}); const lim=new THREE.Mesh(mergeGeometries([box(4.7,.13,.13,0,0,2.3),box(4.7,.13,.13,0,0,-2.3),box(.13,.13,4.7,2.3,0,0),box(.13,.13,4.7,-2.3,0,0)]),limM); lim.position.y=6*BH; scene.add(lim);

// logo Clepsi: 40 cubi = meta' piena (26) + arco della meta' vuota (14)
const house=[]; { const p=(x,y)=>house.push(new THREE.Vector3((x-3.5)*CUBE,(y+.5)*CUBE+.25,0)); const hw=[2,3,4,4,4,4,3,2], arc=[[0,1],[1,2],[2,3],[3],[3],[2,3],[1,2],[0,1]];
  for(let y=0;y<8;y++){ for(let i=0;i<hw[y];i++) p(3-i,y); arc[y].forEach(i=>p(4+i,y)); } }
if(house.length!==NT) console.log('LOGO',house.length);
// caselle dell'app: indice -> casella. 24 della torre + 16 dalla testa
const cells=[...document.querySelectorAll('.cell')]; const kind=cells.map(c=>c.dataset.k);
const order=[]; { const rs=[],bs=[],gs=[]; kind.forEach((k,i)=>(k==='r'?rs:k==='b'?bs:gs).push(i)); const ext=[]; let q=[...bs]; for(let i=0;i<6;i++)order[i]=q.shift(); for(let i=6;i<23;i++)order[i]=rs[i-6]; order[23]=q.shift(); const rest=[...q,...gs]; for(let i=24;i<40;i++)order[i]=rest[i-24]; }
// posto nella casa: mescolato ma stabile
const hs=[...Array(40).keys()].sort((a,b)=>((a*17+5)%40)-((b*17+5)%40));
const rnd=i=>{const s=Math.sin(i*91.7+3.1)*43758.5;return s-Math.floor(s);};

function frame(t){ // inquadratura -> dist, target y, az, el
  const tower=n=>{ const Ht=n*BH+window.capTop; const h=Ht/.905; return {d:h/Math.tan(Math.PI/12),y:.5625*h*.985,az:0,el:4,x:0}; };
  const close={d:14.4,y:24*BH+.38+1.8+.62,az:9,el:-3,x:0};
  const mix=(a,b,k)=>({d:Math.exp(lerp(Math.log(a.d),Math.log(b.d),k)),y:lerp(a.y,b.y,k),az:lerp(a.az,b.az,k),el:lerp(a.el,b.el,k),x:lerp(a.x,b.x,k)});
  if(t>=T.close-.01){ return {...close,az:9+lerp(2.5,0,ss(seg(t,T.close,T.end))),d:lerp(15.2,14.4,out(seg(t,T.close,T.end)))}; }
  let c=tower(nSmooth(t)); c.az=lerp(30,-24,ss(seg(t,1,11))); 
  c=mix(close,c,io(seg(t,.12,2.0)));
  const hC={d:74,y:6.6,az:lerp(40,13,out(seg(t,11.2,12.9)))+lerp(5,-5,seg(t,11.8,14.2)),el:6,x:0};
  return mix(c,hC,io(seg(t,T.morph-.15,T.house)));
}
const v=new THREE.Vector3(), q=new THREE.Quaternion(), e=new THREE.Euler(), tmpC=new THREE.Color();
const $=id=>document.getElementById(id);
const show=(el,t,a,b,fi=.22,fo=.18,dy=26)=>{ const i=fi?out(seg(t,a,a+fi)):(t>=a?1:0), o=fo?seg(t,b-fo,b):(t>=b?1:0); const op=(t<a&&fi)||t>=b?0:i*(1-o); el.style.opacity=op; el.style.transform=`translateY(${(1-i)*dy}px)`; };

window.seek=function(t){
  const f=frame(t), az=f.az*Math.PI/180, el=f.el*Math.PI/180;
  cam.position.set(f.x+Math.sin(az)*Math.cos(el)*f.d,f.y+Math.sin(el)*f.d,Math.cos(az)*Math.cos(el)*f.d); cam.lookAt(f.x,f.y,0); cam.updateMatrixWorld(); cam.updateProjectionMatrix();
  const n=nAt(t), inTower=t<T.morph||t>=T.close-.01, landed=t>=T.land1&&t<T.close;
  const capY=n*BH; cap.position.y=capY; const cs=inTower?1:1-io(seg(t,T.morph,T.morph+.55)); cap.scale.setScalar(Math.max(cs,.001)); cap.visible=cs>.001; if(!inTower) cap.position.y=capY+ (1-cs)*5;
  const turns=n-24; for(const [h,m] of hands){ m.rotation.z=-turns*2*Math.PI*2; h.rotation.z=-(7/12*2*Math.PI+turns*2*Math.PI*2/12); }
  const wk=inTower?1:1-io(seg(t,T.morph,T.morph+.7)); wing.scale.y=Math.max(wk,.001); wing.visible=wk>.002;
  const light=ss(seg(t,T.land0+.32,T.land1-.42)); ground.material.opacity=(t>=T.close)?1:1-ss(seg(t,T.land0,T.land0+.4)); ground.visible=ground.material.opacity>.01;
  const bg=tmpC.set('#101012').lerp(new THREE.Color('#F3F2EE'),t>=T.close?0:light); document.body.style.background='#'+bg.getHexString();
  const limK=out(seg(t,T.b6-.05,T.b6+.3))*(1-seg(t,T.morph-.1,T.morph+.15)); lim.visible=limK>.01; limM.opacity=limK; lim.scale.set(lerp(1.5,1,limK),1,lerp(1.5,1,limK));

  // geometria dell'atterraggio sul piano parallelo allo schermo
  const D=60, hh=D*Math.tan(cam.fov*Math.PI/360), pw=2*hh/H;
  blocks.forEach((B,i)=>{
    const cream=CREAM; const cell=order[i], k=kind[cell]; const fin=k==='r'?RED:k==='b'?BLACK:GREY;
    let twCol=(i>=6&&i<24&&t>T.b0&&t<T.close-.01)?RED:cream;
    // torre
    const p=i<24?cl(n-i,0,1.15):0;
    if(inTower){ B.g.visible=i<24&&p>.01; if(!B.g.visible) return; const pp=1+.10*(1-cl(p)); B.g.position.set(0,i*BH+p*BH/2,0); B.g.quaternion.identity(); B.g.scale.set(pp,p,pp); B.b.scale.set(BW,BH,BW); B.d.visible=true; B.d.scale.setScalar(1); B.m.color.copy(twCol); B.m.emissive.set(0); B.m.opacity=1; B.b.castShadow=true; return; }
    if(landed){ B.g.visible=false; return; }
    B.g.visible=true; B.g.scale.setScalar(1);
    const hp=house[hs[i]]; const del=(i<24?(23-i)/24*.35:rnd(i)*.3); const a=cl((t-T.morph-del)/(T.house-T.morph-.35)); const ka=io(a);
    const src=i<24?v.set(0,(i+.5)*BH,0):v.set((rnd(i)-.5)*2,24*BH+1+rnd(i+9)*6,(rnd(i+3)-.5)*2);
    const arc=Math.sin(a*Math.PI); const ang=i*2.4; const px=lerp(src.x,hp.x,ka)+Math.cos(ang)*arc*5, py=lerp(src.y,hp.y,ka)+arc*3, pz=lerp(src.z,hp.z,ka)+Math.sin(ang)*arc*5;
    e.set((1-ka)*0+arc*(rnd(i)*4-2),arc*(rnd(i+5)*4-2),arc*(rnd(i+7)*3-1.5)); q.setFromEuler(e);
    const s0=i<24?[BW,BH,BW]:[.01,.01,.01]; const cz=CUBE*.965; const ks=out(cl(a*1.9)); let S=s0.map(s=>lerp(s,cz,i<24?ks:ka));
    B.g.position.set(px,py,pz); B.g.quaternion.copy(q);
    if(B.d){ const dk=1-cl(a*3.5); B.d.visible=dk>.02; B.d.scale.set(lerp(.9,1,dk),1,lerp(.9,1,dk)); }
    let col=tmpC.copy(twCol).lerp(LIME,ss(cl(ka*1.2))); let fl=0;
    // volo verso l'app
    const r=cells[cell].getBoundingClientRect(); const dl=(cell/40)*.38; const b=cl((t-T.land0-dl)/(T.land1-T.land0-.42)); 
    if(b>0){ const kb=io(b); const nx=(r.left+r.width/2-W/2)*pw, ny=-(r.top+r.height/2-H/2)*pw; const tgt=new THREE.Vector3(nx,ny,-D).applyMatrix4(cam.matrixWorld);
      const ar=Math.sin(b*Math.PI); B.g.position.lerp(tgt,kb); B.g.position.addScaledVector(new THREE.Vector3(0,0,1).applyQuaternion(cam.quaternion),ar*5*(.4+rnd(i+2)));
      const q2=cam.quaternion.clone(); B.g.quaternion.slerp(q2,kb); const rx=new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(rnd(i)-.5,rnd(i+1)-.5,0).normalize(),(1-kb)*b*5); B.g.quaternion.multiply(rx);
      const sz=r.width*pw; S=[lerp(cz,sz,kb),lerp(cz,sz,kb),lerp(cz,sz*.06,Math.pow(kb,3))]; col.lerp(fin,ss(seg(b,.45,.9))); fl=ss(seg(b,.6,1)); }
    B.b.scale.set(...S); B.b.castShadow=b<.3; B.b.receiveShadow=b<.6;
    B.m.color.copy(col).multiplyScalar(1-fl); B.m.emissive.copy(col).multiplyScalar(Math.max(fl,.3*ss(ka)*(1-fl)));
  });
  renderer.render(scene,cam);
  $('gl').style.opacity=landed||t>=T.close-.01?0:1;

  // app
  const ap=t>=T.close?0:ss(seg(t,T.land0+.55,T.land1-.1)); $('app').style.opacity=ap*(1-seg(t,T.close-.22,T.close)); cells.forEach(c=>c.style.background=landed?({r:'#DC2F18',b:'#121214',g:'#E0DED6'})[c.dataset.k]:'transparent');
  const sc=io(seg(t,T.scr0,T.scr1))*window.SCROLL; $('scroll').style.transform=`translateY(${sc}px)`;
  if(t>=T.close-.22&&t<T.close){ const k=seg(t,T.close-.22,T.close); document.body.style.background='#'+new THREE.Color('#F3F2EE').lerp(new THREE.Color('#0B0B0D'),k).getHexString(); }
  // testi
  show($('t1'),t,0,T.hookEnd,0,.2);
  const cnt=t>=T.b0&&t<T.red1+.12; const N=cl(Math.floor(n+.35),1,24); $('num').textContent=N; $('num').style.color=N>6?'#FF4A2E':'#D4FF3A';
  $('count').style.opacity=cnt?out(seg(t,T.b0,T.b0+.15)):0;
  { let p=0; for(const [s] of steps) if(t>=s) p=Math.max(0,1-(t-s)/.16); $('num').style.transform=`scale(${1+.07*p})`; }
  const L=v.set(2.35,6*BH,2.3).project(cam); const la=out(seg(t,T.b6+.1,T.b6+.35))*(1-seg(t,T.morph-.3,T.morph-.1)); $('lim').style.opacity=la; $('lim').style.left=((L.x+1)/2*W+22)+'px'; $('lim').style.top=((1-L.y)/2*H-34)+'px';
  show($('t2'),t,T.red1+.15,T.morph-.02);
  show($('t3'),t,T.morph+.35,T.land0+.35);
  show($('t4'),t,T.land1-.25,T.close-.02);
  show($('t5'),t,T.close+.02,T.end+9,.28,0); show($('marchio'),t,T.close+.2,T.end+9,.3,0);
  $('scrim').style.opacity=t>=T.close-.3?0:1-seg(t,1.1,1.9);
  $('veil').style.opacity=t>=T.close?1:0;
  return true;
};

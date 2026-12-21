/* Face two: a line you draw, and the structure that has to hold it up. */
window.Bridge=(()=>{
const N=6,hts=[.5,1.1,1.5,2.7,3.5,5.2],vel=hts.map(()=>0),now=[0,0,0,0,0,0];let on=()=>{};
const api={hts,on:f=>on=f,frame(){},screen:()=>[0,0],pull(){},set(i,v){hts[i]=Math.max(0,Math.min(6.4,v));on()}};
try{
const T=THREE,cv=document.getElementById('c-bridge'),hero=document.getElementById('bridge');
const R=new T.WebGLRenderer({canvas:cv,antialias:true});R.setClearColor(0xcdf43a,1);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(24,1,.1,300);scene.fog=new T.Fog(0xcdf43a,60,120);
scene.add(new T.HemisphereLight(0xffffff,0xa9cf1c,.72));const sun=new T.DirectionalLight(0xffffff,.62);sun.position.set(-9,16,14);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-15,right:15,top:14,bottom:-14,near:1,far:60});sun.shadow.bias=-.001;sun.shadow.normalBias=.04;scene.add(sun);
const L=18,xs=i=>-L/2+i*L/(N-1),blk=new T.MeshStandardMaterial({color:0x14170d,roughness:.6}),wht=new T.MeshStandardMaterial({color:0xffffff,roughness:.85}),lim=new T.MeshStandardMaterial({color:0xcdf43a,roughness:.8});
const Y=x=>{let u=(x+L/2)/L*(N-1);u=Math.max(0,Math.min(N-1.0001,u));const i=u|0,f=u-i,g=k=>now[Math.max(0,Math.min(N-1,k))],a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);return b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))};
const mesh=(g,m,p)=>{const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;(p||scene).add(o);return o};
/* deck */
const SEG=120,dg=new T.BoxGeometry(L+1.6,.34,3,SEG,1,1),dp=dg.attributes.position,d0=dp.array.slice(),deck=mesh(dg,blk);
const stripe=new T.BoxGeometry(L+1.6,.02,.16,SEG,1,1),stp=stripe.attributes.position,s0=stp.array.slice();mesh(stripe,lim);
/* piers */
const B=-9,piers=[],truss=()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.strokeStyle='#14170d';x.lineWidth=15;x.strokeRect(0,0,128,128);x.lineWidth=11;x.beginPath();x.moveTo(0,0);x.lineTo(128,128);x.moveTo(128,0);x.lineTo(0,128);x.stroke();const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t};
const unit=(w,d)=>{const g=new T.BoxGeometry(w,1,d);g.translate(0,.5,0);return g};
const kinds='AWCAWACWAWCAWAC'.split('');
kinds.forEach((k,i)=>{const x=-L/2+.35+i*(L-.7)/(kinds.length-1),g=new T.Group();g.position.set(x,B,0);scene.add(g);
 if(k==='A'){mesh(unit(.92,1.9),wht,g);g.face=mesh(new T.BoxGeometry(.62,.42,.06),blk,g);g.eyes=[-.13,.13].map(e=>{const m=mesh(new T.BoxGeometry(.1,.14,.03),lim,g);m.position.set(e,0,1);return m})}
 else if(k==='W'){const t=truss();g.t=t;const m=new T.MeshStandardMaterial({map:t,alphaTest:.5,transparent:false,side:T.DoubleSide});mesh(unit(.86,1.5),m,g);g.kids=g.children[0]}
 else for(const[a,b]of[[-.22,.5],[0,.8],[.22,.5]])mesh((()=>{const c=new T.CylinderGeometry(.075,.075,1,12);c.translate(a,.5,b);return c})(),blk,g);
 g.h=0;g.v=0;g.x=x;g.k=k;piers.push(g)});
/* people walking the deck */
const folk=[...Array(9)].map((_,i)=>{const g=new T.Group(),m=i%3?blk:wht;const b=mesh(new T.CylinderGeometry(.13,.17,.55,12),m,g);b.position.y=.42;const h=mesh(new T.SphereGeometry(.15,16,12),m,g);h.position.y=.85;g.legs=[-.07,.07].map(z=>{const l=mesh(new T.CylinderGeometry(.045,.045,.3,8),m,g);l.position.set(0,.12,z);return l});g.o=i/9;g.z=(i%3-1)*.75;scene.add(g);return g});
/* the number, rolled uphill */
const ball=mesh(new T.IcosahedronGeometry(.62,1),new T.MeshStandardMaterial({color:0xffffff,flatShading:true,roughness:.7}));
const pole=mesh(new T.CylinderGeometry(.06,.06,3,10),blk),fg=new T.PlaneGeometry(1.7,1,16,6),flag=mesh(fg,new T.MeshStandardMaterial({color:0xffffff,side:T.DoubleSide}));const f0=fg.attributes.position.array.slice();
/* far structures */
for(let i=0;i<26;i++){const h=2+((i*7.3)%5),m=mesh(new T.BoxGeometry(.7+(i%3)*.5,h*2,.7),new T.MeshBasicMaterial({color:i%2?0xbbe22c:0xc3ea32}));m.castShadow=m.receiveShadow=false;m.position.set(-26+i*2.1,-9+h,-17-(i%4)*2)}
let W=0,Hh=0,mx=0,my=0,narrow=false,last=0;
const size=()=>{const w=hero.clientWidth,h=hero.clientHeight;if(!w||(w===W&&h===Hh))return;W=w;Hh=h;R.setPixelRatio(Math.min(devicePixelRatio,w<700?1.75:2));R.setSize(w,h,false);cam.aspect=w/h;narrow=w/h<.95;cam.updateProjectionMatrix()};
const wave=(p,o,s)=>{for(let i=0;i<p.count;i++)p.array[i*3+1]=o[i*3+1]+Y(o[i*3])+s;p.needsUpdate=true};
api.frame=ms=>{size();const s=ms/1000,dt=Math.min(.033,s-last||.016);last=s;
 for(let i=0;i<N;i++){vel[i]+=((hts[i]-now[i])*130-vel[i]*13)*dt;now[i]+=vel[i]*dt}
 wave(dp,d0,0);dg.computeVertexNormals();wave(stp,s0,.18);
 for(const g of piers){const want=Y(g.x)-B-.1;g.v+=((want-g.h)*60-g.v*9)*dt;g.h+=g.v*dt;const h=Math.max(.1,g.h);if(g.k==='A'){g.children[0].scale.y=h;g.face.position.set(0,h-.75,.96);g.eyes.forEach(e=>{e.position.y=h-.75;e.scale.y=(s*1.3+g.x)%3<.12?.15:1})}else if(g.k==='W'){g.children[0].scale.y=h;g.t.repeat.set(1,h/.9)}else g.children.forEach(c=>c.scale.y=h)}
 folk.forEach((g,i)=>{const v=(s*.022+g.o)%1,x=-L/2+v*(L-1.6);g.position.set(x,Y(x)+.17,g.z);g.legs.forEach((l,j)=>l.rotation.z=Math.sin(s*8+i+j*Math.PI)*.5)});
 const bv=.5+.32*Math.sin(s*.16-1),bx=-L/2+bv*L;ball.position.set(bx,Y(bx)+.78,.2);ball.rotation.z=-bx/.62;
 const ex=L/2+.35,ey=Y(ex);pole.position.set(ex,ey+1.6,-.6);flag.position.set(ex-.88,ey+2.6,-.6);const fp=fg.attributes.position;for(let i=0;i<fp.count;i++)fp.array[i*3+2]=Math.sin(f0[i*3]*3+s*5)*.12*(.85-f0[i*3]);fp.needsUpdate=true;fg.computeVertexNormals();
 const a=W/Hh,D=narrow?48/a*.98+4:Math.max(44,84/a);cam.position.set((narrow?-.28:-.33)*D+mx*2,(narrow?11:8)+my*-1.2,D);cam.lookAt(narrow?.2:-D*.115,narrow?D*.058:3.6,0);scene.fog.near=D*1.25;scene.fog.far=D*2.4;cam.updateMatrixWorld();
 R.render(scene,cam)};
const v3=new T.Vector3();
api.screen=i=>{v3.set(xs(i),now[i]+.1,1.5).project(cam);return[(v3.x+1)/2*W,(1-v3.y)/2*Hh]};
/* screen pixels to world height, measured at the handle */
api.pull=(i,py)=>{const y=k=>{v3.set(xs(i),k,1.5).project(cam);return(1-v3.y)/2*Hh};const a=y(0),b=y(5);api.set(i,(py-a)/(b-a)*5)};
api.point=(x,y)=>{mx=x;my=y};
api.N=N;
}catch(e){console.warn('Bridge scene off:',e);api.off=true}
return api})();

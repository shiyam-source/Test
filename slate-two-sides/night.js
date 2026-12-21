/* Face one: a bed at night. A crew of small orange workers does marketing on the duvet. */
window.Night=(()=>{try{
const T=THREE,cv=document.getElementById('c-night'),hero=document.getElementById('night');
const R=new T.WebGLRenderer({canvas:cv,antialias:true});R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(30,1,.1,200);
const mat=(c,o)=>new T.MeshStandardMaterial(Object.assign({color:c,roughness:.75},o));
const add=(g,m,x,y,z,p)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;(p||scene).add(o);return o};
const rbox=(w,h,d,r)=>{r=Math.min(r,w/2-.001,h/2-.001);const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);const b=Math.min(r,d/2-.001)*.6,g=new T.ExtrudeGeometry(s,{depth:d-2*b,bevelSize:b*.5,bevelThickness:b,bevelSegments:4,curveSegments:8});g.translate(0,0,-(d-2*b)/2);return g};

/* light */
const hemi=new T.HemisphereLight(0xd3d8ff,0xff9cc4,.6);scene.add(hemi);
const key=new T.DirectionalLight(0xfff0d0,.55);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-11,right:11,top:9,bottom:-9,near:1,far:50});key.shadow.bias=-.0008;key.shadow.normalBias=.03;scene.add(key,key.target);

/* bed */
const wood=mat(0x3a1fb8),white=mat(0xfff6e9);
add(rbox(13.4,1.1,6.3,.4),wood,-.2,-1.35,0);
add(rbox(13,.9,6,.4),white,-.2,-.5,0);
const hb=add(rbox(6.9,4.6,.7,1.6),mat(0xff5a2a),6.6,.6,0);hb.rotation.y=Math.PI/2;
for(const x of[-6,6])for(const z of[-2.6,2.6])add(new T.CylinderGeometry(.24,.16,1.3,16),wood,x,-2.3,z);

/* duvet: the landscape */
const G=(v,m,s)=>Math.exp(-((v-m)**2)/(2*s*s));
const H=(x,z)=>{const e=Math.max(0,Math.abs(z)-3.1),f=Math.max(0,-6.6-x);
 return .12+G(z,.15,.95)*(.95+.35*G(x,1.6,1.1)+.5*G(x,-1.6,.8)+1.05*G(x,-5.2,.8)-.25*G(x,-3.4,.7))+.07*Math.sin(x*1.9+z*1.3)+.05*Math.sin(z*3.1-x*.7)-e*e*3.2-Math.min(1.6,e*1.2)-f*f*3-f};
const pal=['#ff8fc4','#ff4f7b','#ffd9ec','#ffb03a','#7fd0ff','#fff6e9','#ff6a13','#c9a3ff'];
const tc=document.createElement('canvas');tc.width=2048;tc.height=1536;const q=tc.getContext('2d'),P=256;
for(let i=0;i<8;i++)for(let j=0;j<6;j++){const X=i*P,Y=j*P,c=pal[(i*3+j*5)%8],d=pal[(i*3+j*5+3)%8];q.fillStyle=c;q.fillRect(X,Y,P,P);q.fillStyle=d;q.save();q.beginPath();q.rect(X,Y,P,P);q.clip();
 const k=(i+j*2)%4;if(k===0)for(let a=0;a<4;a++)for(let b=0;b<4;b++){q.beginPath();q.arc(X+32+a*64,Y+32+b*64,13,0,7);q.fill()}else if(k===1)for(let a=0;a<4;a++)q.fillRect(X+a*64+16,Y,20,P);else if(k===2){q.globalAlpha=.45;for(let a=0;a<3;a++){q.fillRect(X+a*86+24,Y,38,P);q.fillRect(X,Y+a*86+24,P,38)}}
 q.restore();q.strokeStyle='#ffffffcc';q.lineWidth=5;q.setLineDash([16,12]);q.strokeRect(X+11,Y+11,P-22,P-22);q.setLineDash([])}
const tex=new T.CanvasTexture(tc);tex.anisotropy=8;
const dg=new T.PlaneGeometry(11,8,180,130);dg.rotateX(-Math.PI/2);{const p=dg.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i)-2.4,z=p.getZ(i),y=H(x,z);if(Math.abs(z)>3.3)z=Math.sign(z)*(3.3+(Math.abs(z)-3.3)*.35);if(x<-6.85)x=-6.85+(x+6.85)*.3;p.setXYZ(i,x,Math.max(-1.25+.12*Math.sin(x*2.4),y),z)}dg.computeVertexNormals()}
const duvet=add(dg,mat(0xffffff,{map:tex,side:T.DoubleSide,roughness:.9}),0,0,0);
const fold=add(new T.PlaneGeometry(1,7,8,90),mat(0xfff6e9,{side:T.DoubleSide}),0,0,0,duvet);{const g=fold.geometry;g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i)+2.85,z=p.getZ(i);p.setXYZ(i,x,Math.max(-1.2,H(x,z)+.13+.1*Math.cos((x-2.85)*3.1)),Math.abs(z)>3.3?Math.sign(z)*(3.4+(Math.abs(z)-3.3)*.35):z)}g.computeVertexNormals()}

/* sleeper and pillow */
const pil=add(new T.SphereGeometry(1,48,32),mat(0xffd9ec),5,.45,.1);pil.scale.set(1.35,.62,2.3);
const head=new T.Group();head.position.set(4.5,1.55,.15);head.rotation.set(.5,-.35,-.25);scene.add(head);
const skin=mat(0xc98258),hair=mat(0x1b1036);
add(new T.SphereGeometry(.86,40,32),skin,0,0,0,head).scale.set(.95,1,1);
const h1=add(new T.SphereGeometry(.95,40,32),hair,.24,.13,-.08,head);h1.scale.set(.93,.98,1.03);
for(const[x,y,z,s]of[[.9,.5,.4,.42],[.95,.1,.8,.36],[.8,.75,-.3,.46],[.25,.95,.2,.4]])add(new T.SphereGeometry(s,24,18),hair,x,y,z,head);
for(const s of[-.3,.36]){const e=add(new T.TorusGeometry(.13,.028,8,20,Math.PI),hair,-.36+s*.05,.02+(s>0?.0:.0),0,head);e.position.set(-.62+(s+.3)*.55,.12-(s+.3)*.18,.62+(s+.3)*.24);e.rotation.set(0,-.55,Math.PI-.2)}
add(new T.SphereGeometry(.13,16,12),skin,-.5,-.12,.78,head);
add(new T.TorusGeometry(.1,.025,8,16,Math.PI),mat(0x8b3a2b),-.4,-.42,.68,head).rotation.set(.2,-.4,Math.PI);

/* crew */
const orange=mat(0xff6a13,{roughness:.45}),eye=mat(0x120a2a),lamp=new T.MeshBasicMaterial({color:0xfff2a8}),paper=mat(0xffffff);
const bodyG=rbox(.42,.46,.32,.14),legG=new T.CylinderGeometry(.055,.055,.18,8),eyeG=new T.SphereGeometry(.045,10,8),lampG=new T.SphereGeometry(.07,10,8),pageG=rbox(.44,.56,.03,.05);
const crew=[];for(let i=0;i<18;i++){const g=new T.Group();add(bodyG,orange,0,.4,0,g);g.legs=[-.1,.1].map(x=>add(legG,eye,x,.1,0,g));add(eyeG,eye,-.08,.46,.18,g);add(eyeG,eye,.08,.46,.18,g);add(lampG,lamp,0,.68,.06,g);if(i%3===0)add(pageG,paper,0,.98,0,g).rotation.z=.12;g.u={cx:-4.9+(i*2.37)%7,cz:[1.6,2.1,.2,-1.4,1.1][i%5],rx:.7+(i%4)*.28,rz:.25+(i%3)*.18,s:(.35+(i%5)*.09)*(i%2?1:-1),o:i*1.7,k:i};scene.add(g);crew.push(g)}

/* the page being rebuilt */
const pc=document.createElement('canvas');pc.width=512;pc.height=640;const pg=pc.getContext('2d'),ptex=new T.CanvasTexture(pc);
const site=new T.Group();site.position.set(-1.3,H(-1.3,-1.6)-.1,-1.7);site.rotation.y=.12;scene.add(site);
add(rbox(2.5,3.1,.16,.18),white,0,1.75,0,site);const pf=add(new T.PlaneGeometry(2.24,2.8),new T.MeshStandardMaterial({map:ptex,roughness:.9}),0,1.75,.13,site);pf.castShadow=false;
for(const x of[-1.42,1.42])add(new T.CylinderGeometry(.05,.05,3.6,8),wood,x,1.7,.35,site);
const plank=add(rbox(3.1,.09,.55,.03),mat(0xffb03a),0,1,.42,site);
let drawn=-1;const drawPage=k=>{k=Math.round(k*24)/24;if(k===drawn)return;drawn=k;pg.fillStyle='#fff';pg.fillRect(0,0,512,640);const B=[[0,0,512,150,'#ff8fc4'],[36,40,300,34,'#0a0f4f'],[36,90,200,20,'#0a0f4f'],[36,184,440,18,'#c9cbe6'],[36,216,400,18,'#c9cbe6'],[36,264,206,150,'#ffb03a'],[270,264,206,150,'#7fd0ff'],[36,446,440,18,'#c9cbe6'],[36,478,360,18,'#c9cbe6'],[36,530,190,62,'#ff6a13']];B.forEach(([x,y,w,h,c],i)=>{const a=Math.max(0,Math.min(1,k*B.length-i));pg.strokeStyle='#c9cbe6';pg.lineWidth=3;pg.setLineDash([10,8]);pg.strokeRect(x+2,y+2,w-4,h-4);pg.fillStyle=c;pg.fillRect(x,y,w*a,h)});ptex.needsUpdate=true};
const painters=[0,1].map(i=>{const g=crew[i];g.fixed=1;return g});

/* the number, as blocks at the foot of the bed */
const bars=[...Array(6)].map((_,i)=>add(rbox(.5,1,.5,.1),mat([0x7fd0ff,0xffb03a,0xff4f7b,0xc9a3ff,0xffffff,0xff6a13][i]),2.3-i*0,0,0));
bars.forEach((b,i)=>{b.position.x=.6+i*.62;b.position.z=-2;b.base=H(b.position.x,-2)});

/* post: paper planes */
const pv=new T.BufferGeometry();pv.setAttribute('position',new T.Float32BufferAttribute([0,0,.5,-.34,.06,-.35,0,0,-.3, 0,0,.5,0,0,-.3,.34,.06,-.35, 0,0,.5,0,-.17,-.3,0,0,-.3],3));pv.computeVertexNormals();
const planes=[...Array(9)].map((_,i)=>{const m=add(pv,mat(0xffffff,{side:T.DoubleSide,emissive:0x8890ff,emissiveIntensity:.25}),0,0,0);m.scale.setScalar(.9);m.o=i/9;m.d=[(i%3-1)*2.2,(i%4)*.9];return m});
/* bedside */
add(rbox(1.9,1.9,1.6,.2),wood,5.1,-1.6,4.35);const lap=add(rbox(1.15,.09,.8,.04),mat(0xe8e6ff),5.0,-.58,4.4);lap.rotation.y=.3;
const mug=add(new T.CylinderGeometry(.17,.14,.34,20),mat(0xff4f7b),5.62,-.47,4);

/* sky */
const moon=new T.Group();const mm=new T.MeshBasicMaterial({color:0xfff4d2});moon.add(new T.Mesh(new T.SphereGeometry(1.25,40,30),mm));for(const[x,y,s]of[[-.4,.35,.27],[.35,-.3,.35],[.45,.45,.16],[-.35,-.5,.18]]){const c=new T.Mesh(new T.CircleGeometry(s,24),new T.MeshBasicMaterial({color:0xe9dcb4}));c.position.set(x,y,1.27);moon.add(c)}scene.add(moon);
const sp=new Float32Array(260*3);for(let i=0;i<260;i++){sp[i*3]=((i*37.77)%70)-35;sp[i*3+1]=((i*13.13)%30)-6;sp[i*3+2]=-22-(i%7)}
const sg=new T.BufferGeometry();sg.setAttribute('position',new T.BufferAttribute(sp,3));const stars=new T.Points(sg,new T.PointsMaterial({color:0xffffff,size:.13,transparent:true}));scene.add(stars);
const cm=new T.MeshStandardMaterial({color:0x5d6cff,roughness:1}),clouds=[];for(const[x,y,z,s]of[[-9,-4,3,1.7],[-2,-5,4,2.1],[4,-5.2,4.6,1.8],[10,-4.2,2,2.2],[-12,-2.6,-7,2],[12,-1.4,-8,2.2]]){const g=new T.Group();for(const[a,b,c,r]of[[0,0,0,1],[1.1,-.15,.1,.8],[-1.1,-.2,0,.75],[.5,.45,-.3,.7],[2,-.35,0,.5],[-1.9,-.4,.1,.45]])g.add(new T.Mesh(new T.SphereGeometry(r,24,18),cm)).children.at(-1).position.set(a,b,c);g.position.set(x,y,z);g.scale.setScalar(s);scene.add(g);clouds.push(g)}

const S=[[0,'#3a35e8'],[.35,'#1f2fe6'],[.6,'#101ba8'],[.78,'#2a37ea'],[.88,'#ff9e93'],[1,'#ffc0a8']].map(([a,c])=>[a,new T.Color(c)]),sky=new T.Color();
let t=.38,W=0,Hh=0,mx=0,my=0,narrow=false;
const size=()=>{const w=hero.clientWidth,h=hero.clientHeight;if(!w||(w===W&&h===Hh))return;W=w;Hh=h;R.setPixelRatio(Math.min(devicePixelRatio,w<700?1.75:2));R.setSize(w,h,false);cam.aspect=w/h;narrow=w/h<.95;cam.fov=30;cam.updateProjectionMatrix()};
const frame=now=>{size();const s=now/1000,a=W/Hh;
 let i=0;while(i<S.length-2&&t>S[i+1][0])i++;const[k0,c0]=S[i],[k1,c1]=S[i+1];sky.copy(c0).lerp(c1,Math.max(0,Math.min(1,(t-k0)/(k1-k0))));R.setClearColor(sky,1);const day=Math.max(0,Math.min(1,(t-.76)/.16));
 cm.color.copy(sky).lerp(new T.Color('#ffffff'),.3+.35*day);stars.material.opacity=1-day;hemi.intensity=.62+.12*day;key.color.set(day>.5?0xffe2c0:0xdfe2ff);
 site.scale.setScalar(narrow?.82:1);const br=1+.035*Math.sin(s*1.35);duvet.scale.y=br;head.position.y=1.55+.03*Math.sin(s*1.35+.4);
 const D=narrow?Math.min(58,25/a):Math.max(23,37/Math.max(a,1.1));cam.position.set(-3.2+mx*1.2,8+D*.12-my*.8,D);cam.lookAt(narrow?0:-1.5,narrow?D*.085:3.05,0);
 const th=Math.sin(Math.PI*(.12+.8*t));moon.position.set(narrow?3.6+t*3.2:7.2+t*5.6,narrow?.5+th*1.6:1.4+th*4.4,-9);moon.lookAt(cam.position);mm.color.set(day>.6?0xffe27a:0xfff4d2);moon.scale.setScalar(narrow?.6:1.15);
 key.position.set(moon.position.x*.8+(day*-2),13,8);
 drawPage(Math.max(0,Math.min(1,(t-.12)/.5)));plank.position.y=2.55-1.9*Math.max(0,Math.min(1,(t-.12)/.5));
 bars.forEach((b,j)=>{const g=.25+Math.max(0,Math.min(1,(t-.45-j*.05)/.25))*(.4+j*.42);b.scale.y=g;b.position.y=b.base*br+g/2-.1});
 crew.forEach((g,n)=>{const u=g.u,w=s*u.s+u.o;let x,z,y,ry;if(g.fixed){x=site.position.x+(n?-.8:.7)+Math.sin(s*.7+n*2)*.35;z=site.position.z+.5;y=site.position.y+plank.position.y*site.scale.y+.05;ry=Math.PI+Math.sin(s*3+n)*.3}else{x=u.cx+Math.cos(w)*u.rx;z=u.cz+Math.sin(w)*u.rz;ry=Math.atan2(-Math.sin(w)*u.rx*u.s,Math.cos(w)*u.rz*u.s);y=0}
  if(day>0&&!g.fixed){const lx=-5+(n-2)*.52;x+=(lx-x)*day;z+=(2.35-z)*day;ry*=1-day}
  if(!g.fixed)y=H(x,z)*br+(day>.9?Math.abs(Math.sin(s*4+n*.5))*.22:Math.abs(Math.sin(s*7+n))*.05);
  g.position.set(x,y,z);g.rotation.y=ry;g.legs.forEach((l,j)=>l.position.z=Math.sin(s*9+n+j*Math.PI)*.07)});
 planes.forEach(p=>{const v=(s*.085+p.o)%1;p.position.set(1.2+v*13+Math.sin(v*5+p.d[0])*.4,1.4+v*5.2+p.d[1]*v,-1-v*4+p.d[0]*v);const n=v+.01;p.lookAt(1.2+n*13+Math.sin(n*5+p.d[0])*.4,1.4+n*5.2+p.d[1]*n,-1-n*4+p.d[0]*n);p.visible=t>.4&&day<.7;p.scale.setScalar(Math.min(1,v*6)*.95)});
 clouds.forEach((c,j)=>c.position.y+=Math.sin(s*.5+j)*.0012);
 R.render(scene,cam)};
return{frame,set(v){t=v},point(x,y){mx=x;my=y},moonAt(){const v=moon.position.clone().project(cam);return[(v.x+1)/2*W,(1-v.y)/2*Hh]}};
}catch(e){console.warn('Night scene off:',e);return null}})();

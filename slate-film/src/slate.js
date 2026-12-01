// Shared Slate character rig: fur-shell body, plush limbs, glossy eyes (with heart variant).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';

const furVS = /* glsl */`
uniform float uShell,uLen,uGrow,uTime,uWind,uGravity,uClump;
varying vec3 vObjPos; varying vec3 vObjN; varying vec3 vWN; varying vec3 vWP; varying float vH;
float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),
             mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){
  vec3 n=normalize(normal); float h=uShell; float L=uLen*uGrow;
  vec3 p=position+n*(L*h);
  vec3 cl=vec3(n3(position*7.0)-.5,n3(position*7.0+11.3)-.5,n3(position*7.0+23.1)-.5);
  vec3 cl2=vec3(n3(position*19.0+3.0)-.5,n3(position*19.0+41.3)-.5,n3(position*19.0+9.1)-.5);
  p+=(cl*2.0+cl2*1.4)*uClump*L*h*h;
  p.y-=uGravity*L*h*h;
  float w=sin(uTime*2.3+position.y*4.0+position.x*3.0)+0.5*sin(uTime*5.1+position.z*6.0);
  p.x+=w*uWind*L*h*h; p.z+=w*uWind*L*h*h*0.6;
  vObjPos=position; vObjN=n; vH=h;
  vec4 wp=modelMatrix*vec4(p,1.0);
  vWP=wp.xyz; vWN=normalize(mat3(modelMatrix)*n);
  gl_Position=projectionMatrix*viewMatrix*wp;
}`;
const furFS = /* glsl */`
uniform float uShell,uDensity,uExposure,uRim,uEyeR,uSpec,uFillAmt;
uniform vec3 uRoot,uTip,uRimColor,uKey,uKeyColor,uFill,uFillColor,uEyeL,uEyeRt,uAmb;
varying vec3 vObjPos; varying vec3 vObjN; varying vec3 vWN; varying vec3 vWP; varying float vH;
vec2 hh2(vec2 p){return fract(sin(vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3))))*43758.5453);}
float hh(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*91543.17);}
void main(){
  vec3 an=abs(vObjN);
  vec2 c=(an.x>an.y&&an.x>an.z)?vObjPos.yz+vec2(3.1,0.0):((an.y>an.z)?vObjPos.xz+vec2(0.0,7.7):vObjPos.xy);
  vec2 g=c*uDensity; vec2 cell=floor(g); vec2 f=fract(g);
  float md=9.0; float sh=0.0;
  for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){
    vec2 o=vec2(float(i),float(j)); vec2 r=hh2(cell+o); vec2 d=o+r-f; float dd=dot(d,d);
    if(dd<md){md=dd;sh=hh(cell+o);}
  }
  float h=vH; float sl=mix(0.45,1.0,sh);
  float de=min(length(vObjPos-uEyeL),length(vObjPos-uEyeRt));
  sl*=smoothstep(uEyeR*0.55,uEyeR*1.15,de)*0.4+0.6;
  if(h>0.001){ if(h>sl) discard; float q=h/sl; float rad=0.56*(1.0-q*q*q)+0.04; if(sqrt(md)>rad) discard; }
  vec3 N=normalize(vWN); vec3 V=normalize(cameraPosition-vWP);
  vec3 Lk=normalize(uKey), Lf=normalize(uFill);
  float dk=clamp(dot(N,Lk)*0.55+0.45,0.0,1.0);
  float df=clamp(dot(N,Lf)*0.5+0.5,0.0,1.0);
  float ao=mix(0.42,1.0,pow(h/sl,0.6)); ao*=mix(0.7,1.0,h);
  vec3 base=mix(uRoot,uTip,smoothstep(0.0,1.0,h)*mix(.6,1.,sh));
  vec3 col=base*(uKeyColor*dk*1.15+uFillColor*df*uFillAmt+uAmb)*ao;
  vec3 Hv=normalize(Lk+V); float th=dot(N,Hv);
  col+=uKeyColor*pow(sqrt(max(0.0,1.0-th*th)),48.0)*uSpec*h*h;
  float rim=pow(1.0-max(dot(N,V),0.0),2.2);
  col+=uRimColor*rim*uRim*(0.25+0.75*h);
  gl_FragColor=vec4(col*uExposure,1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

function heartShape() {
  const s = new THREE.Shape(); const x = 0, y = 0;
  s.moveTo(x, y + 0.25);
  s.bezierCurveTo(x, y + 0.25, x - 0.05, y + 0.5, x - 0.27, y + 0.5);
  s.bezierCurveTo(x - 0.55, y + 0.5, x - 0.55, y + 0.15, x - 0.55, y + 0.15);
  s.bezierCurveTo(x - 0.55, y - 0.05, x - 0.35, y - 0.27, x, y - 0.45);
  s.bezierCurveTo(x + 0.35, y - 0.27, x + 0.55, y - 0.05, x + 0.55, y + 0.15);
  s.bezierCurveTo(x + 0.55, y + 0.15, x + 0.55, y + 0.5, x + 0.27, y + 0.5);
  s.bezierCurveTo(x + 0.1, y + 0.5, x, y + 0.25, x, y + 0.25);
  return s;
}

export function buildSlate(opts = {}) {
  const light = {
    key: new THREE.Vector3(-0.55, 0.75, 0.6), keyColor: new THREE.Color(1.0, 0.93, 0.84),
    fill: new THREE.Vector3(0.7, -0.2, 0.5), fillColor: new THREE.Color(0.45, 0.5, 0.62),
    amb: new THREE.Color(0, 0, 0), fillAmt: { value: 0.45 },
  };
  const eyeBaseL = new THREE.Vector3(-0.115, 0.07, 0.47), eyeBaseR = new THREE.Vector3(0.115, 0.07, 0.47);
  const eyeL = eyeBaseL.clone(), eyeR = eyeBaseR.clone();
  const furGroups = [];
  const rimColors = [];
  function makeFur(geo, o) {
    const shared = {
      uLen: { value: o.len }, uGrow: { value: 1 }, uTime: { value: 0 }, uWind: { value: o.wind ?? 0.25 }, uGravity: { value: o.gravity ?? 0.35 },
      uClump: { value: o.clump ?? 0.35 }, uDensity: { value: o.density }, uExposure: { value: o.exposure ?? 1 },
      uRim: { value: o.rim ?? 0.8 }, uSpec: { value: o.spec ?? 0.25 }, uEyeR: { value: o.eyeR ?? 0.0 },
      uRoot: { value: new THREE.Color(o.root) }, uTip: { value: new THREE.Color(o.tip) }, uRimColor: { value: new THREE.Color(o.rimColor) },
      uKey: { value: light.key }, uKeyColor: { value: light.keyColor }, uFill: { value: light.fill }, uFillColor: { value: light.fillColor },
      uAmb: { value: light.amb }, uFillAmt: light.fillAmt, uEyeL: { value: eyeL }, uEyeRt: { value: eyeR },
    };
    const g = new THREE.Group();
    for (let i = 0; i < o.shells; i++) {
      const m = new THREE.ShaderMaterial({ uniforms: { ...shared, uShell: { value: i / (o.shells - 1) } }, vertexShader: furVS, fragmentShader: furFS });
      const mesh = new THREE.Mesh(geo, m); mesh.renderOrder = i; mesh.frustumCulled = false; g.add(mesh);
    }
    g.userData.u = shared; g.userData.baseWind = o.wind ?? 0.25; g.userData.baseRim = o.rim ?? 0.8;
    furGroups.push(g); return g;
  }

  const group = new THREE.Group();
  const body = new THREE.Group(); group.add(body);
  let bodyGeo = new RoundedBoxGeometry(0.96, 1.04, 0.9, 8, 0.22);
  bodyGeo.deleteAttribute('uv'); bodyGeo.deleteAttribute('normal'); bodyGeo = mergeVertices(bodyGeo, 1e-4);
  { const p = bodyGeo.attributes.position; const v = new THREE.Vector3();
    for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const k = 1 + 0.05 * (1 - Math.abs(v.y) / 0.52); v.x *= k; v.z *= k; if (v.y < 0) v.x *= 1 + 0.03 * (-v.y); p.setXYZ(i, v.x, v.y, v.z); }
    bodyGeo.computeVertexNormals(); }
  const bodyFur = makeFur(bodyGeo, { shells: opts.shells ?? 56, len: 0.09, density: 118, root: '#9a1c05', tip: '#ff5d24', rimColor: '#ff5a1c', rim: 1.3, wind: 0.3, gravity: 0.28, clump: 0.8, spec: 0.3, eyeR: 0.075, exposure: 1.2 });
  body.add(bodyFur);

  const eyeMat = new THREE.MeshPhysicalMaterial({ color: 0x020202, roughness: 0.55, clearcoat: 0.35, clearcoatRoughness: 0.4, envMapIntensity: 0.45, sheen: 1, sheenRoughness: 0.6, sheenColor: new THREE.Color(0x3a2a24) });
  const eyeGeo = new THREE.CapsuleGeometry(0.034, 0.07, 8, 16);
  const eyes = [eyeL, eyeR].map(() => { const e = new THREE.Mesh(eyeGeo, eyeMat); e.scale.set(1, 1, 0.55); body.add(e); return e; });
  const hg = new THREE.ExtrudeGeometry(heartShape(), { depth: 0.12, bevelEnabled: true, bevelThickness: 0.06, bevelSize: 0.05, bevelSegments: 4, curveSegments: 24 });
  hg.center();
  const heartMat = new THREE.MeshPhysicalMaterial({ color: 0x050202, roughness: 0.4, clearcoat: 0.6, envMapIntensity: 0.6, emissive: 0x2a0004 });
  const hearts = [0, 1].map(() => { const h = new THREE.Mesh(hg, heartMat); h.scale.setScalar(0.13); h.visible = false; body.add(h); return h; });

  function tube(points, r, seg = 48) { return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(points.map(a => new THREE.Vector3(...a))), seg, r, 18, false); }
  const limbOpts = { len: 0.028, density: 200, root: '#050404', tip: '#4a4440', rimColor: '#8a4a30', rim: 0.42, wind: 0.1, gravity: 0.1, clump: 0.3, spec: 0.9, exposure: 1.35 };
  const limbs = new THREE.Group(); body.add(limbs);
  const ls = opts.limbShells ?? 12;
  function limb(pts, r, shells, extraR) {
    const geos = [tube(pts, r)];
    for (const p of [pts[0], pts[pts.length - 1]]) { const s = new THREE.SphereGeometry(r, 24, 16); s.translate(...p); geos.push(s); }
    if (extraR) { const s = new THREE.SphereGeometry(extraR, 28, 20); s.translate(...pts[pts.length - 1]); geos.push(s); }
    geos.forEach(g => limbs.add(makeFur(g, { ...limbOpts, shells })));
  }
  for (const s of [-1, 1]) {
    limb([[s * 0.47, -0.06, 0.02], [s * 0.62, -0.2, 0.05], [s * 0.74, -0.18, 0.08], [s * 0.78, -0.06, 0.1]], 0.052, ls, 0.085);
    const t = new THREE.SphereGeometry(0.04, 20, 14); t.translate(s * 0.72, 0.0, 0.15); limbs.add(makeFur(t, { ...limbOpts, shells: 10 }));
  }
  limb([[-0.38, -0.5, -0.05], [-0.18, -0.6, 0.18], [0.12, -0.62, 0.3], [0.3, -0.6, 0.32]], 0.11, ls + 2, 0.13);
  limb([[0.38, -0.52, -0.08], [0.2, -0.63, 0.12], [-0.1, -0.66, 0.26], [-0.3, -0.63, 0.3]], 0.11, ls + 2, 0.13);

  let thread = null;
  if (opts.thread) {
    thread = new THREE.Mesh(new THREE.CylinderGeometry(0.0035, 0.0035, 30, 6), new THREE.MeshStandardMaterial({ color: 0xd8d2c8, roughness: 0.6, emissive: 0x221e1a }));
    thread.position.set(0, 0.52 + 15, 0); group.add(thread);
  }

  // state: blink (0 closed .. 1 open), look (x,y in -1..1), heart (0/1), windBoost
  function update(t, st = {}) {
    const open = st.open ?? 1, look = st.look ?? [0, 0], heart = st.heart ?? 0;
    eyeL.copy(eyeBaseL).add(new THREE.Vector3(look[0] * 0.07, look[1] * 0.05, 0));
    eyeR.copy(eyeBaseR).add(new THREE.Vector3(look[0] * 0.07, look[1] * 0.05, 0));
    [eyeL, eyeR].forEach((p, i) => {
      // keep eyes on the curved front: pull slightly back toward the edges
      const z = 0.068 - Math.abs(p.x) * 0.06;
      eyes[i].position.set(p.x, p.y, p.z + z); eyes[i].scale.y = Math.max(0.08, open); eyes[i].visible = heart < 0.5;
      hearts[i].position.set(p.x, p.y + 0.01, p.z + z + 0.01); hearts[i].visible = heart >= 0.5;
      const pulse = 1 + 0.12 * Math.sin(t * 30) * (heart >= 0.5 ? 1 : 0);
      hearts[i].scale.setScalar(0.13 * pulse);
    });
    for (const g of furGroups) { const u = g.userData.u; u.uTime.value = t; u.uWind.value = g.userData.baseWind + (st.windBoost ?? 0); if (st.grow !== undefined) u.uGrow.value = Math.max(0.02, st.grow); }
  }
  function setLight(o) {
    if (o.key) light.key.set(...o.key); if (o.keyColor) light.keyColor.set(o.keyColor);
    if (o.fill) light.fill.set(...o.fill); if (o.fillColor) light.fillColor.set(o.fillColor);
    if (o.amb) light.amb.set(o.amb); if (o.fillAmt !== undefined) light.fillAmt.value = o.fillAmt;
    if (o.rimColor || o.rim !== undefined) for (const g of furGroups) {
      if (g === bodyFur) { if (o.rimColor) g.userData.u.uRimColor.value.set(o.rimColor); if (o.rim !== undefined) g.userData.u.uRim.value = o.rim; }
    }
    if (o.exposure !== undefined) bodyFur.userData.u.uExposure.value = o.exposure;
  }
  update(0, {});
  return { group, body, eyes, hearts, thread, furGroups, update, setLight, light };
}

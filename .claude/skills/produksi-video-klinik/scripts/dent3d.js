// Gigi tiruan 3D satu mulut (atas + bawah) dengan bentuk gigi asli. export buildDenture(THREE) -> {group, set(opts)}
export function buildDenture(THREE){
 const G=new THREE.Group();
 // crown: sphere -> superellipse cross-section, profil per jenis gigi. +y = tepi gigit
 function crown(type,w,d,h){
  const g=new THREE.SphereGeometry(1,64,64);const p=g.attributes.position;const v=new THREE.Vector3();
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const {x,y,z}=v;const t=(y+1)/2;
   const a=Math.atan2(z,x);const n=type==='inc'?3.2:2.6;const se=1/Math.pow(Math.pow(Math.abs(Math.cos(a)),n)+Math.pow(Math.abs(Math.sin(a)),n),1/n);
   const r=Math.sqrt(Math.max(0,1-y*y));const len=Math.hypot(x,z)||1;
   let sx,sz,top=Math.pow(r,type==='inc'?0.22:type==='can'?0.5:0.3);
   if(type==='inc'){sx=w/2*(0.72+0.28*Math.sin(Math.min(1,t*1.25)*Math.PI/2));sz=d/2*(1-0.75*Math.pow(t,1.6));}
   else if(type==='can'){sx=w/2*(0.8+0.25*Math.sin(t*Math.PI*0.8))*(1-0.55*Math.pow(Math.max(0,t-0.55)/0.45,1.4));sz=d/2*(1-0.5*Math.pow(t,1.5));}
   else {sx=w/2*(0.82+0.18*Math.sin(Math.min(1,t*1.4)*Math.PI/2));sz=d/2*(0.85+0.15*Math.sin(t*Math.PI));}
   let X=x/len*se*r*0+Math.cos(a)*se*top*sx, Z=Math.sin(a)*se*top*sz;
   let Y=t*h;
   if(type==='mol'||type==='pre'){const k=Math.max(0,t-0.75)/0.25;Y+=k*h*0.06*(Math.cos(X/w*Math.PI*(type==='mol'?4:2))) ;}
   // permukaan labial sedikit cembung (z+)
   if(Z>0)Z*=1+0.12*Math.sin(t*Math.PI);
   p.setXYZ(i,X,Y,Z);}
  g.computeVertexNormals();return g;}
 const UP=[['inc',0.86,0.7,1.05],['inc',0.66,0.6,0.92],['can',0.76,0.8,1.05],['pre',0.7,0.85,0.82],['pre',0.66,0.85,0.78],['mol',1.0,1.05,0.72],['mol',0.9,1.0,0.66]];
 const LO=[['inc',0.54,0.58,0.88],['inc',0.6,0.6,0.9],['can',0.7,0.76,1.0],['pre',0.7,0.8,0.8],['pre',0.7,0.82,0.76],['mol',1.1,1.0,0.7],['mol',1.0,0.98,0.66]];
 const HUM=['#F3EBD6','#ECDDBC','#F6F0DF','#E6D5B0','#F1E6CB','#E9DAB6','#F4ECD9','#E2CFA6','#F0E4C6','#EADBB8','#F5EDD8','#E7D6B2','#EFE2C2','#E4D2AA'];
 const teeth=[];const baseM=new THREE.MeshPhysicalMaterial({color:'#EFE2C4',roughness:0.55,clearcoat:0.3});
 function arch(list,upper){const grp=new THREE.Group();G.add(grp);
  const A=upper?0.62:0.68; // bentuk lengkung z=-A x^2
  const pts=[];[-1,1].forEach(side=>{let s=0;list.forEach(([ty,w,d,h],i)=>{s+=w/2;
    // jarak sepanjang lengkung -> x (numerik)
    let x=0,acc=0;while(acc<s){const dx=0.005;acc+=Math.hypot(dx,2*A*x*dx);x+=dx;}
    const X=side*x,Z=-A*x*x;const ang=Math.atan(2*A*x)*side;
    const m=new THREE.MeshPhysicalMaterial({color:HUM[(i*2+(side>0?1:0)+(upper?0:3))%14],roughness:0.32,clearcoat:0.6,clearcoatRoughness:0.25});
    const mesh=new THREE.Mesh(crown(ty,w,d,h),m);const holder=new THREE.Group();holder.add(mesh);
    holder.position.set(X,0,Z);holder.rotation.y=-ang;if(upper){mesh.rotation.z=Math.PI;mesh.position.y=h;}else mesh.position.y=-h;
    // gigi atas: tepi gigit di y=0 mengarah ke bawah; bawah: tepi di y=0 mengarah ke atas
    
    holder.userData={upper,i,side,base:holder.position.clone(),h};grp.add(holder);teeth.push({holder,mesh,m,hum:m.color.clone(),i,side,upper});
    // gusi/dudukan: bulatan di leher gigi
    const gb=new THREE.Mesh(new THREE.SphereGeometry(1,32,24),baseM);gb.scale.set(w*0.52,0.2,d*0.3);gb.position.set(0,(upper?1:-1)*(h+0.14),-0.08);holder.add(gb);
    s+=w/2;pts.push(new THREE.Vector3(X,(upper?1:-1)*(h+0.32),Z-0.12));});});
  // pita dudukan sepanjang lengkung
  pts.sort((a,b)=>a.x-b.x);const curve=new THREE.CatmullRomCurve3(pts);const tube=new THREE.Mesh(new THREE.TubeGeometry(curve,80,0.4,24,false),baseM);tube.scale.set(1,1.0,1);grp.add(tube);
  return grp;}
 const U=arch(UP,true),L=arch(LO,false);U.position.set(0,-0.1,0.22);L.position.set(0,0.06,0);
 const porcM=new THREE.MeshPhysicalMaterial({color:'#F7F8F6',roughness:0.15,clearcoat:1,clearcoatRoughness:0.08});
 const BASE={ivory:'#EFE2C4',vulc:'#7E2E2E',acryl:'#E99A98'};
 function set(o){baseM.color.set(BASE[o.base||'ivory']);baseM.roughness=o.base==='ivory'?0.55:0.3;
  teeth.forEach(t=>{const ky=t.i+(t.side>0?0.5:0)+(t.upper?0:7);
   t.mesh.material=o.porc?porcM:t.m;
   const drop=(o.drop&&t.upper&&o.dropSet.includes((t.i+1)*t.side))?o.drop:0;
   t.holder.position.y=t.holder.userData.base.y-drop*3;t.holder.visible=drop<0.98;
   t.mesh.material.opacity=1;});
  }
 return {group:G,set,upper:U,lower:L};
}

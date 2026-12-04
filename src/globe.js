/* animated dotted globe for the home hero */
let GLB=null;
function initGlobe(){const cv=document.querySelector('canvas.ga-globe');if(!cv)return;if(GLB&&GLB.cv===cv)return;
 if(!GLB||!GLB.land){const W=720,H=360,oc=document.createElement('canvas');oc.width=W;oc.height=H;const c=oc.getContext('2d');c.scale(W/1000,H/500);c.fillStyle='#000';document.querySelectorAll('#wm path').forEach(p=>{try{c.fill(new Path2D(p.getAttribute('d')))}catch(e){}});
  const data=c.getImageData(0,0,W,H).data,land=[];for(let la=-58;la<=80;la+=1.6){const step=1.6/Math.max(.25,Math.cos(la*Math.PI/180));for(let lo=-180;lo<180;lo+=step){const x=Math.floor((lo+180)/360*W),y=Math.floor((90-la)/180*H);if(data[(y*W+x)*4+3]>100)land.push([la*Math.PI/180,lo*Math.PI/180])}}
  GLB={land}}
 GLB.cv=cv;const ctx=cv.getContext('2d');const P0=[48.85,2.35];
 const pins=P.map(p=>({la:p.ll[0]*Math.PI/180,lo:p.ll[1]*Math.PI/180,c:getComputedStyle(document.documentElement).getPropertyValue('--'+A(p.act[0]).tone).trim()||'#fff',ph:Math.random()*6}));
 let arcs=[],rot=0.18,last=performance.now(),tilt=0.38;
 function newArc(now){const t=pins[Math.floor(Math.random()*pins.length)];arcs.push({a:[P0[0]*Math.PI/180,P0[1]*Math.PI/180],b:[t.la,t.lo],t0:now})}
 function vec(la,lo){return [Math.cos(la)*Math.cos(lo),Math.cos(la)*Math.sin(lo),Math.sin(la)]}
 function proj(v,R,cx,cy){const [a,b,c]=v,cr=Math.cos(rot),sr=Math.sin(rot);const xp=a*cr+b*sr,yp=-a*sr+b*cr;const ct=Math.cos(tilt),stt=Math.sin(tilt);const Y=c*ct-xp*stt,D=xp*ct+c*stt;return [cx+yp*R,cy-Y*R,D]}
 function size(){const r=cv.getBoundingClientRect(),dp=Math.min(2,devicePixelRatio||1);cv.width=Math.round(r.width*dp);cv.height=Math.round(r.height*dp);ctx.setTransform(dp,0,0,dp,0,0);return [r.width,r.height]}
 let [w,h]=size();addEventListener('resize',()=>{if(cv.isConnected)[w,h]=size()});
 const RMq=matchMedia('(prefers-reduced-motion: reduce)').matches;
 function frame(now){if(!cv.isConnected)return;const dt=Math.min(50,now-last);last=now;if(!RMq)rot+=dt*0.00005;
  const narrow=w<760,R=narrow?w*.58:Math.min(w*.27,h*.5),cx=narrow?w*.5:w*.7,cy=narrow?h*.74:h*.56;
  ctx.clearRect(0,0,w,h);
  const g=ctx.createRadialGradient(cx-R*.3,cy-R*.4,R*.1,cx,cy,R*1.05);g.addColorStop(0,'rgba(60,110,190,.35)');g.addColorStop(1,'rgba(11,26,48,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(cx,cy,R*1.08,0,7);ctx.fill();
  ctx.strokeStyle='rgba(200,215,235,.18)';ctx.lineWidth=1;ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.stroke();
  for(const d of GLB.land){const q=proj(vec(d[0],d[1]),R,cx,cy);if(q[2]<0)continue;ctx.fillStyle=`rgba(214,226,242,${(.18+.62*q[2]).toFixed(2)})`;ctx.fillRect(q[0]-1,q[1]-1,2,2)}
  if(!RMq&&(!arcs.length||now-arcs[arcs.length-1].t0>900)&&arcs.length<4)newArc(now);
  arcs=arcs.filter(a=>now-a.t0<4200);
  for(const a of arcs){const k=Math.min(1,(now-a.t0)/1800),fade=now-a.t0>3000?1-(now-a.t0-3000)/1200:1;const A0=vec(...a.a),B0=vec(...a.b);ctx.strokeStyle=`rgba(255,72,60,${(.85*fade).toFixed(2)})`;ctx.lineWidth=1.6;ctx.beginPath();let pen=false;const N=48;for(let i=0;i<=N*k;i++){const t=i/N;let v=[A0[0]*(1-t)+B0[0]*t,A0[1]*(1-t)+B0[1]*t,A0[2]*(1-t)+B0[2]*t];const L=Math.hypot(...v)||1,lift=1+.18*Math.sin(Math.PI*t);v=v.map(x=>x/L*lift);const q=proj(v,R,cx,cy);if(q[2]<-.05){pen=false;continue}pen?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]);pen=true}ctx.stroke()}
  for(const p of pins){const q=proj(vec(p.la,p.lo),R,cx,cy);if(q[2]<0)continue;const pulse=RMq?0:(Math.sin(now/600+p.ph)+1)/2;ctx.fillStyle=p.c;ctx.globalAlpha=.25*(1-pulse)*q[2];ctx.beginPath();ctx.arc(q[0],q[1],4+pulse*9,0,7);ctx.fill();ctx.globalAlpha=.4+.6*q[2];ctx.beginPath();ctx.arc(q[0],q[1],3.6,0,7);ctx.fill();ctx.globalAlpha=1}
  const fr=vec(P0[0]*Math.PI/180,P0[1]*Math.PI/180),q=proj(fr,R,cx,cy);if(q[2]>0){ctx.fillStyle='#FF483C';ctx.beginPath();ctx.arc(q[0],q[1],3,0,7);ctx.fill()}
  if(!RMq)requestAnimationFrame(frame)}
 requestAnimationFrame(frame)}

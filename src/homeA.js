function heroArt(){const C=['#FF0000','#FF7800','#FFD700','#BEDD00','#5FD530','#00C1CE','#007EFF','#9B13D5'];const P=800,A=26;
 const wave=(y0,ph)=>{let d=`M0 ${y0}`;for(let x=0;x<=3200;x+=40)d+=` L${x} ${(y0+A*Math.sin(2*Math.PI*x/P+ph)).toFixed(1)}`;return d};
 let b='';C.forEach((c,i)=>{b+=`<g class="hw" style="animation-duration:${18+i*2.5}s"><path d="${wave(690+i*15,i*.32)}" fill="none" stroke="${c}" stroke-width="11" stroke-linecap="round"/></g>`});
 const W='#FFFFFF',G='#D6DEE8';
 const plat=`<g class="hb" style="animation-delay:-1s"><g transform="translate(250 500)"><rect x="0" y="60" width="10" height="110" fill="${G}"/><rect x="70" y="60" width="10" height="110" fill="${W}"/><rect x="140" y="60" width="10" height="110" fill="${G}"/><rect x="-14" y="52" width="180" height="16" rx="3" fill="${W}"/><rect x="0" y="22" width="44" height="30" fill="${W}"/><rect x="50" y="10" width="36" height="42" fill="${G}"/><rect x="92" y="28" width="40" height="24" fill="${W}"/><path d="M110 52 L124 -40 L138 52" fill="none" stroke="${W}" stroke-width="4"/><path d="M114 20 H134 M117 -4 H131" stroke="${W}" stroke-width="3"/><line x1="160" y1="52" x2="210" y2="0" stroke="${G}" stroke-width="4"/><g transform="translate(210 0)"><path class="hf" d="M0 0 C-8 -10 -4 -24 0 -34 C6 -24 8 -10 0 0Z" fill="#FFD700"/></g></g></g>`;
 const tank=`<g class="hb" style="animation-delay:-2.5s"><g transform="translate(590 560)"><rect x="0" y="0" width="90" height="80" rx="6" fill="${W}"/><rect x="56" y="0" width="34" height="80" rx="6" fill="${G}"/><ellipse cx="45" cy="0" rx="45" ry="10" fill="${W}"/><rect x="104" y="20" width="76" height="60" rx="6" fill="${W}"/><rect x="152" y="20" width="28" height="60" rx="6" fill="${G}"/><ellipse cx="142" cy="20" rx="38" ry="8" fill="${W}"/></g></g>`;
 const sol=`<g class="hb" style="animation-delay:-4s"><g transform="translate(910 580)">${[0,1,2].map(i=>`<path d="M${i*70} 40 L${i*70+56} 40 L${i*70+46} 70 L${i*70-10} 70Z" fill="${W}"/><path d="M${i*70} 40 L${i*70+28} 40 L${i*70+18} 70 L${i*70-10} 70Z" fill="${G}"/><rect x="${i*70+20}" y="70" width="4" height="22" fill="${W}"/>`).join('')}</g></g>`;
 const tur=(x,y,h,d)=>`<g transform="translate(${x} ${y})"><path d="M-5 0 L5 0 L2 ${-h} L-2 ${-h}Z" fill="${W}"/><g class="hr" style="transform-origin:0 ${-h}px;animation-duration:${d}s">${[0,120,240].map(a=>`<path transform="rotate(${a} 0 ${-h})" d="M0 ${-h} Q-8 ${-h-18} 0 ${-h-h*.45} Q4 ${-h-18} 0 ${-h}Z" fill="${W}"/>`).join('')}</g><circle cy="${-h}" r="4" fill="${G}"/></g>`;
 const winds=`<g class="hb" style="animation-delay:-3s">${tur(1220,680,190,6)}${tur(1360,690,240,7.5)}${tur(1490,690,170,5.5)}</g>`;
 const dots=[...Array(40)].map((_,i)=>`<circle class="hs" style="animation-delay:-${(i*0.37%4).toFixed(2)}s" cx="${(i*397)%1600}" cy="${(i*131)%420+30}" r="${1+(i%3)*.6}" fill="#fff"/>`).join('');
 return `<svg class="ga-te" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="hbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1830"/><stop offset="1" stop-color="#1B3A6B"/></linearGradient></defs><rect width="1600" height="1000" fill="url(#hbg)"/>${dots}${plat}${tank}${sol}${winds}${b}</svg>`}

Object.assign(D,{
 ga_k:['Atlas indépendant · 2025','Independent atlas · 2025'],
 ga_h1:['Comprendre TotalEnergies à travers __N__ projets.','Understanding TotalEnergies through __N__ projects.'],
 ga_hp:['Du champ gazier de la mer du Nord à la centrale solaire du Texas : les projets réels, expliqués avec les chiffres publiés.','From a North Sea gas field to a solar plant in Texas: real projects, explained with published figures.'],
 ga_ovk:['Aperçu 2025','2025 overview'],
 ga_ov:['TotalEnergies produit du pétrole, du gaz, du GNL et de l’électricité dans environ 120 pays. Cet atlas en raconte __N__ projets, du gisement jusqu’au client, avec les chiffres de ses rapports.','TotalEnergies produces oil, gas, LNG and electricity in about 120 countries. This atlas tells the story of __N__ of its projects, from the reservoir to the customer, with the figures from its reports.'],
 ga_dk:['La démarche','The approach'],ga_dp:['Cinq métiers, de l’exploration à la vente. Chaque fiche dit pourquoi, comment et où en est le projet.','Five businesses, from exploration to sales. Each page says why, how and where the project stands.'],
 ga_map:['Voir la carte','See the map'],
 ga_nk:['Nos chiffres','Key figures'],ga_nh:['Atlas,','Atlas,'],ga_nh2:['__N__ projets, __C__ pays.','__N__ projects, __C__ countries.'],
 ga_c1:['Production<br>d’hydrocarbures','Hydrocarbon<br>production'],ga_c2:['Ventes<br>de GNL','LNG<br>sales'],ga_c2t:['3ᵉ acteur mondial du GNL en 2025','World no. 3 in LNG in 2025'],ga_c3:['Électricité<br>produite','Electricity<br>generated'],
 ga_c3n:['dont 31,4 TWh renouvelables','of which 31.4 TWh renewable'],
 ga_mk:['La carte','The map'],ga_mh:['__C__ pays, un seul atlas.','__C__ countries, one atlas.'],
 ga_ak:['Les activités','The businesses'],ga_ay:['2025','2025'],ga_ayl:['Exercice publié le 27 mars 2026','Financial year published 27 March 2026'],ga_ap:['Une même compagnie, quatre façons de produire et de vendre l’énergie. Ouvrez une activité pour voir son chiffre clé et ses projets.','One company, four ways to produce and sell energy. Open a business to see its key figure and its projects.'],
 ga_fk:['À la une','Featured'],
 ga_ek:['Explorer','Explore'],ga_end:['Chaque fiche explique pourquoi un projet existe, comment il fonctionne et où il en est, avec la page du rapport pour vérifier chaque chiffre.','Each page explains why a project exists, how it works and where it stands, with the report page to check every figure.'],
 ga_cta:['Explorer les __N__ projets','Explore the __N__ projects'],contact:['Contact','Contact']
});
const HSEQ=[['h-off',T('Pétrole et gaz en mer','Offshore oil and gas'),'Tyra · Danemark'],['h-lng',T('Gaz naturel liquéfié','Liquefied natural gas'),'Rio Grande LNG · États-Unis'],['h-sol',T('Solaire et batteries','Solar and batteries'),'Danish Fields · États-Unis'],['h-wind',T('Éolien','Wind power'),'Mirny · Kazakhstan'],['h-ref',T('Bioraffinage et recyclage','Biorefining and recycling'),'Grandpuits · France']];
let SQT=null;function initSeq(){const w=document.querySelector('.sq-wrap');clearInterval(SQT);if(!w||w.querySelectorAll('.sq').length<2)return;clearInterval(SQT);const im=[...w.querySelectorAll('.sq')],sp=document.querySelector('.speed'),bar=$('sqb');let i=0;const RMq=matchMedia('(prefers-reduced-motion: reduce)').matches;const D=5200;
 const kick=()=>{if(bar){bar.style.transition='none';bar.style.width='0';void bar.offsetWidth;bar.style.transition=`width ${D}ms linear`;bar.style.width='100%'}};kick();
 SQT=setInterval(()=>{if(!w.isConnected){clearInterval(SQT);return}const a=im[i];i=(i+1)%im.length;const b=im[i];a.classList.remove('on');if(!RMq){a.classList.add('out');sp&&sp.classList.remove('go');void (sp&&sp.offsetWidth);sp&&sp.classList.add('go')}b.classList.add('on');setTimeout(()=>a.classList.remove('out'),1100);const k=HSEQ[i];$('sqn').textContent=String(i+1).padStart(2,'0')+' / '+String(HSEQ.length).padStart(2,'0');$('sqt').textContent=t(k[1]);$('sqp').textContent=k[2];kick()},RMq?7000:D)}
const FEAT=['grandpuits','tyra','rio-grande-lng','mirny','mero-4'].filter(i=>P_BY[i]);
function slide(){const p=P_BY[FEAT[st.fi]];return `<section class="ga-slide" id="slide"><div class="wrap ga-sin2"><div class="ga-sart" aria-hidden="true">${loupe(p,'slide')}</div><div class="ga-glass"><span class="ga-q" aria-hidden="true">“</span><p>${fx(t(p.pitch))}</p><hr><div class="ga-sn"><div><b>${esc(p.name)}</b><span>${esc(t(p.co))} · ${esc(t(ST[p.st]))}</span></div><a class="ga-pill sm" href="#${p.id}">${d('read')} <i>↗</i></a></div><span class="ga-cnt">${String(st.fi+1).padStart(2,'0')} / ${String(FEAT.length).padStart(2,'0')}</span></div><div class="ga-snav"><button class="ga-round" data-slide="-1" aria-label="${d('prev')}">←</button><button class="ga-round" data-slide="1" aria-label="${d('next')}">→</button></div></div></section>`}
function gallery(){return ''}
function home(){const L=P.filter(p=>st.act==='all'||p.act.includes(st.act)),sel=L.includes(P_BY[st.sel])?P_BY[st.sel]:L[0];
 const ep=A('ep').ops[0],lng=A('lng').ops[0],pw=A('power').ops[0],rc=A('rc').ops[0];
 const accs=[['ep',ep],['lng',lng],['power',pw],['rc',rc]];
 const mq=ACTS().map((a,i)=>`<span class="${i%2?'d':''}">${esc(t(a.n))}</span>`).join('<span class="sep">·</span>');
 return `<section class="ga-hero ga-one ga-topo-h"><div class="ga-topo" aria-hidden="true"></div><div class="ga-shade"></div><div class="wrap ga-hin"><div class="ga-top"><div><span class="br">[ ${d('ga_k')} ]</span><h1>${d('ga_h1')}</h1></div><p>${d('ga_hp')}</p></div></div><div class="ga-word" aria-hidden="true">Atlas</div></section>
 <section class="ga-ov wrap"><span class="br">[ ${d('ga_ovk')} ]</span><p class="rw ga-big">${d('ga_ov')}</p></section>
 <section class="ga-row wrap"><span class="br">[ ${d('ga_dk')} ]</span><div class="ga-dots" aria-hidden="true">${ACTS().map(a=>`<i style="--c:${col(a.id)}"></i>`).join('')}</div><p>${d('ga_dp')}</p><a class="ga-pill" href="#accueil" data-jump="ga-map">${d('ga_map')} <i>↗</i></a></section>
 <div class="ga-mq" aria-hidden="true"><div class="ga-mqt">${mq}<span class="sep">·</span>${mq}<span class="sep">·</span></div></div>
 <section class="ga-nums wrap"><div class="ga-nhead"><span class="br">[ ${d('ga_nk')} ]</span><h2><b>${d('ga_nh')}</b> <span>${d('ga_nh2')}</span></h2></div>
 <div class="ga-cards"><div class="ga-card ph"><span class="duo card-art"><img src="${SC('tyra','duo')}" alt=""></span><div class="ga-ct"><h3>${d('ga_c1')}</h3><span class="ga-ic">↗</span></div><div class="ga-cb"><small>${lang==='fr'?'Groupe : Exploration-Production + Integrated LNG':'Group: Exploration & Production + Integrated LNG'} · DEU 2025, p. 53</small><b>${cnt(2529)}<em>${fx(lang==='fr'?'kbep/j':'kboe/d')}</em></b></div></div>
 <div class="ga-card ph"><span class="duo card-art"><img src="${SC('ruwais-lng','duo')}" alt=""></span><div class="ga-ct"><h3>${d('ga_c2')}</h3><span class="ga-ic">≈</span></div><div class="ga-cb"><small>${d('ga_c2t')} · DEU 2025, p. 53</small><b>${cnt(lng.v[2],1)}<em>Mt</em></b></div></div>
 <div class="ga-card ph live"><div class="ga-svg duo">${SCI('grid','duo')}</div><div class="ga-ct"><h3>${d('ga_c3')}</h3><span class="ga-ic">⚡</span></div><div class="ga-cb"><small>${d('ga_c3n')} · DEU 2025, p. 54</small><b>${cnt(pw.v[2],1)}<em>TWh</em></b></div></div></div></section>
 <section class="ga-map wrap" id="ga-map"><div class="ga-mh"><span class="br">[ ${d('ga_mk')} ]</span><h2>${d('ga_mh')}</h2></div>${legend(st.act)}<div class="mapwrap side"><div id="hmapw">${homeMap(L,sel&&sel.id)}</div><div id="sel" aria-live="polite">${selCard(sel)}</div></div><p class="note">${d('mh2')} ${d('dl')}</p><p class="note">${d('asof')}</p></section>
 <section class="ga-acc wrap"><div class="ga-ahead"><div><b class="ga-yr">${d('ga_ay')}</b><span class="note">${d('ga_ayl')}</span></div><a class="ga-pill" href="#donnees">${d('n_donnees')} <i>↗</i></a><p>${d('ga_ap')}</p></div>
 ${accs.map(([id,o],i)=>{const a=A(id),pr=P.filter(p=>p.act[0]===id).slice(0,4);return `<details name="ga" ${i===0?'open':''}><summary><span class="ga-n">[${String(i+1).padStart(2,'0')}]</span><span class="ga-at"><span class="br">[ ${esc(t(a.sub))} ]</span><span class="ga-an">${esc(t(a.n))}</span></span><span class="ga-pm" aria-hidden="true"></span></summary><div class="ga-ab"><b class="ga-av" style="--c:${col(id)}">${fmt(o.v[2],o.v[2]%1?1:0)}<em>${fx(o.u)}</em></b><span class="note">${esc(t(o.l))}${id==='ep'?(lang==='fr'?' du secteur seul':' of the segment alone'):''} · 2025</span><p>${esc(t(a.desc))}</p><div class="ga-chips">${pr.map(p=>`<a href="#${p.id}">${esc(p.name)}</a>`).join('')}</div></div></details>`}).join('')}</section>
 ${slide()}
 <section class="ga-end wrap"><span class="br">[ ${d('ga_ek')} ]</span><p class="rw ga-big c">${d('ga_end')}</p><a class="ga-pill dark" href="#projets">${d('ga_cta')} <i>↗</i></a></section>`}

let TOPO_SVG='';
function initTopo(){const el=document.querySelector('.ga-topo');if(!el)return;if(!TOPO_SVG){
 const COLS=['#9B13D5','#6A3BE8','#007EFF','#00A9E0','#00C1CE','#5FD530','#BEDD00','#FFD700','#FFB000','#FF7800','#FF3C00','#FF0000'];
 const W=[[.0075,.0049,0,1.0],[-.0042,.0091,1.7,.8],[.012,-.0063,3.1,.55],[.0028,.0147,4.4,.45],[.016,.0105,2.2,.3]];
 const X0=-80,Y0=-80,WW=1760,HH=1160,S=20,nx=Math.ceil(WW/S)+1,ny=Math.ceil(HH/S)+1,G=new Float32Array(nx*ny);
 const f=(x,y)=>{let v=0;for(const a of W)v+=a[3]*Math.sin(a[0]*x+a[1]*y+a[2]);return v+.35*Math.sin(.0021*(x-1000)+.0028*(y-700))};
 for(let j=0;j<ny;j++)for(let i=0;i<nx;i++)G[j*nx+i]=f(X0+i*S,Y0+j*S);
 const L=COLS.length,groups=['','',''];
 for(let l=0;l<L;l++){const lv=-1.9+l*(3.8/(L-1));let d='';const r=v=>Math.round(v);
  for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const a=G[j*nx+i],b=G[j*nx+i+1],c=G[(j+1)*nx+i+1],dd=G[(j+1)*nx+i];const k=(a>lv?8:0)|(b>lv?4:0)|(c>lv?2:0)|(dd>lv?1:0);if(k===0||k===15)continue;
   const x=X0+i*S,y=Y0+j*S,T=[x+S*(lv-a)/(b-a),y],R=[x+S,y+S*(lv-b)/(c-b)],B=[x+S*(lv-dd)/(c-dd),y+S],Lf=[x,y+S*(lv-a)/(dd-a)];
   const sg=(p,q)=>{d+=`M${r(p[0])} ${r(p[1])}L${r(q[0])} ${r(q[1])}`};
   switch(k){case 1:case 14:sg(Lf,B);break;case 2:case 13:sg(B,R);break;case 3:case 12:sg(Lf,R);break;case 4:case 11:sg(T,R);break;case 6:case 9:sg(T,B);break;case 7:case 8:sg(Lf,T);break;case 5:sg(Lf,T);sg(B,R);break;case 10:sg(T,R);sg(Lf,B);break}}
  groups[l%3]+=`<path d="${d}" stroke="${COLS[l]}" stroke-width="${l%3===0?1.8:1.1}" opacity="${l%3===0?.95:.55}"/>`}
 const svgOf=g=>'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -40 1720 1080" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke-linecap="round">${g}</g></svg>`);
 const pins=[[.58,.22],[.71,.48],[.86,.3],[.64,.7],[.93,.62],[.79,.82],[.52,.45],[.9,.14],[.74,.2]].map((p,i)=>`<span class="tpp" style="left:${p[0]*100}%;top:${p[1]*100}%"><i style="animation-delay:-${(i*.7).toFixed(1)}s"></i></span>`).join('');
 TOPO_SVG=[0,1,2].map(i=>`<div class="px" data-k="${[10,22,36][i]}"><img class="tpi tp${i+1}" src="${svgOf(groups[i])}" alt="" decoding="async"></div>`).join('')+`<div class="px" data-k="48">${pins}</div>`}
 el.innerHTML=TOPO_SVG;
 const hero=el.closest('.ga-hero');if(!hero||hero.dataset.px||!matchMedia('(hover:hover) and (pointer:fine)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches)return;hero.dataset.px=1;
 let tx=0,ty=0,cx=0,cy=0,raf=0;const L=[...el.querySelectorAll('.px')].map(g=>[g,+g.dataset.k]);
 const step=()=>{cx+=(tx-cx)*.08;cy+=(ty-cy)*.08;L.forEach(([g,k])=>g.style.transform=`translate3d(${(cx*k).toFixed(2)}px,${(cy*k).toFixed(2)}px,0)`);raf=(Math.abs(tx-cx)>.001||Math.abs(ty-cy)>.001)?requestAnimationFrame(step):0};
 hero.addEventListener('pointermove',e=>{const r=hero.getBoundingClientRect();tx=(e.clientX-r.left)/r.width-.5;ty=(e.clientY-r.top)/r.height-.5;if(!raf)raf=requestAnimationFrame(step)},{passive:true});
 hero.addEventListener('pointerleave',()=>{tx=0;ty=0;if(!raf)raf=requestAnimationFrame(step)})}

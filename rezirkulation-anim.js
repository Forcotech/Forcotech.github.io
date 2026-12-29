/* © Silent Engineering di Romolo Vicari – ForCoTech
   Animation „Rezirkulation“ (Rechenzentren-Seiten in DE, EN, FR, IT, ES): Schnitt durch Kaltwassersätze auf dem Dach,
   im Wechsel ohne und mit Acoustic Pack; mit data-rez-anim="nische" ein Gerät in einer Fassadennische, mit "wind" ein Gerät hinter einem Dachaufbau. Prinzipdarstellung mit festgelegten Strömungswegen, KEINE Strömungssimulation.
   Ersetzt das Bild in <figure data-rez-anim>; ohne JavaScript bleibt das Bild stehen.
   Auch für das Post-Video genutzt: window.FCTRezAnim(el, {lang, post:true}).step(sekunden, 0|1). */
(function(){
const T={
 de:{b:['Ohne Acoustic Pack','Mit Acoustic Pack'],pp:['Pause','Abspielen'],p:['Warme Abluft wird wieder angesaugt','Zuluft strömt getrennt ein','Abluft tritt höher aus'],q:['Warme Abluft staut sich in der Nische','Zuluft strömt unten ein','Abluft wird ins Freie geführt'],r:['Wirbel zieht die Abluft herunter','Ausblas über der Wirbelzone'],w:'Weiß: Wind.',n:'Prinzipdarstellung, keine Strömungssimulation. Rot: warme Abluft, Blau: kühle Außenluft.'},
 en:{b:['Without acoustic pack','With acoustic pack'],pp:['Pause','Play'],p:['Warm exhaust air is drawn back in','Supply air enters separately','Exhaust leaves higher up'],q:['Warm exhaust builds up in the niche','Supply air enters at the bottom','Exhaust is ducted into the open'],r:['Vortex pulls the exhaust down','Discharge above the vortex zone'],w:'White: wind.',n:'Schematic, not a flow simulation. Red: warm exhaust air, blue: cool outdoor air.'},
 fr:{b:['Sans acoustic pack','Avec acoustic pack'],pp:['Pause','Lecture'],p:['L’air chaud rejeté est réaspiré','L’air neuf entre séparément','Rejet d’air plus haut'],q:['L’air chaud s’accumule dans la niche','L’air neuf entre en bas','L’air rejeté est guidé dehors'],r:['Le tourbillon rabat l’air rejeté','Rejet au-dessus du tourbillon'],w:'Blanc : vent.',n:'Schéma de principe, pas une simulation d’écoulement. Rouge : air chaud rejeté, bleu : air extérieur frais.'},
 it:{b:['Senza acoustic pack','Con acoustic pack'],pp:['Pausa','Riproduci'],p:['L’aria calda viene riaspirata','L’aria di mandata entra separata','Espulsione più in alto'],q:['L’aria calda ristagna nella nicchia','L’aria esterna entra in basso','L’aria espulsa è portata fuori'],r:['Il vortice richiama l’aria in basso','Espulsione sopra il vortice'],w:'Bianco: vento.',n:'Schema di principio, non una simulazione dei flussi. Rosso: aria calda espulsa, blu: aria esterna fresca.'},
 es:{b:['Sin acoustic pack','Con acoustic pack'],pp:['Pausa','Reproducir'],p:['El aire caliente vuelve a aspirarse','El aire de entrada va separado','Descarga a mayor altura'],q:['El aire caliente se acumula en el nicho','El aire exterior entra por abajo','El aire expulsado sale al exterior'],r:['El remolino arrastra el aire hacia abajo','Descarga sobre el remolino'],w:'Blanco: viento.',n:'Esquema de principio, no es una simulación de flujo. Rojo: aire caliente expulsado, azul: aire exterior fresco.'}
};
window.FCTRezAnim=function(el,opt){
  opt=opt||{};
  const t=T[opt.lang||document.documentElement.lang.slice(0,2)]||T.en,img=el.querySelector('img');
  const cv=document.createElement('canvas');cv.setAttribute('role','img');cv.setAttribute('aria-label',img?img.alt:t.n);
  if(img)img.replaceWith(cv);else el.prepend(cv);
  const x=cv.getContext('2d'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const nis=(opt.scene||el.dataset.rezAnim)==='nische',lee=(opt.scene||el.dataset.rezAnim)==='wind',U=nis?[500]:lee?[520]:[300,600,900],R=Math.random;
  let W=0,H=0,s=1,ox=0,oy=50,narrow=false,mode=0,h=0,play=!still&&!opt.post,auto=true,clock=0,wind=0,seen=true;
  // Pfadpunkte: [x, y, Streuung, Temperatur 0..1]
  const paths=[[],[]];
  const add=(m,n,p)=>paths[m].push({n,p});
  if(nis){
   // Nische: Rückwand bei x=360, Decke bei y=190, Fassade bei x=720
   for(const d of[-32,32])add(0,13,[[500+d,376,12,1],[525+d*.6,290,16,1],[590,222,14,.95],[690,212,12,.85],[775,175,18,.7],[815,70,28,.5]]);
   add(0,26,[[468,376,12,1],[458,290,14,1],[430,222,14,.97],[387,240,12,.94],[384,340,10,.9],[392,428,9,.86],[434,446,14,.8]]);
   add(0,26,[[532,376,12,1],[552,275,14,1],[606,222,13,.95],[668,245,13,.9],[664,340,12,.85],[622,428,10,.8],[566,446,14,.75]]);
   add(0,14,[[1180,440,45,0],[960,450,32,0],[730,455,20,0],[566,455,20,0]]);
   for(const d of[-32,32])add(1,26,[[500+d,376,12,1],[508+d*.8,325,8,1],[575,290,22,1],[700,288,24,1],[790,280,24,.9],[880,225,30,.75],[935,130,36,.55],[960,40,40,.4]]);
   add(1,28,[[1180,440,40,0],[960,450,28,0],[730,448,22,0],[566,446,22,0]]);
   add(1,20,[[1180,470,24,0],[960,470,16,0],[680,480,8,0],[560,494,2,0],[440,494,2,0],[412,470,5,0],[434,445,12,0]]);
  }else if(lee){
   // Dachaufbau x=170…340, Oberkante y=250; dahinter Wirbel im Uhrzeigersinn (am Boden Rückströmung zum Aufbau)
   for(const m of[0,1]){
    add(m,30,[[-120,200,55,-1],[120,190,40,-1],[330,185,34,-1],[560,m?195:215,32,-1],[800,330,34,-1],[960,420,30,-1],[1230,440,36,-1]]);
    add(m,m?10:5,[[356,300,8,0],[366,390,10,0],[400,440,12,0],[454,446,16,0]]);
    add(m,m?24:7,[[1180,455,24,0],[930,462,16,0],[720,458,14,0],[586,450,20,0]]);
   }
   for(const d of[-32,32])add(0,26,[[520+d,376,12,1],[536+d,305,16,1],[620,248,18,.95],[718,290,18,.9],[738,375,16,.84],[676,438,12,.78],[586,446,18,.72]]);
   add(0,10,[[552,376,12,1],[590,290,14,1],[690,262,20,.9],[830,380,24,.7],[960,430,24,.55],[1200,430,36,.4]]);
   for(const d of[-32,32])add(1,26,[[520+d,376,12,1],[520+d*.9,290,9,1],[520+d*.85,190,11,1],[570+d*.6,115,18,.9],[740,85,24,.7],[1180,80,40,.35]]);
  }else for(const c of U){
   const last=c===900,first=c===300;
   for(const d of[-32,32])add(0,20,[[c+d,376,14,1],[c+d+8,315,18,1],[c+d+75,235,28,.85],[c+d+260,155,45,.6],[c+d+560,95,60,.35]]);
   add(0,15,[[c+34,376,14,1],[c+58,322,13,1],[c+108,312,13,.92],[c+142,368,13,.85],[c+122,438,13,.78],[c+66,446,16,.7]]);
   if(!last)add(0,17,[[c+34,376,14,1],[c+62,318,13,1],[c+122,308,13,.92],[c+158,366,13,.85],[c+180,436,13,.78],[c+234,446,16,.7]]);
   for(const d of[-32,32])add(1,22,[[c+d,376,12,1],[c+d*.9,325,10,1],[c+d*.85,262,12,1],[c+d+45,175,24,.85],[c+d+240,105,38,.6],[c+d+560,65,45,.35]]);
   for(const m of[0,1]){
    if(first)add(m,24,[[c-340,400,55,0],[c-210,425,32,0],[c-110,440,22,0],[c-66,440,22,0]]);
    else add(m,m?14:6,[[c-190,120,30,0],[c-158,300,16,0],[c-132,415,12,0],[c-104,440,20,0],[c-66,440,20,0]]);
    add(m,m?14:6,[[c+110,120,30,0],[c+142,300,16,0],[c+134,415,12,0],[c+104,440,20,0],[c+66,440,20,0]]);
   }
  }
  const mk=a=>a.flatMap(o=>Array.from({length:Math.round(o.n*2.4)},()=>({p:o.p,t:R(),v:(.75+R()*.5)*(o.p.length>5?.2:.26),j:R()*2-1,k:R()*2-1,r:2+R()*2.4})));
  const P=paths.map(mk);
  const cr=(a,b,c,d,u)=>.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u*u*u);
  const at=(p,t,i)=>{const n=p.length-1,q=Math.min(n-1e-6,t*n),k=q|0;return cr(p[Math.max(0,k-1)][i],p[k][i],p[k+1][i],p[Math.min(n,k+2)][i],q-k)};
  const mix=(a,b,t)=>a.map((v,i)=>Math.round(v+(b[i]-v)*t));
  const col=t=>t<-.5?'225,231,235':t<.02?'108,197,238':mix([255,190,120],[255,58,48],Math.max(0,Math.min(1,(t-.3)/.7))).join();
  const box=(a,b,w,q,f)=>{x.fillStyle=f;x.fillRect(a,b,w,q)};
  const tube=(a,b,q)=>{x.fillStyle='#d5dade';x.beginPath();x.arc(a,b,q,0,7);x.fill();x.fillStyle='#7b848b';x.beginPath();x.arc(a,b,q*.45,0,7);x.fill()};
  const line=(...p)=>{x.beginPath();x.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.stroke()};
  const size=()=>{const w=cv.clientWidth;narrow=w<600||!!opt.post;const ww=narrow?620:1200;ox=narrow?(nis?290:140):0;s=w/ww;W=w;H=520*s;const d=Math.min(2,devicePixelRatio||1);cv.width=w*d;cv.height=H*d;x.setTransform(d,0,0,d,0,0);draw()};
  function pill(txt,wx,wy,tx,ty,a){if(a<.02||opt.plain)return;const f=Math.max(13,Math.min(17,14*s+3));x.globalAlpha=a;x.font=`600 ${f}px system-ui,sans-serif`;const w=x.measureText(txt).width+20,q=f+14;let X=(wx-ox)*s,Y=(wy-oy)*s;X=Math.max(w/2+8,Math.min(W-w/2-8,X));Y=Math.min(H-q/2-3,Y);x.strokeStyle='#fff';x.lineWidth=1.5;line(X,Y,(tx-ox)*s,(ty-oy)*s);x.fillStyle='#fff';x.fillRect(X-w/2,Y-q/2,w,q);x.fillStyle='#23272b';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,X,Y+1);x.globalAlpha=1}
  function draw(){
   x.clearRect(0,0,W,H);x.save();x.scale(s,s);x.translate(-ox,-oy);
   box(0,500,1200,80,'#4a5157');box(0,500,1200,5,'#8a939a');
   // Wind
   if(!nis&&!lee){ x.lineCap='round';x.lineWidth=2;for(let i=0;i<9;i++){const y=75+i*37,X=((i*271+wind*(70+i*6))%1500)-200;x.strokeStyle='rgba(255,255,255,.13)';line(X,y,X+110+i*7,y)}}
   x.lineCap='butt';
   for(const c of U){
    box(c-55,488,16,12,'#777f86');box(c+39,488,16,12,'#777f86');
    box(c-65,384,130,104,'#c9ced2');box(c+20,384,45,104,'#aeb5ba');
    x.strokeStyle='#7f888f';x.lineWidth=2;for(let y=396;y<484;y+=9){line(c-63,y,c-44,y);line(c+44,y,c+63,y)}
    for(const d of[-32,32]){box(c+d-25,374,50,10,'#30363b');const f=Math.cos(wind*9+d)*22;x.strokeStyle='#fff';x.lineWidth=3;line(c+d-f,378,c+d+f,378)}
   }
   P.forEach((L,m)=>{const a=m?h:1-h;if(a<.02)return;for(const o of L){const w=at(o.p,o.t,2),X=at(o.p,o.t,0)+o.j*w*.8,Y=Math.min(494,at(o.p,o.t,1)+o.k*w*(m&&at(o.p,o.t,3)>.9?.35:.8)),f=Math.min(1,o.t*9,(1-o.t)*7);x.fillStyle=`rgba(${col(at(o.p,o.t,3))},${.92*f*a})`;x.beginPath();x.arc(X,Y,o.r*(narrow?1.15:1.25),0,7);x.fill()}});
   if(lee){box(170,250,170,250,'#59616a');box(164,244,182,8,'#8a939a');box(300,252,40,248,'#4a525a');for(let y=290;y<470;y+=14)box(195,y,80,5,'#39414a')}
   if(nis){
    box(-5,40,365,465,'#59616a');box(360,40,360,150,'#59616a');box(360,184,360,6,'#8a939a');box(354,190,6,310,'#8a939a');box(714,40,6,150,'#8a939a');
    for(let i=0;i<3;i++)box(395+i*105,75,64,72,'#39414a');
   }
   // Haube
   if(h>.01){x.save();x.globalAlpha=h;x.translate(0,-(1-h)*60);if(nis){
    x.fillStyle='rgba(214,220,224,.13)';x.beginPath();for(const q of[[397,500],[397,337],[435,337],[435,245],[745,245],[745,337],[603,337],[603,500]])x.lineTo(q[0],q[1]);x.fill();
    x.strokeStyle='#e3e7ea';x.lineWidth=6;line(397,500,397,337,435,337,435,245,745,245);line(745,337,603,337,603,392);line(603,486,603,500);
    x.lineWidth=4;line(435,337,435,384);line(603,337,565,337,565,384);
    for(let r=0;r<3;r++)for(let i=0;i<(r%2?3:4);i++)tube(680+r*22,291+(i-(r%2?1:1.5))*22,6.5);
    for(let i=0;i<7;i++)tube(603+(i%2?6:-6),399+i*13.5,4.6);
   }else for(const c of U){
    const top=lee?190:262;x.fillStyle='rgba(214,220,224,.13)';x.fillRect(c-103,337,206,163);
    x.strokeStyle='#e3e7ea';x.lineWidth=6;line(c-103,392,c-103,337,c-65,337,c-65,top);line(c+103,392,c+103,337,c+65,337,c+65,top);line(c-103,486,c-103,500);line(c+103,486,c+103,500);
    x.lineWidth=4;line(c-65,337,c-65,384);line(c+65,337,c+65,384);
    // Abluft: drei versetzte Reihen Röhren; Zuluft: Röhren in den Längswänden
    for(let r=0;r<3;r++)for(let i=0;i<(r%2?4:5);i++)tube(c+(i-(r%2?1.5:2))*25,top+14+r*21,6.5);
    for(let i=0;i<7;i++)for(const d of[-1,1])tube(c+d*(i%2?109:97),399+i*13.5,4.6)
   }x.restore()}
   x.restore();
   const a=Math.max(0,1-h*2.5),b=Math.max(0,h*2.5-1.5);
  if(lee){pill(t.r[0],640,538,735,370,a);pill(t.p[1],690,538,650,455,b);pill(t.r[1],330,115,490,190,b)}else if(nis){pill(t.q[0],545,538,664,350,a);pill(t.q[1],700,538,680,455,b);pill(t.q[2],820,120,800,275,b)}else{
   pill(t.p[0],450,538,450,430,a);
   pill(t.p[1],450,538,450,430,b);
   pill(t.p[2],250,180,275,255,b);}
  }
  function step(d,m){
    mode=m;wind+=d;h+=Math.sign(mode-h)*Math.min(Math.abs(mode-h),d*1.1);
    for(const L of P)for(const o of L){o.t+=o.v*d;if(o.t>=1){o.t=0;o.j=R()*2-1;o.k=R()*2-1}}
    draw();return h;
  }
  if(opt.post){size();return{step}}
  const bar=document.createElement('div');bar.className='rez-bar';
  const B=t.b.map((n,i)=>{const b=document.createElement('button');b.type='button';b.textContent=n;b.onclick=()=>{auto=false;set(i)};bar.append(b);return b});
  const pp=document.createElement('button');pp.type='button';bar.append(pp);
  const note=document.createElement('small');note.textContent=t.n+(lee?' '+t.w:'');bar.append(note);cv.after(bar);
  function set(m){mode=m;clock=0;B.forEach((b,i)=>b.setAttribute('aria-pressed',i===m));if(!play){h=m;draw()}}
  let raf=0,prev=0;
  function tick(n){const d=Math.min(.05,(n-prev)/1000||0);prev=n;clock+=d;if(auto&&clock>8)set(1-mode);step(d,mode);raf=play&&seen?requestAnimationFrame(tick):0}
  const run=()=>{if(play&&seen&&!raf){prev=performance.now();raf=requestAnimationFrame(tick)}};
  pp.onclick=()=>{play=!play;if(play)auto=true;pp.textContent=t.pp[play?0:1];run()};
  pp.textContent=t.pp[play?0:1];set(0);
  new ResizeObserver(size).observe(el);size();
  // läuft nur, solange die Grafik im Bild ist
  new IntersectionObserver(e=>{seen=e[e.length-1].isIntersecting;run()}).observe(el);
};
document.querySelectorAll('[data-rez-anim]').forEach(el=>window.FCTRezAnim(el));
})();

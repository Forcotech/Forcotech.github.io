/* © Silent Engineering di Romolo Vicari – ForCoTech
   Abschnitt „Rezirkulation“ (Rechenzentren-Seiten, alle Sprachen): bewegte Stromlinien über den gerenderten Bildern
   (figure[data-rez]) und Drehansicht aus 36 Bildern (figure[data-rez-rot]). Prinzipdarstellung, KEINE Strömungssimulation.
   Ohne JavaScript bleiben die Bilder stehen. */
(function(){
  const D='/img/rechenzentren/rezirkulation/',still=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const T={de:['Pause','Abspielen','Blickwinkel'],en:['Pause','Play','Viewing angle'],fr:['Pause','Lecture','Angle de vue'],it:['Pausa','Riproduci','Angolo di vista'],es:['Pausa','Reproducir','Ángulo de vista']};
  const t=T[document.documentElement.lang.slice(0,2)]||T.en;
  const COL={h:'255,238,214',w:'255,240,220',c:'214,242,255'};
  const watch=(el,f,m)=>new IntersectionObserver(e=>f(e[e.length-1].isIntersecting),{rootMargin:m||'0px'}).observe(el);
  let data=null;
  const load=()=>data||(data=fetch(D+'stroemung.json').then(r=>r.json()).catch(()=>{data=null;return{}}));
  // Linie als [x, y, sichtbar, Weglänge]
  const prep=L=>L.map(([c,f],i)=>{
    const P=[];let s=0;
    for(let j=0;j<f.length;j+=3){if(j)s+=Math.hypot(f[j]-f[j-3],f[j+1]-f[j-2]);P.push([f[j],f[j+1],f[j+2],s])}
    return{c,P,L:s,ph:i*.618%1,v:.85+i*.37%1*.3};
  }).filter(o=>o.L>40);
  const at=(P,s)=>{let i=1;while(i<P.length-1&&P[i][3]<s)i++;const a=P[i-1],b=P[i],u=(s-a[3])/((b[3]-a[3])||1);return[a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,u<.5?a[2]:b[2]]};
  document.querySelectorAll('figure[data-rez]').forEach(fig=>{
    const key=fig.dataset.rez,cv=[...fig.querySelectorAll('.rez-pair>div')].map(d=>{const c=document.createElement('canvas');c.setAttribute('aria-hidden','true');d.querySelector('img').after(c);return c});
    let flow=null,play=!still,seen=false,raf=0,prev=0,time=0;
    const btn=document.createElement('button');btn.type='button';btn.className='rez-play';btn.textContent=t[play?0:1];fig.querySelector('.rez-pair').append(btn);
    function draw(){
      if(flow)cv.forEach((c,n)=>{
        const x=c.getContext('2d'),S=c.width/956,oy=(key==='dach'?.75:.5)*(c.height/S-1080);
        x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,c.width,c.height);x.setTransform(S,0,0,S,0,oy*S);x.lineCap='round';
        for(const o of flow[n]){
          const m=Math.max(1,Math.round(o.L/330));
          for(let q=0;q<m;q++){
            const s=((o.ph+q)/m*o.L+time*150*o.v)%o.L,fa=Math.min(1,s/60,(o.L-s)/90);if(fa<.05)continue;
            let a=at(o.P,s);
            for(let j=0;j<6;j++){
              const b=s-(j+1)*9;if(b<0)break;const e=at(o.P,b);
              if(a[2]&&e[2]){x.strokeStyle='rgba('+(COL[o.c]||'255,255,255')+','+fa*(1-j/6)+')';x.lineWidth=j<3?3.4:2.4;x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(e[0],e[1]);x.stroke()}
              a=e;
            }
          }
        }
      });
    }
    function tick(n){time+=Math.min(.05,(n-prev)/1000||0);prev=n;draw();raf=play&&seen?requestAnimationFrame(tick):0}
    const run=()=>{if(play&&seen&&flow&&!raf){prev=performance.now();raf=requestAnimationFrame(tick)}};
    btn.onclick=()=>{play=!play;btn.textContent=t[play?0:1];run()};
    new ResizeObserver(()=>{const d=Math.min(2,devicePixelRatio||1);for(const c of cv){c.width=c.clientWidth*d;c.height=c.clientHeight*d}draw()}).observe(fig);
    watch(fig,v=>{seen=v;if(v&&!flow)load().then(d=>{if(d[key]&&!flow)flow=d[key].map(prep);run()});run()});
  });
  document.querySelectorAll('figure[data-rez-rot]').forEach(fig=>{
    const im=fig.querySelector('img'),r=document.createElement('input'),F=[];
    Object.assign(r,{type:'range',min:0,max:35,value:0});r.setAttribute('aria-label',t[2]);im.after(r);im.draggable=false;im.classList.add('rez-dreh');
    let a=0,auto=!still,ds=null,seen=false,p=0,on=false;
    const show=()=>{const i=((Math.round(a)%36)+36)%36,f=F[i];if(f&&f.complete&&f.naturalWidth&&im.src!==f.src)im.src=f.src;r.value=i};
    function tick(n){a+=Math.min(.05,(n-p)/1000||0)*3;p=n;show();on=auto&&seen;if(on)requestAnimationFrame(tick)}
    watch(fig,v=>{seen=v;if(v&&!F.length)for(let i=0;i<36;i++)F.push(Object.assign(new Image(),{src:D+'r'+String(i).padStart(2,'0')+'.webp'}));if(auto&&seen&&!on){on=true;p=performance.now();requestAnimationFrame(tick)}},'200px');
    im.onpointerdown=e=>{auto=false;ds=[e.clientX,a];im.setPointerCapture(e.pointerId)};
    im.onpointermove=e=>{if(ds){a=ds[1]-(e.clientX-ds[0])/im.clientWidth*30;show()}};
    im.onpointerup=im.onpointercancel=()=>{ds=null};
    r.oninput=()=>{auto=false;a=+r.value;show()};
  });
})();

/* PLANSZA STARTOWA QUIZU, po jednej na zestaw obrazów. Najpierw gotowość i zasada punktów za czas, potem odliczanie.
   Art: dłonie ze „Stworzenia Adama” zbliżają się i stykają na słowo „Gramy!”.
   Smart: wielokąt ma tyle wierzchołków, ile zostało sekund: pięciokąt, kwadrat, trójkąt, odcinek, punkt.
   Żart: ten sam jamnik co w zegarze rozciąga się jak proca i rusza. */
const Sta=(()=>{
const spok=matchMedia('(prefers-reduced-motion:reduce)').matches,BA=['#2f63ea','#ff6a4d','#12a594','#ffc21f','#b05cf0','#ff8fc4'],ea=u=>1-(1-Math.min(1,Math.max(0,u)))**3,f1=x=>x.toFixed(1);
/* punkty za dobrą odpowiedź: od 1000 do 500, równo z upływem dwudziestu sekund */
const PK=[[1,'po 1 sekundzie'],[10,'po 10 sekundach'],[19,'po 19 sekundach']].map(([s,t])=>[t,1000-25*s]);
const zasada=()=>`<div class="zas"><small>Punkty za dobrą odpowiedź</small>${PK.map(([t,p],i)=>`<div><span>${t}</span><u><i style="width:${(p-400)/6}%;--n:${i}"></i></u><b>${p}</b></div>`).join('')}</div>`;
const G={tv:{W:1920,H:1080,cx:960,ty:690,k:1.25,o:560,o1:600,ny:440,nf:400,sr:300,wf:190,R:330,sy:570,sf:340,x1:1440},te:{W:680,H:620,cx:340,ty:430,k:.62,o:190,o1:120,ny:250,nf:230,sr:165,wf:120,R:215,sy:310,sf:220,x1:340}};
const gwiazda=(r,n=18)=>Array.from({length:n*2},(_,i)=>{const a=i*Math.PI/n-Math.PI/2,q=i%2?r*.74:r;return f1(Math.cos(a)*q)+' '+f1(Math.sin(a)*q)}).join('L');
const svg=(z,tv,f)=>{const g=G[tv?'tv':'te'],vb=tv||f===2?`0 0 ${g.W} ${g.H}`:z==='a'?'0 270 680 330':z==='s'?'0 70 680 480':'0 300 680 290';let t;
 if(z==='a')t=`<g class="pro" transform="translate(${g.cx} ${g.ty})">${Array.from({length:30},(_,i)=>{const a=i*Math.PI/15,b=a+Math.PI/30;return`<path d="M0 0L${f1(2200*Math.cos(a))} ${f1(2200*Math.sin(a))}L${f1(2200*Math.cos(b))} ${f1(2200*Math.sin(b))}Z"/>`}).join('')}</g><g class="isk"><path d="M${gwiazda(g.sr)}Z" fill="#ffd84a"/></g><g class="ra"><image href="ob/st-a.webp" width="691" height="234"/><path d="M-1200 40L52 92L30 252L-1200 310Z" fill="#e8364f"/><path d="M22 91L52 92L30 252L0 253Z" fill="#ffd23f"/></g><g class="rb"><image href="ob/st-b.webp" width="541" height="259"/><path d="M498 -10L1700 -560L1760 -220L520 146Z" fill="#2f63ea"/><path d="M498 -10L528 -24L550 137L520 146Z" fill="#fff"/></g>`;
 else if(z==='s')t=`<path class="slad" fill="none"/><path class="wie"/><circle class="skol"/><g class="wrz">${BA.map(b=>`<circle fill="${b}"/>`).join('')}</g>`;
 else t=`<path class="ziem"/><g class="jam">${Zeg.J(tv?58:22)}</g>`;
 return`<svg class="sta st-${z} f${f}" viewBox="${vb}" aria-hidden="true">${t}<text class="cyf" x="${g.cx}" text-anchor="middle"></text></svg>`};
/* e – svg, s – sekundy do startu (ujemne: już „Gramy!”), T – długość odliczania, ile – ile osób jest gotowych, sl – słowo na start */
const rusz=(e,s,T,t,f,ile,sl)=>{const tv=e.viewBox.baseVal.width===1920,g=G[tv?'tv':'te'],q=x=>e.querySelector(x),c=q('.cyf'),n=Math.ceil(s-1e-6),go=f===2&&s<=0,u=spok?1:n-s;if(spok&&!go)s=n;
 const nap=f===1?'':go?sl:String(n);if(c.textContent!==nap)c.textContent=nap;c.classList.toggle('go',go);e.classList.toggle('st-go',go);let y=g.ny,fs=go?g.wf:g.nf;
 if(e.classList.contains('st-a')){const o=f===1?g.o1+(spok?0:Math.sin(t/900)*(tv?14:7)):Math.max(0,g.o*s/T),k=g.k;q('.ra').setAttribute('transform',`translate(${f1(g.cx-688*k-o)} ${f1(g.ty-97*k)}) scale(${k})`);q('.rb').setAttribute('transform',`translate(${f1(g.cx-2*k+o)} ${f1(g.ty-160*k)}) scale(${k})`);
  q('.isk').setAttribute('transform',`translate(${g.cx} ${g.ty}) scale(${go?(spok?1:ea(-s*4)).toFixed(3):0})`);if(go)y=tv?300:190}
 else if(e.classList.contains('st-s')){const cy=g.sy,cx=f===1?g.x1:g.x1+(g.cx-g.x1)*(spok?1:ea((T-s)*2.4)),R=g.R,N=f===1?6:Math.max(1,n),pt=(m,i)=>{const j=Math.min(i,m-1),a=m===2?-Math.PI+j*Math.PI:-Math.PI/2+j*2*Math.PI/m;return[a,m===1?0:R]},w=f===1?1:go?1:ea(u/.4),M=N===6?6:N+1;
  const P=[0,1,2,3,4,5].map(i=>{const[a,r]=pt(M,i),[b,p]=pt(N,i),A=a+(b-a)*w,Q=r+(p-r)*w;return[cx+Math.cos(A)*Q,cy+Math.sin(A)*Q]}),d=p=>'M'+p.map(v=>f1(v[0])+' '+f1(v[1])).join('L')+'Z',B=BA[N-1],W=e.querySelectorAll('.wrz circle'),wi=q('.wie');
  wi.setAttribute('d',d(P));wi.setAttribute('stroke',B);wi.setAttribute('fill',B);wi.setAttribute('stroke-width',R/22);wi.style.opacity=N===1&&w===1?0:1;
  const sl_=q('.slad'),zo=1+u*1.5;sl_.style.opacity=f===1||go||spok?0:(1-u)*.55;sl_.setAttribute('d',d(Array.from({length:M},(_,i)=>{const[a,r]=pt(M,i);return[cx+Math.cos(a)*r*zo,cy+Math.sin(a)*r*zo]})));sl_.setAttribute('stroke',BA[M-1]);sl_.setAttribute('stroke-width',R/40);
  W.forEach((k,i)=>{k.setAttribute('cx',f1(P[i][0]));k.setAttribute('cy',f1(P[i][1]));const on=f===2||i<ile;k.setAttribute('r',f1(N===1?R/9*(1-w):on?R/9:R/18));k.style.opacity=on?1:.45});
  const K=q('.skol'),r0=R*.62;K.setAttribute('cx',cx);K.setAttribute('cy',cy);K.setAttribute('r',f1(f===1?0:go?r0+(spok?0:ea(-s*1.6)*1300):N===1?r0*w:N===2?r0*.93*w:0));K.setAttribute('class','skol'+(N===2&&!go?' pus':''));c.setAttribute('x',f1(cx));fs=go?g.wf:N===1?g.sf*.8:N===3?g.sf*.8:g.sf;y=cy+fs*.36+(N===3?R*.06:0);c.classList.toggle('na',N===1)}
 else{const S=tv?58:22,k=f===1?tv?2.6:1.9:tv?1.15:.9,X0=f===1?tv?545:186:tv?1385:574,gy=f===1?tv?790:560:tv?860:530,v=Math.max(0,-s),sk=Math.floor(T-s),fr=ea((T-s-sk)*2.6),st=f===1?1.6:go?1.6+(spok?18:18*Math.max(0,1-v*7)):1.6+18*Math.min(1,(sk+fr)/T-(1-fr)*0),L=st*S,X=go&&!spok?X0+Math.max(0,v-.08)**1.6*(tv?4200:2200):X0,F=spok?0:t/(f===1?230:go?38:70),m=q('.jam');
  m.setAttribute('transform',`translate(0 ${f1(gy-122*k)}) scale(${k})`);q('.ziem').setAttribute('d',`M0 ${gy}H${g.W}V${g.H}H0Z`);m.querySelector('.gl').setAttribute('transform',`translate(${f1(X-1)} 0)`);m.querySelector('.sw').setAttribute('transform',`translate(${f1(X)} 0)`);m.querySelector('.zad').setAttribute('transform',`translate(${f1(X-L-18)} 0)`);
  m.querySelectorAll('.ps').forEach((p,i)=>{const w=Math.max(0,Math.min(S,L-i*S));p.setAttribute('width',w?w+.6:0);p.setAttribute('x',-(i*S+w))});m.querySelectorAll('.zad .zn').forEach(p=>p.setAttribute('transform',`rotate(${f1(f===1?0:Math.sin(F+(p.dataset.f%2?0:Math.PI))*17)} ${p.dataset.x} 84)`));if(go)m.querySelectorAll('.gl .zn').forEach(p=>p.setAttribute('transform',`rotate(${f1(Math.sin(F+(p.dataset.f%2?0:Math.PI))*22)} ${p.dataset.x} 84)`));
  m.querySelector('.og').setAttribute('transform',`rotate(${f1(Math.sin(F*1.6)*13)} -26 58)`);m.querySelector('.jz').style.opacity=f===2&&s<=2?1:0}
 c.setAttribute('y',f1(y));c.setAttribute('font-size',f1(fs*(f===2&&!spok&&!go?1.16-.16*ea(u*5):1)))};
return{svg,rusz,zasada}})();

/* Karty Impostora w stylu Smart (wybór właściciela, 2027-01-02) i kafelek Impostora z nowej strony głównej.
   Rysunek: parkietaż płaszczyzny hiperbolicznej, grupa obrotów (6,3,3); jeden kształt głowy, profil każdej twarzy jest zarazem potylicą następnej.
   Użycie: node impo/narzedzia/karty-smart.js [katalog]   (domyślnie impo/karty; potrzebny playwright z Chromium). Po zmianie podnieś ?v= w impo/index.html.
   Karta z hasłem i karta impostora mają ten sam układ i barwy; różni je położenie maski. */
const rysunki=()=>{
const P={ink:'#12132e',cz:'#e8402a',po:'#f6962d',zo:'#ffcf54',kr:'#fbefd5',zi:'#0f8f83',mi:'#93dac8',ni:'#2d4fd0',bl:'#a9c3f7',fi:'#6533b4',li:'#cab3f0',ro:'#ec5a89',rj:'#f9c1ce',br:'#8a2f3c'};
const TAU=Math.PI*2;
function szept(x,W,H,o={}){
 const C={m:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],p:(a,b)=>[a[0]+b[0],a[1]+b[1]],k:a=>[a[0],-a[1]],d:(a,b)=>{const n=b[0]*b[0]+b[1]*b[1];return[(a[0]*b[0]+a[1]*b[1])/n,(a[1]*b[0]-a[0]*b[1])/n]},e:t=>[Math.cos(t),Math.sin(t)]};
 /* M=(a,b): z -> (az+b)/(b*z+a*) */
 const mul=(M,N)=>[C.p(C.m(M[0],N[0]),C.m(M[1],C.k(N[1]))),C.p(C.m(M[0],N[1]),C.m(M[1],C.k(N[0])))];
 const ap=(M,z)=>C.d(C.p(C.m(M[0],z),M[1]),C.p(C.m(C.k(M[1]),z),C.k(M[0])));
 const sk=(M,z)=>{const q=C.p(C.m(C.k(M[1]),z),C.k(M[0]));return 1/(q[0]*q[0]+q[1]*q[1])};
 const rot=t=>[C.e(t/2),[0,0]],prz=c=>{const s=1/Math.sqrt(1-c[0]*c[0]-c[1]*c[1]);return[[s,0],[c[0]*s,c[1]*s]]};
 const ch=(.5+Math.cos(Math.PI/6)*.5)/(.5*Math.sin(Math.PI/3)),L=Math.tanh(Math.acosh(ch)/2);
 const a=rot(TAU/6),ai=rot(-TAU/6),Tc=prz([L,0]),Tm=prz([-L,0]),c=mul(mul(Tc,rot(TAU/3)),Tm),ci=mul(mul(Tc,rot(-TAU/3)),Tm);
 /* krzywe */
 const cr=(p,n=10,z=0)=>{const r=[],N=p.length,g=i=>z?p[(i+N)%N]:p[Math.max(0,Math.min(N-1,i))];for(let i=0;i<(z?N:N-1);i++){const A=g(i-1),B=g(i),D=g(i+1),E=g(i+2);for(let k=0;k<n;k++){const t=k/n,u=t*t,v=u*t;r.push([0,1].map(j=>.5*(2*B[j]+(D[j]-A[j])*t+(2*A[j]-5*B[j]+4*D[j]-E[j])*u+(3*B[j]-A[j]-3*D[j]+E[j])*v)))}}if(!z)r.push(p[N-1]);return r};
 const ob=(p,t)=>p.map(z=>C.m(C.e(t),z));
 const F=(t,d)=>C.m(C.e(Math.PI/6),[t*L,d]); /* przód: t wzdłuż profilu, d na zewnątrz */
 const profil=cr([[0,0],[.10,-.022],[.2,-.046],[.275,-.05],[.318,-.026],[.345,.018],[.385,.032],[.42,.022],[.437,.012],[.458,.027],[.484,.033],[.502,.018],[.522,.036],[.548,.036],[.566,.022],[.575,.036],[.583,.072],[.607,.083],[.635,.070],[.69,.036],[.735,.012],[.765,.010],[.80,.024],[.86,.030],[.93,.020],[1,0]].map(q=>F(...q)),8);
 const B=F(1,0),pot=ob(profil,-TAU/6),Bp=pot[pot.length-1];
 /* ciemię: od B do C, potem ten sam łuk obrócony wokół C */
 const cz1=(()=>{const q=[];for(let i=0;i<=24;i++){const s=i/24,zB=ap(Tm,B),w=[zB[0]*(1-s),zB[1]*(1-s)],n=[-zB[1],zB[0]],f=.10*Math.sin(Math.PI*2*s)*(1-.2*s);q.push(ap(Tc,[w[0]-n[0]*f,w[1]-n[1]*f]))}return q})();
 const cz2=cz1.map(z=>ap(c,z)),cz2b=cz1.map(z=>ap(ci,z)),od=(u,v)=>Math.hypot(u[0]-v[0],u[1]-v[1]),tyl=(od(cz2[0],Bp)<od(cz2b[0],Bp)?cz2:cz2b).slice().reverse();
 const gora=cz1.concat(tyl.slice(1)),kontur=profil.concat(gora.slice(1),pot.slice().reverse().slice(1));
 /* linia włosów od czoła do karku */
 const kark=pot[Math.round(pot.length*.34)];
 const wl=cr([F(.90,.026),F(.895,-.05),F(.845,-.098),F(.765,-.128),F(.70,-.125),F(.655,-.150),F(.69,-.185),F(.69,-.235),F(.62,-.262),F(.52,-.250),F(.44,-.235),kark],9);
 const zew=(()=>{const i0=profil.findIndex((z,i)=>i>profil.length*.8&&od(z,wl[0])<.008)||0,i=i0<0?profil.length-16:i0,j=Math.round(pot.length*.34);return profil.slice(i).concat(gora.slice(1),pot.slice(j).reverse().slice(1))})();
 const rs=(p,n)=>{const l=[0];for(let i=1;i<p.length;i++)l.push(l[i-1]+od(p[i],p[i-1]));const r=[];let k=0;for(let i=0;i<=n;i++){const s=l[l.length-1]*i/n;while(k<p.length-2&&l[k+1]<s)k++;const t=(s-l[k])/((l[k+1]-l[k])||1);r.push([p[k][0]+(p[k+1][0]-p[k][0])*t,p[k][1]+(p[k+1][1]-p[k][1])*t])}return r};
 const n=90,w0=rs(wl,n),w1=rs(zew,n),pas=k=>w0.map((z,i)=>[z[0]+(w1[i][0]-z[0])*k,z[1]+(w1[i][1]-z[1])*k]);
 const G={wl,profil,kontur,wlosy:wl.concat(zew.slice().reverse()),pas,
  powieka:cr([F(.728,-.030),F(.712,-.045),F(.706,-.066),F(.716,-.088),F(.735,-.100)],8),
  brew:cr([F(.782,-.012),F(.800,-.040),F(.803,-.070),F(.785,-.104)],8),
  usta:cr([F(.502,.018),F(.505,-.004),F(.498,-.026),F(.505,-.038)],8),
  nozdrze:cr([F(.578,.030),F(.590,.012),F(.612,.004),F(.632,.014)],8),
  ucho:cr([F(.60,-.160),F(.645,-.150),F(.700,-.158),F(.722,-.185),F(.700,-.212),F(.645,-.208),F(.600,-.190),F(.580,-.172)],8,1),
  ucho2:cr([F(.625,-.172),F(.655,-.166),F(.69,-.172),F(.698,-.188),F(.672,-.196)],8),
  zuchwa:cr([F(.318,-.030),F(.345,-.075),F(.39,-.120),F(.47,-.150),F(.555,-.162)],8),
  rzesy:[[.712,-.045,.690,-.036],[.706,-.062,.680,-.060],[.709,-.079,.686,-.086]].map(q=>[F(q[0],q[1]),F(q[2],q[3])]),
  policzek:F(.60,-.088),
  oko:cr([F(.722,-.018),F(.752,-.042),F(.764,-.074),F(.758,-.118),F(.722,-.094),F(.706,-.056)],8,1),
  maska:cr([F(.765,.03),F(.806,.0),F(.822,-.045),F(.826,-.095),F(.850,-.150),F(.835,-.176),F(.775,-.172),F(.715,-.150),F(.668,-.112),F(.652,-.066),F(.672,-.026),F(.688,.04),F(.73,.05)],8,1)};
 /* kafle */
 const S0=[.36,0],M0=mul(rot(o.obrot??Math.PI/2),mul(prz([-(o.cs??.3),0]),rot(0))),T=[{M:M0,g:0}],wid=new Map(),klucz=z=>Math.round(z[0]*3e3)+','+Math.round(z[1]*3e3);
 const juz=z=>{const A=Math.round(z[0]*3e3),D=Math.round(z[1]*3e3);for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const q=wid.get((A+i)+','+(D+j));if(q!==undefined)return q}return-1};
 wid.set(klucz(ap(M0,S0)),0);T[0].s=[];
 for(let i=0;i<T.length&&T.length<26000;i++){const t=T[i];for(const g of[a,ai,c,ci]){const M=mul(t.M,g),z=ap(M,S0);let q=juz(z);if(q<0){if(sk(M,S0)<(o.min??.0045))continue;q=T.length;wid.set(klucz(z),q);T.push({M,s:[]})}t.s.push(q);T[q].s.push(i)}}
 /* barwy: sąsiedzi zawsze różni, wybór najrzadszej w otoczeniu */
 const K=[{t:P.rj,w:P.cz,v:P.zo,l:P.br},{t:P.mi,w:P.zi,v:P.kr,l:P.ink},{t:P.bl,w:P.ni,v:P.mi,l:P.ink},{t:P.zo,w:P.po,v:P.cz,l:P.br},{t:P.li,w:P.fi,v:P.ro,l:P.ink},{t:'#ff9f88',w:'#a81e5e',v:P.rj,l:'#7d1a3c'}];
 if(o.sym){T.forEach(t=>t.k=undefined);T.forEach((t,i)=>{const z=ap(t.M,S0);t.q=juz([-z[0],-z[1]])})}
 if(!o.sym)T[0].k=-1;if(!o.sym){let M=M0;[1,5,3,0,2].forEach(k=>{M=mul(M,a);const q=juz(ap(M,S0));if(q>0)T[q].k=k})}
 for(let i=o.sym?0:1;i<T.length;i++){if(T[i].k!==undefined)continue;const l=K.map((_,k)=>{let s=((i*7+k*5)%6)*.05;for(const q of T[i].s){if(T[q].k===k)s+=100;for(const r of T[q].s)if(r!==i&&T[r].k===k)s+=1}return s});T[i].k=l.indexOf(Math.min(...l));if(o.sym&&T[i].q>=0)T[T[i].q].k=T[i].k}
 const R=o.R??W*.62,cx=W*(o.cx??.5),cy=H*(o.cy??.5);
 x.fillStyle=o.tlo??P.ink;x.fillRect(0,0,W,H);x.lineJoin=x.lineCap='round';
 T.slice().reverse().forEach(t=>{const M=t.M,mp=o.mapa,E=z=>{let q=ap(M,z);if(mp)q=mp(q);return[cx+q[0]*R,cy-q[1]*R]};const sr=E(S0),s=mp?(e=>Math.hypot(e[0]-sr[0],e[1]-sr[1])/.02)(E([S0[0]+.02,S0[1]])):sk(M,S0)*R;if(mp&&s<1.2)return;
  if(o.gora!==undefined&&G.kontur.some(z=>E(z)[1]<o.gora))return;if(sr[0]<-s||sr[0]>W+s||sr[1]<-s||sr[1]>H+s)return;
  const sc=(p,z)=>{x.beginPath();p.forEach((q,i)=>{const e=E(q);i?x.lineTo(...e):x.moveTo(...e)});if(z)x.closePath()};
  const li=(p,k,g,z)=>{sc(p,z);x.strokeStyle=k;x.lineWidth=g*s;x.stroke()},pe=(p,k)=>{sc(p,1);x.fillStyle=k;x.fill()};
  const imp=t.k<0,k=imp?{t:P.kr,w:P.ink,v:P.zo,l:P.ink}:K[t.k];
  pe(G.kontur,k.t);
  x.save();sc(G.kontur,1);x.clip();
  if(s>9){ /* rumieniec i cień żuchwy */
   if(!imp&&s>26){x.save();const q=E(G.policzek);x.beginPath();x.arc(...q,.050*s,0,TAU);x.clip();for(let i=-4;i<5;i++)li([F(.50,-.088+i*.0125),F(.70,-.088+i*.0125)],k.w,.0042);x.restore()}
  }
  pe(G.wlosy,k.w);
  if(s>14){x.save();sc(G.wlosy,1);x.clip();
   const w=imp?6:t.k;
   if(w===0||w===6){const g=w===6?.026:.034;for(let i=14;i>0;i--){li(wl,k.v,2*(g*i+(w===6?.0045:.008)));li(wl,k.w,2*(g*i-(w===6?.0045:.008)))}}
   if(w===1)for(let i=-22;i<23;i++)for(let j=-22;j<23;j++){const X=.38+i*.032+(j%2?.016:0),Y=j*.0277;if(X*X+Y*Y>.9)continue;const e=E([X,Y]);x.fillStyle=k.v;x.beginPath();x.arc(...e,.0088*s,0,TAU);x.fill()}
   if(w===2)for(let i=-14;i<15;i++){const p=[];for(let j=0;j<=90;j++){const u=-.15+j*.0105;p.push(C.m(C.e(-.5),[u+.0,i*.034+.0105*Math.sin(u*62)]))}li(p.filter(z=>Math.hypot(...z)<.92),k.v,.0125)}
   if(w===3)for(let j=0;j<n;j+=4){const p=pas(0),q=pas(1);pe([p[j],p[j+2],q[j+2],q[j]],k.v)}
   if(w===4)for(let i=0;i<5;i++)for(let j=0;j<n;j+=6){const A=pas(i/5),D=pas((i+.5)/5),Z=pas((i+1)/5);if(j+6<=n)pe([A[j+3],D[j+6],Z[j+3],D[j]],(i+j/6)%2?k.v:P.li)}
   if(w===5)for(let i=0;i<6;i++){const A=pas(i/6),Z=pas((i+.92)/6);for(let j=(i%2)*3;j+6<=n;j+=6){sc([A[j],...[1,2,3,4,5].map(q=>{const h=Math.sin(q*Math.PI/6);return[A[j+q][0]+(Z[j+q][0]-A[j+q][0])*h,A[j+q][1]+(Z[j+q][1]-A[j+q][1])*h]}),A[j+6]]);x.strokeStyle=k.v;x.lineWidth=.009*s;x.stroke()}}
   x.restore();
  }
  if(s>9){li(wl,P.ink,.009);
   pe(G.ucho,k.t);li(G.ucho,P.ink,.009,1);if(s>20)li(G.ucho2,k.l,.006);
   if(s>20){li(G.zuchwa,k.l,.005);li(G.nozdrze,k.l,.0065);li(G.usta,k.l,.0075);if(!imp)li(G.brew,k.l,.013)}
   if(imp){ /* jedyne otwarte oko, pod maską */
    const sun=o.gracz?z=>{const q=C.m(C.e(-Math.PI/6),z),p=C.m(C.e(-.10),[q[0]-.742*L,q[1]+.07]);return F((p[0]+.742*L+.098)/L,p[1]-.105)}:z=>z;
    if(o.gracz){li(G.powieka,P.ink,.010);G.rzesy.forEach(r=>li(r,P.ink,.006))}
    const tas=cr([F(.825,-.150),F(.825,-.20),F(.80,-.27),F(.765,-.34),F(.72,-.40)],8);li(tas,P.ink,.040);li(tas,P.cz,.027);
    const GM=G.maska.map(sun),GO=G.oko.map(sun);pe(GM,P.cz);const sr0=F(.742,-.07),G2o=G.maska.map(z=>[sr0[0]+(z[0]-sr0[0])*.86,sr0[1]+(z[1]-sr0[1])*.84]);li(G2o.map(sun),P.zo,.0055,1);li(GM,P.ink,.010,1);if(o.gracz)pe(GO,P.ink);else{
    pe(G.oko,'#fffdf6');x.save();sc(G.oko,1);x.clip();const q=E(F(.735,-.068));[[.031,P.zi],[.016,P.ink]].forEach(([r,b])=>{x.fillStyle=b;x.beginPath();x.arc(...q,r*s,0,TAU);x.fill()});x.fillStyle='#fff';const q2=E(F(.746,-.060));x.beginPath();x.arc(...q2,.006*s,0,TAU);x.fill();x.restore();li(G.oko,P.ink,.009,1)}
   }else{li(G.powieka,P.ink,.010);if(s>20)G.rzesy.forEach(r=>li(r,P.ink,.006))}
  }
  x.restore();li(G.kontur,P.ink,imp?.0125:.0125,1);
 });
 return T.length}

/* odwzorowanie konforemne koła na prostokąt (Schwarz–Christoffel): mieści na karcie całą płaszczyznę */
function prostokat(stos){const GX=[],GW=[];{const n=40;for(let i=0;i<n;i++){let z=Math.cos(Math.PI*(i+.75)/(n+.5)),d;for(let k=0;k<50;k++){let p=1,q=0;for(let j=0;j<n;j++){const t=q;q=p;p=((2*j+1)*z*q-j*t)/(j+1)}d=n*(z*p-q)/(z*z-1);const e=p/d;z-=e;if(Math.abs(e)<1e-15)break}GX.push((1-z)/2);GW.push(1/((1-z*z)*d*d))}}
 const F=(z,al)=>{let X=0,Y=0;const c=Math.cos(2*al),sn=Math.sin(2*al),a=z[0]*z[0]-z[1]*z[1],b=2*z[0]*z[1];for(let i=0;i<40;i++){const t=GX[i]*GX[i],u=a*t,v=b*t;let p=1,q=0;for(const g of[sn,-sn]){const A=1-(c*u-g*v),B=-(c*v+g*u),m=Math.hypot(A,B),h=Math.sqrt((m+A)/2),w=Math.sqrt(Math.max(0,(m-A)/2))*(B<0?-1:1),P0=p*h-q*w;q=p*w+q*h;p=P0}const n=p*p+q*q;X+=GW[i]*(z[0]*p+z[1]*q)/n;Y+=GW[i]*(z[1]*p-z[0]*q)/n}return[X,Y]};
 let lo=.02,hi=Math.PI/2-.02;const st=a=>F([1,0],a)[0]/F([0,1],a)[1];const ros=st(lo)<st(hi);for(let i=0;i<60;i++){const m=(lo+hi)/2;(st(m)<stos)===ros?lo=m:hi=m}const al=(lo+hi)/2,w=F([1,0],al)[0];return z=>{const q=F(z,al);return[q[0]/w,q[1]/w]}}
const rama=(x,W,H)=>{const u=W/820;x.fillStyle=P.kr;x.fillRect(0,0,W,H);return{u,p:(d)=>{x.beginPath();x.roundRect(d*u,d*u,W-2*d*u,H-2*d*u,(58-d)*u)}}};
function rewers(x,W,H){const{u,p}=rama(x,W,H);x.save();p(30);x.clip();szept(x,W,H,{sym:1,cs:0,obrot:Math.PI/2,R:(W-60*u)/2,min:.0016,mapa:prostokat((W-60*u)/(H-60*u))});x.restore();p(30);x.strokeStyle=P.ink;x.lineWidth=7*u;x.stroke()}
/* tłum: dolna część awersu, bez ramy; u góry kremowe tło karty */
const tlum=imp=>(x,W,H)=>{const w=820*W/760,h=1300*W/760;x.save();x.translate(-(w-W)/2,0);szept(x,w,H,{cs:.33,R:w*.84,cx:.5,cy:(.655*h-.452*h)/H,gora:0,gracz:!imp,tlo:P.kr,min:.02});x.restore()};
return{'rewers':[820,1300,rewers],'rewers-krotki':[820,780,rewers],'tlum-haslo':[760,686,tlum(0)],'tlum-impostor':[760,686,tlum(1)]}};
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const kat=process.argv[2]||path.join(__dirname,'..','karty'),b=await chromium.launch();
 await Promise.all(Object.keys(rysunki()).map(async n=>{const p=await b.newPage();p.on('pageerror',e=>{console.log(n,e.message);process.exitCode=1});
  const d=await p.evaluate(([f,n])=>{const[W,H,r]=eval('('+f+')')()[n],c=document.createElement('canvas'),e=document.createElement('canvas');c.width=W*2;c.height=H*2;r(c.getContext('2d'),W*2,H*2);e.width=W;e.height=H;const y=e.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(c,0,0,W,H);return e.toDataURL('image/webp',.86)},[rysunki.toString(),n]);
  const z=Buffer.from(d.split(',')[1],'base64');fs.writeFileSync(path.join(kat,'smart-'+n+'.webp'),z);console.log(n,z.length)}));await b.close()})();

// Ilustracje modułów dla skórki „Galeria – plaża”: układ Galerii, a na kafelkach rzeczy znad morza w świetle późnego popołudnia i odłamki
// mozaiki z nagłówka Plaży. Rysowane w SVG, bez AI i bez cudzych wzorów.
// Użycie: node nowy/narzedzia/ilustracje-plaza.js [początek nazwy] -> nowy/ilu/pl/<id>.webp (800 x 900). Na telefonie widać środek 400 x 392.
const{R,n,PI,c,p,l,r,g,gr,txt,tlo,mozaika,rysuj}=require('./rysowanie.js');
const GR='#1c3a4a',KO='#fff9ec',PI1='#f3e1bd',PI2='#e6cb9b',MA='#f0813a',ZL='#f5b93c',KB='#1f56a8',TU='#1b8f9c',ZI='#2f9a78',RO='#c93f6b',FI='#5f49a4',CE='#d9482b';
const zmien=(f,k)=>'#'+[1,3,5].map(i=>Math.max(0,Math.min(255,Math.round(parseInt(f.slice(i,i+2),16)*k))).toString(16).padStart(2,'0')).join('');
const traf=L=>zmien(L[Math.floor(R(0,L.length*.9999))],R(.9,1.12));
const wyc=(id,d,s)=>`<defs><clipPath id="${id}">${d}</clipPath></defs><g clip-path="url(#${id})">${s}</g>`;
const cien=(x,y,a,b,o=.28)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="#7a5426" opacity="${o}"/>`;
// niebo, morze i piasek; hz – horyzont, br – linia brzegu
const pejzaz=(hz,br,sl,N=[[0,'#86b9d0'],[.55,'#d6e2d2'],[1,'#fbdf9f']])=>`<defs>${gr('ni',N)}${gr('mo',[[0,'#86c0c4'],[.5,'#3d99a6'],[1,'#5fb0b0']])}${gr('pk',[[0,'#e2c794'],[.3,PI1],[1,PI2]])}<radialGradient id="bl"><stop offset="0" stop-color="#fff6d2"/><stop offset=".3" stop-color="#ffedb8" stop-opacity=".6"/><stop offset="1" stop-color="#ffe9b0" stop-opacity="0"/></radialGradient></defs>`
 +r(0,0,400,hz+1,0,'url(#ni)')+(sl?c(sl[0],sl[1],sl[2]*3.6,'url(#bl)')+c(sl[0],sl[1],sl[2],'#fffdf0'):'')+r(0,hz,400,br-hz+30,0,'url(#mo)')
 +(sl?Array.from({length:Math.round((br-hz)/7)},(_,i)=>{const y=hz+4+i*7,w=sl[2]*(.5+i*.14)*R(.6,1.2),x=sl[0]+R(-6,6);return l(`M${n(x-w)} ${n(y)}H${n(x+w)}`,'#fff6d6',2.2,'opacity=".75"')}).join(''):'')
 +(br<450?p(`M0 ${br+4}C80 ${br-8} 150 ${br+12} 240 ${br+3}S360 ${br-6} 400 ${br+2}V${br+24}H0Z`,'#fffdf4')+p(`M0 ${br+12}C80 ${br} 150 ${br+21} 240 ${br+11}S360 ${br+3} 400 ${br+10}V450H0Z`,'url(#pk)'):'');
const okruchy=(y0,y1,k,odst=13)=>mozaika([0,y0,400,y1-y0],odst,(x,y)=>R(0,1)<k(x,y)?traf([KB,TU,ZL,MA,RO,ZI,FI,KO]):null,3);
const I={};

// Quiz: cztery latarnie morskie z literami odpowiedzi, jedna zapalona (wybór właściciela, 2026-12-28; wcześniej kabiny)
I.quiz=()=>{let s=pejzaz(262,312,0,[[0,'#2f4f82'],[.45,'#8d86a3'],[.78,'#f0a878'],[1,'#ffd089']]);
 const lat=(x,y,k,A,t,sw)=>{ // sw: 2 – same smugi światła (pod latarniami), 1 – zapalona lampa
  const w=v=>32+(v+58)*.105,pas=(a,b,f)=>p(`M${n(-w(a))} ${a}H${n(w(a))}L${n(w(b))} ${b}H${n(-w(b))}Z`,f),z0=sw===2?`<defs>${gr('sp',[[0,'#ffe08a',.95],[1,'#ffe9a8',0]],1,0)}${gr('sl',[[0,'#ffe9a8',0],[1,'#ffe08a',.95]],1,0)}<radialGradient id="sh"><stop offset="0" stop-color="#ffe28a"/><stop offset="1" stop-color="#ffe28a" stop-opacity="0"/></radialGradient></defs>`+p('M0 -84L-420 -170V2Z','url(#sl)')+p('M0 -84L330 -150V-18Z','url(#sp)')+c(0,-84,74,'url(#sh)'):'';
  if(sw===2)return g(`translate(${x} ${y}) scale(${k})`,z0);
  return g(`translate(${x} ${y}) scale(${k})`,cien(6,154,76,11,.34)+pas(-58,152,KO)+pas(-58,-14,A)+pas(98,152,A)+p(`M${n(w(-58)-12)} -58H${n(w(-58))}L${n(w(152))} 152H${n(w(152)-17)}Z`,GR,'opacity=".15"')+p('M-9 152V128Q0 114 9 128V152Z',GR,'opacity=".85"')
   +r(-20,-104,40,40,0,sw?'#fff3b8':'#a9c9cf')+l('M-20 -104V-64M0 -104V-64M20 -104V-64',GR,4)+(sw?c(0,-84,13,'#ffb52e')+c(0,-84,7,'#fffbe6'):'')+p('M-26 -102C-24 -120 -10 -126 0 -128C10 -126 24 -120 26 -102Z',A)+r(-42,-66,84,10,4,GR)+txt(0,70,80,zmien(A,.88),t))};
 s+=lat(322,262,1.04,MA,'D',2)+lat(52,226,.76,KB,'A')+lat(226,214,.76,ZI,'C')+lat(138,276,.88,RO,'B')+lat(322,262,1.04,MA,'D',1);
 return s};

// Głosowanie: flagi kodu sygnałowego. C (pasy) znaczy „tak”, N (szachownica) „nie”
I.glosowanie=()=>{let s=pejzaz(368,470,[332,342,17]);
 s+=p('M0 368V352C60 340 120 356 180 358S250 366 270 368Z','#7fa3a6');
 const fl=(x,y,k,o,t)=>{const W=112,H=84,fala=(u,v)=>[u*W,v*H+7*Math.sin(u*5.4+o)*(.3+.7*u)],kw=(a,b,A,B,f)=>{let d='';for(let i=0;i<=12;i++)d+=(i?'L':'M')+fala(a+(b-a)*i/12,A).map(n).join(' ');for(let i=12;i>=0;i--)d+='L'+fala(a+(b-a)*i/12,B).map(n).join(' ');return p(d+'Z',f,`stroke="${f}" stroke-width=".6"`)};let z='';
  if(t==='C')[KB,KO,CE,KO,KB].forEach((f,i)=>z+=kw(0,1,i/5,(i+1)/5,f));else for(let i=0;i<4;i++)for(let j=0;j<4;j++)z+=kw(i/4,(i+1)/4,j/4,(j+1)/4,(i+j)%2?KO:'#20407c');
  z+=`<defs>${gr('f'+x+y,[[0,'#000',.0],[.3,'#fff',.22],[.55,'#1c2a4a',.2],[.8,'#fff',.14],[1,'#1c2a4a',.12]],1,0)}</defs>`+kw(0,1,0,1,`url(#f${x}${y})`).replace(/stroke="[^"]*"/,'');return g(`translate(${x} ${y}) scale(${k})`,z)};
 s+=l('M66 -10V460',KO,7)+l('M69 -10V460','#b98d56',2)+l('M224 -10L214 460',KO,5);
 [[70,38,1.16,0,'C'],[70,154,1.16,1.6,'C'],[70,270,1.16,3,'C'],[221,64,1.36,2.2,'N'],[219,206,1.36,.6,'C']].forEach(a=>s+=fl(...a));
 return s};

// Pytania z sali: list w butelce wyrzucony na brzeg
I.pytania=()=>{let s=pejzaz(92,196,[96,44,17]);
 s+=mozaika([0,330,400,130],15,(x,y)=>R(0,1)<(y-335)/115?traf([KB,TU,ZL,MA,RO,ZI,FI,KO,KO]):null,3.4);
 s+=cien(212,362,150,20,.3);
 const B='M-72 -92C-72 -112 -52 -122 -34 -130C-24 -136 -23 -150 -23 -166H23C23 -150 24 -136 34 -130C52 -122 72 -112 72 -92V104C72 122 62 130 46 130H-46C-62 130 -72 122 -72 104Z';
 s+=g('translate(196 252) rotate(24)',`<defs>${gr('bu',[[0,'#0f7f80',.72],[.22,'#58c0b2',.42],[.6,'#8bd8c6',.3],[1,'#0c6c72',.72]],1,0)}${gr('zw',[[0,'#e2c58e'],[.25,'#fffaf0'],[.75,'#fff6e2'],[1,'#dcbc84']],1,0)}</defs>`
  +p(B,'#d8efe3','opacity=".55"')+r(-46,-78,92,184,6,'url(#zw)')+l('M-46 -78q46 14 92 0M-46 106q46 -12 92 0','#c39f62',2)+txt(0,62,164,CE,'?')
  +p(B,'url(#bu)')+l('M-58 -84V92','#fff',7,'opacity=".7"')+l('M-46 -106Q-34 -116 -26 -120','#fff',5,'opacity=".7"')+l('M60 -70V96','#fff',3,'opacity=".35"')
  +r(-28,-172,56,14,6,'#1a8c88')+p('M-18 -172L-21 -204H21L18 -172Z','#c89358')+l('M-12 -196v12M2 -199v16M11 -192v10','#8a5a2c',2.6));
 return s};

// Kolokwium: arkusz z odpowiedziami przyciśnięty gładkim kamieniem i klepsydra, która odmierza czas
I.test=()=>{let s=`<defs>${gr('pk',[[0,'#f1dcb2'],[1,'#e2c28c']])}</defs>`+r(0,0,400,450,0,'url(#pk)');
 for(let y=-10;y<470;y+=17)s+=l(`M-5 ${y}C70 ${y-14} 130 ${y+16} 210 ${y+2}S340 ${y-12} 405 ${y+4}`,'#cfa869',2.4,'opacity=".4"')+l(`M-5 ${y+5}C70 ${y-9} 130 ${y+21} 210 ${y+7}S340 ${y-7} 405 ${y+9}`,'#fff3d6',2.4,'opacity=".55"');
 s+=g('translate(150 222) rotate(-6)',r(-104,-168,220,352,5,'#8a6230','opacity=".28"')+r(-112,-178,220,352,5,KO)+[0,1,2,3].map(i=>{const y=-118+i*76,f=[KB,TU,RO,'#c9b48c'][i];return r(-88,y-22,46,46,11,i<3?f:'none',i<3?'':`stroke="${f}" stroke-width="5"`)+(i<3?l(`M-77 ${y+1}l9 10l15 -20`,KO,6.5):'')+l(`M-18 ${y-10}H${76-i%2*18}`,GR,8,'opacity=".85"')+l(`M-18 ${y+13}H${46+i%2*20}`,GR,5.5,'opacity=".35"')}).join(''));
 s+=cien(66,54,44,22,.3)+'<g transform="translate(8 4) scale(.78)">'+p('M20 62C22 36 50 26 78 30C104 34 122 48 116 68C110 88 84 94 58 92C36 90 18 82 20 62Z','#6c8790')+p('M30 58C36 42 58 36 78 39C62 44 48 52 42 66C36 68 29 66 30 58Z','#a9bfc2')+l('M46 88C66 74 86 60 112 56','#e9efe8',4,'opacity=".7"')+'</g>';
 s+=`<defs>${gr('sz',[[0,'#cdeae4',.9],[.4,'#fff',.55],[1,'#8fc6c4',.9]],1,0)}</defs>`+`<ellipse cx="312" cy="374" rx="84" ry="19" fill="#7a5426" opacity=".3"/>`;
 const S='M-46 -112C-46 -52 -8 -30 -7 0C-8 30 -46 52 -46 112H46C46 52 8 30 7 0C8 -30 46 -52 46 -112Z';
 s+=g('translate(306 246)',p(S,'url(#sz)')+p('M-37 -56C-28 -32 -7 -20 -6 0H6C7 -20 28 -32 37 -56C20 -50 -20 -62 -37 -56Z',MA)+r(-2,0,4,96,0,MA)+p('M-45 112C-45 92 -28 88 0 60C28 88 45 92 45 112Z',MA)+p('M0 60C28 88 45 92 45 112H20C22 96 12 78 0 60Z',CE,'opacity=".45"')+l('M-37 -100C-36 -66 -18 -44 -10 -26M-36 100C-34 84 -28 70 -20 58','#fff',5,'opacity=".75"')
  +[-1,1].map(k=>r(-62,k*122-11,124,22,8,'#8f4a24')+r(-62,k*122-11,124,8,4,'#c67c45')).join('')+[-55,55].map(x=>r(x-4,-112,8,224,3,'#a55c2e')).join(''));
 return s};

// Impostor: ławica z odłamków mozaiki, w której jedna ryba płynie w drugą stronę
I.impostor=()=>{let s=tlo([[0,'#2fa0a8'],[1,'#12567a']]);
 for(let i=0;i<6;i++)s+=p(`M${-40+i*90} -10L${20+i*90} -10L${-60+i*90} 460L${-190+i*90} 460Z`,'#e8fbe8','opacity=".07"');
 const ry=(x,y,k,F)=>g(`translate(${x} ${y}) scale(${k})`,`<clipPath id="r${x}_${y}"><path d="M-50 0C-32 -30 12 -30 34 -4L62 -26C56 -8 56 8 62 26L34 4C12 30 -32 30 -50 0Z"/></clipPath><g clip-path="url(#r${x}_${y})">${r(-60,-40,130,80,0,'#fff9ec')}${mozaika([-52,-30,116,60],12,()=>F[Math.floor(R(0,F.length))],2.4)}</g>`+c(-32,-5,5.5,'#fff9ec')+c(-33,-5,2.8,'#1c3a4a'));
 for(let j=0;j<6;j++)for(let i=0;i<4;i++){const x=62+i*100+(j%2?34:-14),y=48+j*72;if(j===3&&i===1)continue;s+=ry(Math.round(x-(j===3&&!i?22:0)),y+Math.round(R(-8,8)),.78,['#f5b93c','#f8cf62','#f0a03a','#fbe0a0'])}
 return s+g('translate(198 262) scale(-1 1)',ry(0,0,1,['#c93f6b','#d9482b','#5f49a4','#f0a0b4']))};

// Impreza: stół nad morzem o zachodzie, pomarańcze i sznury lampek
I.impreza=()=>{let s=pejzaz(262,318,[206,236,30],[[0,'#3f5f92'],[.42,'#c98aa0'],[.74,'#f6a764'],[1,'#fdd98c']]);
 s+=p('M0 262V246C40 236 90 250 130 256L150 262ZM400 262V240C370 232 330 250 280 262Z','#6d7394');
 const sz=(x0,y0,x1,y1,z,k)=>{let q=l(`M${x0} ${y0}Q${(x0+x1)/2} ${(y0+y1)/2+z*2} ${x1} ${y1}`,'#2a2f4c',2.6);for(let i=1;i<k;i++){const t=i/k,x=x0+(x1-x0)*t,y=(1-t)*(1-t)*y0+2*t*(1-t)*((y0+y1)/2+z*2)+t*t*y1;q+=l(`M${n(x)} ${n(y)}v8`,'#2a2f4c',3)+c(x,y+18,25,'url(#la)')+c(x,y+18,8.5,'#fff2c0')}return q};
 s+=`<defs><radialGradient id="la"><stop offset="0" stop-color="#ffe59a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd67a" stop-opacity="0"/></radialGradient></defs>`+l('M26 450V22M376 450V34','#4a3140',8);
 s+=sz(26,28,376,40,34,8)+sz(26,84,376,92,30,7);
 s+=`<defs>${gr('ob',[[0,'#fffaf0'],[1,'#ecc9a4']])}</defs>`+p('M36 344H364L400 372H0Z',KO)+p('M0 372H400V450H0Z','url(#ob)')+[30,84,146,206,262,318,372].map(x=>l(`M${x} 376Q${x+6} 410 ${x-4} 450`,'#d9a981',3,'opacity=".5"')).join('');
 const po=(x,y,q)=>c(x,y,q,MA)+c(x-q*.25,y-q*.3,q*.55,'#fbb055','opacity=".75"')+c(x+q*.1,y-q*.78,2.2,'#7a4a1c');
 s+=`<ellipse cx="204" cy="372" rx="92" ry="11" fill="#a86f48" opacity=".35"/>`+po(168,300,21)+po(208,292,23)+po(244,302,21)+po(188,276,20)+po(226,272,20)+p('M208 262C222 238 248 236 262 244C250 262 228 268 208 262Z',ZI)+l('M210 261Q232 250 258 245','#1c6a50',2);
 s+=wyc('mi',`<path d="M116 306H296C292 346 262 370 206 370S120 346 116 306Z"/>`,r(110,300,200,80,0,'#f3e4c8')+mozaika([112,302,190,72],12,(x,y)=>y<318?traf([KB]):y<340?traf([TU,KO,ZL]):traf([KB,TU]),2.6))+l('M116 306H296',KO,6);
 for(const[x,y]of[[70,364],[340,366],[318,356]])s+=`<ellipse cx="${x+3}" cy="${y+15}" rx="18" ry="5" fill="#a86f48" opacity=".35"/>`+po(x,y,16);
 return s};

// Matura: latarnia morska jako cel, a wokół pierścień postępu ze znaku Q Matury ułożony z odłamków
I.matura=()=>{let s=pejzaz(292,470,[112,196,20]);
 s+=p('M132 332C150 306 176 300 204 296S262 300 282 318C292 328 296 336 296 344H120Z','#77614e')+p('M132 332C150 306 176 300 204 296C190 312 186 330 188 344H120Z','#a68868')+l('M112 345C150 338 260 340 304 346',KO,6,'opacity=".85"');
 s+=p('M214 132L-10 62V150Z','#fff3c2','opacity=".5"');
 s+=p('M188 302L198 160H230L240 302Z',KO)+[[.0,.2],[.4,.6],[.8,1]].map(([a,b])=>p(`M${n(198-10*a)} ${160+142*a}H${n(230+10*a)}L${n(230+10*b)} ${160+142*b}H${n(198-10*b)}Z`,CE)).join('')+p('M222 160H230L240 302H226Z',GR,'opacity=".18"')+r(190,150,48,12,3,GR)+r(200,122,28,30,2,'#ffe9a0')+l('M200 122V150M214 122V150M228 122V150',GR,2.6)+p('M194 124L214 100L234 124Z',CE)+c(214,98,4,GR);
 const Q=166,W=38,luk=(a,b,q0,q1)=>{const P=(q,t)=>`${n(200+q*Math.sin(t))} ${n(225-q*Math.cos(t))}`,d=b-a>PI?1:0;return`M${P(q1,a)}A${q1} ${q1} 0 ${d} 1 ${P(q1,b)}L${P(q0,b)}A${q0} ${q0} 0 ${d} 0 ${P(q0,a)}Z`};
 s+=p(luk(PI*1.5,PI*1.995,Q-W/2+7,Q+W/2-7),KO,'opacity=".8"');
 s+=wyc('pi',`<path d="${luk(0,PI*1.5,Q-W/2,Q+W/2)}"/>`,r(0,0,400,450,0,KO)+mozaika([8,30,384,392],17,(x,y)=>{const q=Math.hypot(x-200,y-225);if(q<130||q>204)return null;let t=Math.atan2(x-200,225-y);if(t<0)t+=2*PI;const L=[[ZL,'#f8cf62',MA],[MA,CE,ZL],[RO,CE,MA],[FI,RO,KB],[KB,TU,FI],[TU,ZI,KB]];return traf(R(0,1)<.1?[KO]:L[Math.max(0,Math.min(5,Math.floor(t/(PI*1.5)*6+R(-.4,.4))))])},3));
 const a=PI*1.76;s+=l(`M${n(200+138*Math.sin(a))} ${n(225-138*Math.cos(a))}L${n(200+192*Math.sin(a))} ${n(225-192*Math.cos(a))}`,GR,17)+l(`M${n(200+138*Math.sin(a))} ${n(225-138*Math.cos(a))}L${n(200+192*Math.sin(a))} ${n(225-192*Math.cos(a))}`,KO,9);
 return s};

// Fiszki: dwie płytki, na jednej pytanie, na drugiej odpowiedź; razem tworzą jeden wzór
I.fiszki=()=>{let s=`<defs>${gr('tf',[[0,'#1c7f92'],[1,'#4fb3ac']])}</defs>`+r(0,0,400,450,0,'url(#tf)');
 for(let y=14;y<460;y+=26)s+=l(`M-10 ${y}`+Array.from({length:9},()=>'q13 -8 26 0t26 0').join(''),'#8fd3c8',2.4,'opacity=".33"');
 const kr=(id,x,y,o,F,w)=>g(`translate(${x} ${y}) rotate(${o}) scale(.9)`,r(-88,-114,192,248,16,'#0b3d4c','opacity=".35"')+r(-96,-124,192,248,16,KO)+wyc(id,'<rect x="-86" y="-114" width="172" height="228" rx="9"/>',r(-86,-114,172,228,0,'#fff6e0')+mozaika([-88,-116,176,232],19,(a,b)=>{const e=(a/64)**2+(b/86)**2;return e<1?null:traf(e<1.35?[F[0]]:F)},3)+`<ellipse cx="0" cy="0" rx="62" ry="83" fill="${KO}"/>`)+w);
 s+=kr('f1',280,284,8,[MA,ZL,CE,KO],r(-40,-3,30,9,2,CE)+txt(20,32,88,CE,'1'));
 s+=kr('f2',118,166,-8,[KB,TU,'#6fb4dc',KO],`<text x="-6" y="28" font-size="92" fill="${KB}" text-anchor="middle" style="font-family:CMU">e<tspan font-size="50" dy="-40">iπ</tspan></text>`);
 return s};

// Kółko: łodzik, którego komory rosną według spirali logarytmicznej
I.kolo=()=>{let s=`<defs>${gr('tk',[[0,'#134a6b'],[1,'#1b7f8d']])}</defs>`+r(0,0,400,450,0,'url(#tk)');
 s+=mozaika([-10,-10,420,470],22,(x,y)=>{const q=Math.hypot(x-200,y-225)/250;return traf(q>.93?['#2a6fb8','#1b8f9c','#245b9c']:['#1a6a86','#175d7c','#1d7788'])},2.6);
 const X=222,Y=212,b=.1759,k=t=>205*Math.exp(b*(t-2*PI)),P=(t,q=1)=>{const w=k(t)*q;return[X+w*Math.cos(t+2.62),Y+w*Math.sin(t+2.62)]},ln=(a,e,q=1,m=80)=>Array.from({length:m+1},(_,i)=>P(a+(e-a)*i/m,q).map(n).join(' '));
 const zew=ln(0,2*PI,1,160),W0=P(0),W1=P(2*PI),WC=P(2*PI-.42,.5),mus='M'+zew.join('L')+`Q${WC.map(n)} ${W0.map(n)}Z`;
 s+=g('translate(7 12)',p(mus,'#062a3c','opacity=".4"'))+p(mus,'#f9d9a4');
 // komory: przegrody są łukami między kolejnymi zwojami
 const K=17,st=2*PI/K,F=[[CE,MA],[MA,ZL],[ZL,'#f8d777'],['#8cc46a',ZI],[ZI,TU],[TU,KB],[KB,FI],[FI,RO],[RO,CE]];
 for(let i=0;i<K*2.6;i++){const t=2*PI-.95-i*st,a=t-st,z0=ln(a,t,.965,10),wn=(u,q)=>P(u-2*PI,q),lu=(u)=>{const A=P(u,.965),B=wn(u,1.05),C=[(A[0]+B[0])/2,(A[1]+B[1])/2],D=P(u-st*1.5,.68);return[A,[C[0]+(D[0]-C[0])*.8,C[1]+(D[1]-C[1])*.8],B]};
  const L1=lu(t),L0=lu(a),w0=ln(a-2*PI,t-2*PI,1.05,10).reverse(),f=F[Math.floor(i*.55)%F.length];
  s+=p('M'+z0.join('L')+`Q${n(L1[1][0])} ${n(L1[1][1])} ${n(L1[2][0])} ${n(L1[2][1])}L`+w0.join('L')+`Q${n(L0[1][0])} ${n(L0[1][1])} ${z0[0]}Z`,zmien(f[i%2],1),`stroke="${KO}" stroke-width="${n(Math.max(.8,k(t)/42))}" stroke-linejoin="round"`)}
 // brzeg muszli i światło na zewnętrznym zwoju
 s+=l(`M${W1.map(n)}Q${WC.map(n)} ${W0.map(n)}`,KO,5)+l('M'+ln(-1.2*PI,2*PI,.985,300).join('L'),KO,5)+l('M'+ln(2*PI-3.6,2*PI-.4,.9,80).join('L'),'#fff',6,'opacity=".28"');
 return s};

const NAZ={quiz:'quiz',glosowanie:'glos',pytania:'pyt',test:'test',impostor:'impo',impreza:'impr',matura:'mat',fiszki:'fisz',kolo:'kolo'};
if(require.main===module)rysuj(Object.entries(I).filter(([k])=>!process.argv[2]||k.startsWith(process.argv[2])).map(([k,f])=>[`${__dirname}/../ilu/pl/${NAZ[k]}.webp`,f]),[['.8',.4]]);
module.exports={I};

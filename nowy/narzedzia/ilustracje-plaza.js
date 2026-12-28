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

// Quiz: cztery kabiny plażowe z literami odpowiedzi, jedna otwarta
I.quiz=()=>{let s=pejzaz(150,190,[336,66,20]);
 const kab=(x,y,k,A,t,otw)=>{let z=cien(8,156,78,13);const W=64;z+=r(-W,-54,W*2,206,0,KO);for(let i=0;i<4;i++)z+=r(-W+i*32,-54,16,206,0,A);
  z+=r(-W,-54,10,206,0,'#fff','opacity=".25"')+r(W-12,-54,12,206,0,GR,'opacity=".16"')+p(`M-${W} -54H${W}V-40H-${W}Z`,GR,'opacity=".18"')+p(`M-${W+13} -48L0 -112L${W+13} -48L${W+13} -60L0 -126L-${W+13} -60Z`,KO)+p(`M-${W} -53L0 -112L${W} -53Z`,A)+c(0,-74,8,KO);
  z+=otw?r(-32,-8,64,160,3,'#3a2430')+r(-32,-8,64,160,3,'url(#sw)')+p('M32 -8L74 6V166L32 152Z',KO)+p('M32 -8L74 6V166L32 152Z',A,'opacity=".9"')+p('M40 2L67 11V74L40 66Z','none',`stroke="${KO}" stroke-width="3"`):r(-32,-8,64,160,3,KO)+r(-32,-8,64,160,3,'none',`stroke="${zmien(A,.82)}" stroke-width="3"`);
  z+=txt(0,otw?90:86,86,otw?'#8c3417':zmien(A,.86),t);return g(`translate(${x} ${y}) scale(${k})`,z)};
 s+=`<defs><radialGradient id="sw" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#ffe7a4"/><stop offset="1" stop-color="#f3a04a"/></radialGradient></defs>`;
 s+=kab(116,124,.6,KB,'A')+kab(250,124,.6,RO,'B')+kab(104,306,.72,ZI,'C')+kab(262,306,.72,MA,'D',1);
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

// Impostor: muszle na piasku, w jednej z nich ktoś mieszka
const muszla=(A,B)=>{let z='';const K=9;for(let i=0;i<K;i++){const a=(-78+156*i/K)*PI/180,b=(-78+156*(i+1)/K)*PI/180,m=(a+b)/2;z+=p(`M0 34L${n(66*Math.sin(a))} ${n(30-66*Math.cos(a))}Q${n(80*Math.sin(m))} ${n(30-80*Math.cos(m))} ${n(66*Math.sin(b))} ${n(30-66*Math.cos(b))}Z`,i%2?A:B)}
 for(const q of[.45,.7])z+=l(Array.from({length:21},(_,i)=>{const a=(-76+152*i/20)*PI/180;return(i?'L':'M')+n(68*q*Math.sin(a))+' '+n(32-68*q*Math.cos(a))}).join(''),KO,2.6,'opacity=".6"');
 return z+p('M-22 26H22L15 45H-15Z',zmien(A,.86))+p('M-46 -2C-34 -22 -18 -32 0 -35C-16 -26 -30 -10 -36 6Z','#fff','opacity=".25"')};
I.impostor=()=>{let s=`<defs>${gr('pk',[[0,'#bfd9cf'],[.16,'#f0dcb3'],[1,'#e4c48d']])}</defs>`+r(0,0,400,450,0,'url(#pk)')+p('M0 0H400V22C330 44 280 16 200 30S70 50 0 30Z','#5fb2b4')+l('M0 32C70 52 130 44 200 32S330 46 400 24','#fffdf4',9);
 for(let i=0;i<90;i++)s+=c(R(0,400),R(60,450),R(.8,2),'#b98c4e','opacity=".45"');
 const M=[[74,126,-12,KB],[200,112,6,KB],[326,128,14,KB],[70,250,8,KB],[330,252,-10,KB],[78,376,-6,KB],[202,390,10,KB],[326,376,-14,KB]];
 for(const[x,y,o]of M)s+=cien(x+7,y+31,52,17,.27)+g(`translate(${x} ${y}) rotate(${o}) scale(.8)`,muszla('#2a6fb8','#6fb0d8'));
 const no=(k)=>l(`M${k*20} 40Q${k*62} 30 ${k*78} 62M${k*18} 46Q${k*50} 48 ${k*58} 78M${k*12} 50Q${k*32} 60 ${k*32} 86`,CE,9);
 s+=cien(210,300,84,20,.3)+g('translate(200 244) scale(1.02)',no(1)+no(-1)+l('M-14 40L-22 66M14 40L22 66',CE,5)+p('M-44 46C-66 50 -74 66 -62 80C-60 68 -52 66 -46 70C-34 66 -34 52 -44 46Z',MA)+p('M44 46C66 50 74 66 62 80C60 68 52 66 46 70C34 66 34 52 44 46Z',MA)+`<ellipse cx="0" cy="56" rx="38" ry="19" fill="${CE}"/>`+c(-22,68,7.5,GR)+c(22,68,7.5,GR)+c(-19.500,65.500,2.4,KO)+c(24.500,65.500,2.4,KO)+muszla('#2a6fb8','#6fb0d8'));
 return s};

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
module.exports={I,muszla,pejzaz};

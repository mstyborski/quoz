// Ilustracje modułów dla skórki „Japonia i Galeria”: ten sam układ co Galeria, rysunek w duchu drzeworytu (cieniowane tła, przygaszone barwy
// roślinne, cienka linia tuszu, faktura papieru). Rysowane w SVG, bez AI i bez cudzych wzorów.
// Użycie: node nowy/narzedzia/ilustracje-japonia.js [początek nazwy] -> nowy/ilu/jp/<id>.webp (800 x 900). Na telefonie widać środek 400 x 392.
const fs=require('fs'),{chromium}=require('playwright');
let seed=11;const R=(a,b)=>{seed=(seed*16807)%2147483647;return a+(b-a)*seed/2147483647};
const n=v=>(+v).toFixed(1),PI=Math.PI;
const c=(x,y,q,f,e='')=>`<circle cx="${n(x)}" cy="${n(y)}" r="${n(q)}" fill="${f}" ${e}/>`;
const p=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const l=(d,s,w,e='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const r=(x,y,w,h,q,f,e='')=>`<rect x="${n(x)}" y="${n(y)}" width="${n(w)}" height="${n(h)}" rx="${q}" fill="${f}" ${e}/>`;
const g=(t,s,e='')=>`<g transform="${t}" ${e}>${s}</g>`;
const gr=(id,L,x2=0,y2=1)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${L.map(([o,f,a])=>`<stop offset="${o}" stop-color="${f}"${a===undefined?'':` stop-opacity="${a}"`}/>`).join('')}</linearGradient>`;
const txt=(x,y,s,f,t,e='')=>`<text x="${x}" y="${y}" font-size="${s}" fill="${f}" text-anchor="middle" style="font-family:CMU" ${e}>${t}</text>`;
// barwy: tusz, indygo, cynober, ochra, mech, wiśnia, papier
const T='#2b2f3d',IN='#2f4a69',IJ='#6f8fa3',CY='#c04a35',OC='#d2a24c',ME='#6f8662',WI='#e6b3ae',PA='#f5ecdc',KO='#fbf6ea';
const tlo=(L,id='t')=>`<defs>${gr(id,L)}</defs>`+r(0,0,400,450,0,`url(#${id})`);
const kwiat=(x,y,q,o,f='#f6d5d0')=>g(`translate(${n(x)} ${n(y)}) rotate(${n(o)}) scale(${n(q/10)})`,[0,72,144,216,288].map(a=>g(`rotate(${a})`,p('M0 0C-6.5 -3 -6.6 -10 -2 -10.6L0 -8.8L2 -10.6C6.6 -10 6.5 -3 0 0Z',f))).join('')+[0,72,144,216,288].map(a=>g(`rotate(${a+36})`,l('M0 0V-3.6',CY,.7))).join('')+c(0,0,1.5,CY));
const platek=(x,y,q,o,f='#f3cfca')=>g(`translate(${n(x)} ${n(y)}) rotate(${n(o)}) scale(${n(q/10)})`,p('M0 0C-6.5 -3 -6.6 -10 -2 -10.6L0 -8.8L2 -10.6C6.6 -10 6.5 -3 0 0Z',f));
const gora=(y,a,f,e='',s=1)=>{let d=`M-5 460V${y}`;for(let x=-5;x<=405;x+=6)d+=`L${x} ${n(y-a*(.55*Math.sin(x/61+s)+.3*Math.sin(x/27+s*2.3)+.15*Math.sin(x/11+s*5)))}`;return p(d+'V460Z',f,e)};
const mgla=(id,y,h,f)=>`<defs>${gr(id,[[0,f,0],[.5,f,.9],[1,f,0]])}</defs>`+r(0,y,400,h,0,`url(#${id})`);
const I={};

// Quiz: cztery lampiony z odpowiedziami, jeden zapalony
I.quiz=()=>{let s=tlo([[0,'#27405f'],[.45,'#6a7f97'],[.75,'#e2b79b'],[1,'#efcfae']]);
 s+=gora(352,26,'#8d8fa0','opacity=".75"',.4)+mgla('m1',330,70,'#efcfae')+gora(400,20,'#46566f','',2)+gora(430,14,'#26344b','',4.2);
 s+=l('M-6 30C70 18 150 34 226 24S350 10 408 26',T,7)+l('M226 24C250 40 262 44 290 44M96 24C82 42 70 46 52 48',T,3.4);
 for(const[x,y,q]of[[26,34,12],[60,46,10],[150,22,12],[208,34,11],[292,44,13],[332,16,12],[380,26,11],[116,18,9]])s+=kwiat(x,y,q,R(0,72));
 const la=(x,y,k,f,cien,t,lit)=>{let b=`<radialGradient id="l${t}" cx=".5" cy=".55" r=".62"><stop offset="0" stop-color="${lit?'#fff3cf':f}"/><stop offset=".55" stop-color="${f}"/><stop offset="1" stop-color="${cien}"/></radialGradient><radialGradient id="h"><stop offset="0" stop-color="#ffe6a8" stop-opacity=".85"/><stop offset="1" stop-color="#ffe6a8" stop-opacity="0"/></radialGradient>`;
  const B='M-34 -56C-62 -34 -62 34 -34 56H34C62 34 62 -34 34 -56Z';let z='';for(let i=-4;i<=4;i++){const yy=i*12,w=54-i*i*1.1;z+=l(`M${n(-w)} ${yy}Q0 ${yy+7} ${n(w)} ${yy}`,cien,1.5,'opacity=".7"')}
  return `<defs>${b}</defs>`+(lit?c(x,y,118,'url(#h)'):'')+g(`translate(${x} ${y}) scale(${k})`,p(B,`url(#l${t})`)+z+r(-30,-66,60,12,3,T)+r(-26,54,52,11,3,T)+l('M0 65V92M-5 70V86M5 70V86',CY,2.4)+txt(0,21,62,lit?CY:KO,t))};
 s+=l('M108 24V100M292 40V80M116 24V280M288 40V260',T,1.8);
 s+=la(108,146,.98,'#b9523f','#7f2f28','A')+la(292,132,.94,'#4f7287','#2b475f','B')+la(116,322,.94,'#7f9270','#4e6149','C')+la(288,306,1.06,'#ffd98a','#d99a4a','D',1);
 return s};

// Głosowanie: uniesione wachlarze ze znakami „tak” (koło) i „nie” (krzyż)
I.glosowanie=()=>{let s=tlo([[0,'#a9c0c4'],[.5,'#e6e3d2'],[1,'#f3e3cb']]);
 s+=c(200,168,118,'#d9694f','opacity=".92"')+mgla('g0',206,110,'#ede2cc')+gora(262,16,'#b9c4bb','opacity=".6"',1.4);
 const w=(x,y,Q,o,A,B,zn,zc,wz)=>{const a0=-68,K=14,st=136/K,pt=(q,a)=>`${n(q*Math.sin(a*PI/180))} ${n(-q*Math.cos(a*PI/180))}`;let z='';
  for(let i=0;i<K;i++){const a=a0+i*st;z+=p(`M${pt(Q*.36,a)}L${pt(Q,a)}L${pt(Q*.985,a+st/2)}L${pt(Q,a+st)}L${pt(Q*.36,a+st)}Z`,i%2?A:B)}
  if(wz)for(let i=0;i<K;i++){const a=a0+(i+.5)*st;z+=c(...pt(Q*.9,a).split(' ').map(Number),Q*.022,wz)}
  z+=l(`M${pt(Q*.36,a0)}${Array.from({length:K},(_,i)=>'L'+pt(Q*.36,a0+(i+1)*st)).join('')}`,T,1.4,'opacity=".5"');
  let zeb='';for(let i=0;i<=K;i+=1)zeb+=l(`M0 0L${pt(Q*.37,a0+i*st)}`,i%K?'#8a6a45':T,i%K?2.4:4.6);
  const zy=-Q*.67,q=Q*.17;z+=zn==='o'?`<circle cx="0" cy="${n(zy)}" r="${n(q)}" fill="none" stroke="${zc}" stroke-width="${n(Q*.062)}"/>`:zn==='x'?l(`M${n(-q)} ${n(zy-q)}L${n(q)} ${n(zy+q)}M${n(q)} ${n(zy-q)}L${n(-q)} ${n(zy+q)}`,zc,Q*.066):'';
  return g(`translate(${x} ${y}) rotate(${o})`,l(`M0 0V${n(Q*.62)}`,'#5a4632',Q*.085)+zeb+z+c(0,0,Q*.045,OC))};
 s+=w(66,204,104,-14,'#5e7f92','#6f91a3','o',KO)+w(336,196,106,13,'#8c9d78','#9bab86','o',KO)+w(200,190,122,0,PA,'#e9dcc4','o',CY,WI);
 s+=w(116,330,124,-8,'#c9786b','#d68a7c','o',KO,'#f3cfca')+w(296,336,126,9,'#2f4a69','#3a5877','x','#f0c9a0','#8fa9b8');
 s+=p('M0 450V424C70 408 130 430 200 418S330 410 400 424V450Z','#e8d6b8');
 return s};

// Pytania z sali: paski papieru z pytaniami zawieszone na bambusie
I.pytania=()=>{let s=tlo([[0,'#3b5a72'],[.55,'#8fb0ae'],[1,'#dfe2c8']]);
 s+=c(292,112,70,'#f7eccb')+c(292,112,92,'#f7eccb','opacity=".22"')+gora(396,20,'#7f9f95','opacity=".8"',.9)+mgla('p0',360,70,'#dfe2c8')+gora(436,12,'#56766b','',3);
 const lod=(x,k,f,j)=>{let z='';for(let y=-20;y<470;y+=j)z+=r(x-k/2,y,k,j-3,3,f)+r(x-k/2-1.5,y+j-5,k+3,5,2,'#33503f');return z};
 s+=g('rotate(3 60 200)',lod(44,26,'#6f8f5f',92))+g('rotate(-2 370 200)',lod(378,17,'#587a5a',78));
 const li=(x,y,a,q,f='#4d7052')=>g(`translate(${x} ${y}) rotate(${a}) scale(${q})`,p('M0 0C14 -10 40 -10 62 2C40 8 14 8 0 0Z',f)+l('M4 0L54 1.6','#33503f',.8,'opacity=".6"'));
 s+=l('M46 64C120 34 220 40 330 70','#4d6b4a',5)+l('M330 70C352 76 366 74 380 66','#4d6b4a',3.4);
 for(const[x,y,a,q,f]of[[50,66,-50,1.1],[70,58,-24,1.2,'#6f8f5f'],[112,46,-58,.9],[150,42,-30,1.1],[204,42,-56,.9,'#6f8f5f'],[244,46,-26,1.1],[300,60,-48,.9],[332,70,-12,1,'#6f8f5f'],[336,74,38,.9],[56,196,28,1.1],[56,200,60,.9,'#6f8f5f'],[374,232,152,1],[374,236,120,.9]])s+=li(x,y,a,q,f);
 const ps=(x,y,h,w,o,f,z)=>g(`translate(${x} ${y}) rotate(${o})`,l('M0 0V26',KO,1.6)+r(-w/2+3,29,w,h,2,'#1d2c3a','opacity=".18"')+r(-w/2,26,w,h,2,f)+c(0,34,2.6,T)+z);
 const pis=(h,f,q=3)=>{let z='';for(let i=0;i<q;i++){const x=(i-(q-1)/2)*13;let y=50+R(0,10);const k=h-12+R(0,10)-(i%2?22:0);while(y<k){const m=R(9,20);z+=l(`M${x} ${n(y)}q${n(R(-3,3))} ${n(m/2)} 0 ${n(m)}`,f,2.6,'opacity=".75"');y+=m+6}}return z};
 s+=ps(112,48,168,46,3,'#e7b9a9',pis(176,'#7f2f28'))+ps(306,64,176,48,-3,'#e3c987',pis(184,'#5a4632'));
 s+=ps(258,52,118,40,4,'#a9c3b2',pis(124,'#33503f',2))+ps(352,74,104,36,5,'#c3cfd8',pis(110,IN,2))+ps(74,58,96,32,-4,'#c3cfd8',pis(100,IN,2));
 s+=ps(200,42,268,104,-1,KO,txt(0,252,220,CY,'?')+l('M-34 292H34',CY,2,'opacity=".6"'));
 return s};

// Kolokwium: zwój z zaznaczonymi odpowiedziami, pędzel, kałamarz i dym kadzidła, którym dawniej odmierzano czas
I.test=()=>{let s=tlo([[0,'#d9bd84'],[1,'#c39a5c']]);
 for(let y=0;y<450;y+=7)s+=l(`M0 ${y}H400`,'#a97f45',.9,'opacity=".33"');s+=r(286,0,16,450,0,IN,'opacity=".92"');for(let y=6;y<450;y+=22)s+=p(`M294 ${y}l5 7l-5 7l-5 -7Z`,OC,'opacity=".8"');
 s+=g('translate(152 226) rotate(-5)',r(-100,-186,212,386,4,'#5a4020','opacity=".25"')+r(-106,-192,212,384,3,'#7e96a0')+r(-106,-176,212,10,0,OC)+r(-106,166,212,10,0,OC)+r(-88,-154,176,308,1,KO)+r(-120,-202,240,16,8,'#4a3426')+r(-120,186,240,16,8,'#4a3426')+[-120,108].map(x=>r(x,-202,12,16,5,CY)+r(x,186,12,16,5,CY)).join('')
  +[0,1,2,3].map(i=>{const y=-112+i*72;return `<circle cx="-50" cy="${y}" r="21" fill="none" stroke="${T}" stroke-width="5.5" stroke-dasharray="${i%2?'112 20':'118 14'}" stroke-linecap="round" transform="rotate(${i*70-60} -50 ${y})"/>`+(i<3?l(`M-61 ${y}L-52 ${y+10}L-32 ${y-18}`,CY,7.5):'')+l(`M-8 ${y-9}q30 -5 ${62-i%2*14} 0`,T,6,'opacity=".85"')+l(`M-8 ${y+11}q20 -3 ${38+i%2*16} 1`,T,4,'opacity=".45"')}).join(''));
 // pędzel
 s+=g('translate(300 262) rotate(28)',r(-9,-196,18,214,7,'#8f3a2b')+r(-9,-196,6,214,4,'#b9604b')+r(-10,-10,20,20,2,OC)+l('M0 -196q-10 -14 0 -22q10 8 0 22',CY,3)+p('M-10 10H10C13 34 6 52 -1 70C-8 52 -13 34 -10 10Z','#efe3cc')+p('M-10.6 32C-8 40 6 40 10 30C9 46 4 58 -1 70C-6 58 -10 46 -10.6 32Z',T));
 s+=g('translate(338 386)',r(-52,-32,104,66,10,'#1f232e')+r(-44,-25,88,52,7,'#363c4c')+`<ellipse cx="-14" cy="1" rx="22" ry="18" fill="#12151d"/>`+l('M-24 -6q8 -8 18 -5','#8793a8',2.4));
 s+=l('M362 132V60',CY,3.6)+c(362,60,3.4,'#ffcf7a')+r(346,130,32,16,6,IN)+l('M362 54C350 40 374 30 362 14S350 -6 360 -14','#fbf6ea',4,'opacity=".6"');
 return s};

// Impostor: maska lisa, który w opowieściach przybiera ludzką postać
I.impostor=()=>{let s=tlo([[0,'#20344f'],[1,'#3f6076']]);
 s+=`<defs>${gr('i0',[[0,'#fff',0],[.45,'#fff',0],[.8,'#fff',1]])}<mask id="i1"><rect width="400" height="450" fill="url(#i0)"/></mask></defs><g mask="url(#i1)">`;
 for(let j=0;j<17;j++)for(let i=-1;i<9;i++){const x=i*52+(j%2?26:0),y=200+j*17;s+=[26,19,12,5].map((q,k)=>c(x,y,q,k%2?'#36536c':'#2b4560')).join('')}s+='</g>'
 s+=c(200,190,150,'#e9c98c','opacity=".95"')+c(200,190,150,'none',`stroke="${KO}" stroke-width="1.6" opacity=".6"`);
 const L=(k)=>g(`translate(200 0) scale(${k} 1)`,
  p('M0 128C-22 120 -44 116 -62 118C-78 92 -98 62 -118 46C-126 92 -122 132 -112 162C-116 206 -98 250 -64 282C-42 304 -22 332 0 352Z','#f8f1e2')
  +p('M-104 78C-108 104 -106 126 -100 146C-92 134 -82 126 -72 122C-82 104 -92 90 -104 78Z',CY)
  +p('M-86 188C-66 176 -44 184 -30 206C-50 210 -72 206 -86 188Z',T)+p('M-74 190C-62 184 -48 190 -40 202C-54 204 -66 200 -74 190Z','#e2ae4b')+p('M-58 186C-52 192 -51 199 -55 203C-60 199 -61 191 -58 186Z',T)
  +p('M-94 178C-72 160 -44 166 -22 200C-46 178 -70 174 -94 178Z',CY)
  +p('M-108 214C-90 220 -72 222 -56 218C-72 230 -92 232 -106 224Z',CY)+p('M-100 236C-84 242 -68 242 -54 236C-68 250 -84 252 -96 246Z',CY)+p('M-84 262C-72 264 -62 262 -52 256C-60 268 -68 274 -78 272Z',CY)
  +p('M0 134C-10 142 -13 156 0 178Z',CY)+p('M-22 142C-26 154 -22 164 -14 172C-14 160 -16 150 -22 142Z',CY)
  +l('M0 316C-14 322 -26 314 -36 298',T,3)+l('M-14 296L-44 288M-14 302L-42 302',T,1.6,'opacity=".7"'));
 s+=p('M84 120C40 150 20 230 44 300M316 120C360 150 380 230 356 300','none',`stroke="${CY}" stroke-width="6" stroke-linecap="round"`);
 s+=g('translate(5 9)',p('M200 128C156 116 124 100 82 46C74 92 78 132 88 162C84 206 102 250 136 282C158 304 178 332 200 352C222 332 242 304 264 282C298 250 316 206 312 162C322 132 326 92 318 46C276 100 244 116 200 128Z','#182638','opacity=".35"'));
 s+=L(1)+L(-1)+p('M184 288C190 280 210 280 216 288C214 300 206 306 200 308C194 306 186 300 184 288Z',T);
 for(const[x,y]of[[44,304],[356,304]])s+=g(`translate(${x} ${y})`,c(0,0,9,OC)+l('M0 8V40M-5 10L-7 38M5 10L7 38',CY,3));
 const kl=(x,y,q,o,f)=>g(`translate(${x} ${y}) rotate(${o}) scale(${q})`,p('M0 20L-2 8L-14 12L-10 5L-22 -2L-13 -4L-14 -14L-5 -8L0 -24L5 -8L14 -14L13 -4L22 -2L10 5L14 12L2 8Z',f));
 return s+kl(52,60,1.1,-20,'#c9643f')+kl(352,392,1.25,30,'#c9643f')+kl(62,398,.95,12,'#d98d4a')+kl(346,44,.8,40,'#d98d4a')+kl(150,412,.7,-40,'#b04632')};

// Impreza: fajerwerki nad rzeką i łodzie z lampionami
I.impreza=()=>{let s=tlo([[0,'#17263f'],[.6,'#3f5a7a'],[.68,'#8c8fa3']]);
 const hb=(x,y,Q,k,f,f2)=>{let z=c(x,y,Q*1.05,f,'opacity=".1"');for(const[q,m,w,o]of[[1,k,2.6,0],[.66,Math.round(k*.7),2.2,.2],[.34,Math.round(k*.4),2,.1]])for(let i=0;i<m;i++){const a=o+i*2*PI/m,e=q*Q,ex=x+e*Math.sin(a),ey=y-e*Math.cos(a)+e*e/Q*.2;z+=l(`M${n(x+e*.42*Math.sin(a))} ${n(y-e*.42*Math.cos(a))}Q${n(x+e*.8*Math.sin(a))} ${n(y-e*.82*Math.cos(a))} ${n(ex)} ${n(ey)}`,q===.66?f2:f,w,'opacity=".9"')+c(ex,ey,w*1.25,q===.66?f:f2)}return z+c(x,y,4,KO)};
 s+=hb(148,128,108,30,'#f0b45c','#fbe6b4')+hb(312,96,70,22,'#e58a78','#f8d8cc')+hb(322,226,50,18,'#9fc2c4','#e6f0e6')+hb(44,240,38,14,'#e58a78','#f8d8cc');
 s+=gora(290,18,'#33496a','',1.2)+gora(306,10,'#22344f','',3.4);
 s+=`<defs>${gr('r0',[[0,'#5f7390'],[1,'#1c2d48']])}</defs>`+r(0,304,400,150,0,'url(#r0)');
 for(let i=0;i<54;i++){const x=148+R(-70,70)*(i%3?1:.5),y=R(312,440);s+=l(`M${n(x-R(5,16))} ${n(y)}H${n(x+R(5,16))}`,'#f0b45c',2.2,`opacity="${n(R(.25,.8))}"`)}
 for(let i=0;i<24;i++){const x=314+R(-34,34),y=R(312,420);s+=l(`M${n(x-R(4,10))} ${n(y)}H${n(x+R(4,10))}`,'#e9a090',2,`opacity="${n(R(.25,.7))}"`)}
 const lo=(x,y,k)=>g(`translate(${x} ${y}) scale(${k})`,p('M-96 0C-60 14 60 14 100 -10C92 16 74 28 56 30H-60C-78 28 -90 16 -96 0Z','#141b28')+l('M-90 4C-50 16 56 16 94 -4',OC,1.8,'opacity=".7"')+p('M-52 -40H46L58 -32H-64Z','#141b28')+l('M-48 -34V6M-6 -34V6M40 -34V6','#141b28',4)+r(-46,-34,84,38,0,'#f2c777','opacity=".5"')
  +[-27,16].map(q=>p(`M${q-9} 6C${q-10} -14 ${q+10} -14 ${q+9} 6Z`,'#141b28')+c(q,-15,6.5,'#141b28')).join('')
  +[-60,-36,-12,12,36,56].map((q,i)=>`<ellipse cx="${q}" cy="-24" rx="7" ry="9" fill="${i%2?'#f7d58b':'#e0705a'}"/>`).join(''));
 s+=lo(290,350,.62)+lo(150,392,1.08);
 for(const[x,y]of[[106,424],[132,430],[162,430],[190,424],[270,368],[300,370]])s+=l(`M${x-9} ${y}H${x+9}M${x-5} ${y+6}H${x+5}`,'#f7d58b',2,'opacity=".6"');
 return s};

// pierścień pędzlem: szerokość maleje ku końcowi, a włosy pędzla zostawiają smugi
const enso=(x,y,Q,W,a0,a1,f,sm)=>{const K=150,w=t=>W*(.62+.5*Math.sin(PI*Math.min(1,t*1.5))-.42*t),A=[],B=[];for(let i=0;i<=K;i++){const t=i/K,a=a0+(a1-a0)*t,q=Q+3*Math.sin(a*2+1),h=w(t)/2;A.push([x+(q+h+R(-.6,.6))*Math.sin(a),y-(q+h)*Math.cos(a)]);B.push([x+(q-h+R(-.6,.6))*Math.sin(a),y-(q-h)*Math.cos(a)])}
 let s=p('M'+A.concat(B.reverse()).map(u=>u.map(n).join(' ')).join('L')+'Z',f);
 for(let j=0;j<11;j++){const o=(j/10-.5)*.86,t0=R(.42,.72);let d='';for(let i=0;i<=60;i++){const t=t0+(1-t0)*i/60,a=a0+(a1-a0)*t,q=Q+3*Math.sin(a*2+1)+o*w(t);d+=(i?'L':'M')+n(x+q*Math.sin(a))+' '+n(y-q*Math.cos(a))}s+=l(d,sm,R(.7,2.1),'opacity=".75"')}return s};
// Matura: góra jako cel i pierścień postępu ze znaku Q Matury, namalowany jednym ruchem pędzla
I.matura=()=>{let s=tlo([[0,'#7fa0ae'],[.5,'#dfe0d2'],[1,'#efdcc0']]);
 s+=c(268,150,34,'#d2553d');
 s+=`<defs>${gr('f0',[[0,'#39597a'],[.7,'#7f9bab'],[1,'#c6cfc8']])}<clipPath id="fu"><path d="M46 336C104 302 146 232 172 170Q178 160 186 163L196 160L206 164Q216 160 222 170C250 232 292 302 354 336Z"/></clipPath></defs>`;
 s+=p('M46 336C104 302 146 232 172 170Q178 160 186 163L196 160L206 164Q216 160 222 170C250 232 292 302 354 336Z','url(#f0)')+`<g clip-path="url(#fu)">`+p('M140 140H260V214L248 226L240 206L230 236L220 210L210 244L200 212L188 238L178 208L166 232L158 212L140 222Z',KO)+l('M206 250C222 280 250 312 280 330M188 256C176 286 150 316 120 332','#39597a',2,'opacity=".35"')+'</g>';
 s+=mgla('n1',284,70,'#ece2cd')+gora(352,12,'#8fa593','opacity=".9"',2.2)+mgla('n2',340,46,'#ece2cd')+gora(392,14,'#5f7b68','',.6);
 const so=(x,y,k)=>g(`translate(${x} ${y}) scale(${k})`,l('M0 0C-4 -16 5 -26 0 -44',T,4)+[[-3,-44,24],[9,-32,18],[-12,-25,18]].map(([a,b,q])=>`<ellipse cx="${a}" cy="${b}" rx="${q}" ry="${q*.36}" fill="#34513f"/>`).join(''));
 s+=so(70,392,1)+so(100,398,.75)+so(338,396,.95);
 s+=l(`M${n(200+168*Math.sin(PI*1.6))} ${n(225-168*Math.cos(PI*1.6))}A168 168 0 0 1 ${n(200+168*Math.sin(PI*.05))} ${n(225-168*Math.cos(PI*.05))}`,KO,9,'opacity=".6"')+enso(200,225,168,34,PI*.04,PI*1.62,'#c08a34','#f0d9a6');
 const a=PI*1.75;s+=l(`M${n(200+146*Math.sin(a))} ${n(225-146*Math.cos(a))}L${n(200+192*Math.sin(a))} ${n(225-192*Math.cos(a))}`,T,17)+l(`M${n(200+146*Math.sin(a))} ${n(225-146*Math.cos(a))}L${n(200+192*Math.sin(a))} ${n(225-192*Math.cos(a))}`,KO,9);
 return s};

// Fiszki: trzy karty z motywami pór roku i symbolami do zapamiętania
I.fiszki=()=>{let s=tlo([[0,'#c8604a'],[1,'#dd9a78']]);
 for(let y=0;y<13;y++)for(let x=0;x<12;x++){const X=x*38+(y%2?19:0),Y=y*38;s+=l([0,1,2,3,4,5].map(i=>`M${X} ${Y}L${n(X+19*Math.sin(i*PI/3))} ${n(Y-19*Math.cos(i*PI/3))}`).join(''),'#f1c7a8',1.3,'opacity=".33"')}
 const kr=(id,x,y,o,tl,w)=>g(`translate(${x} ${y}) rotate(${o})`,r(-72,-116,152,244,10,'#4a1d18','opacity=".28"')+r(-76,-122,152,244,10,KO)+`<clipPath id="${id}"><rect x="-67" y="-113" width="134" height="226" rx="5"/></clipPath><g clip-path="url(#${id})">${r(-67,-113,134,226,0,tl)}${w}</g>`);
 const zn=(x,y,t)=>c(x,y,25,KO)+txt(x,y+12,36,CY,t);
 // księżyc i trawy
 s+=kr('k1',104,236,-15,'#2f4a69',c(8,-40,44,'#f5e3b4')+p('M-70 116V66C-40 40 20 44 70 74V116Z','#1f3049')+[-52,-34,-14,8,28,48].map((x,i)=>l(`M${x} 90Q${x+4} ${30-i%3*14} ${x+26} ${-4-i%3*16}`,'#d9c08a',2.6)+[0,1,2,3].map(j=>l(`M${x+26-j*5} ${-4-i%3*16+j*9}q10 -2 15 5`,'#efe0b8',2)).join('')).join('')+zn(-36,-80,'π'));
 // wiśnia
 s+=kr('k3',298,240,15,'#a9c0c4',l('M70 20C30 14 10 -10 -20 -20S-56 -50 -70 -48M8 -8C10 -34 28 -50 44 -58M-24 -22C-30 4 -44 20 -58 28',T,7)+[[-52,-50,17],[-22,-22,19],[8,-4,16],[42,-58,19],[26,-36,15],[44,18,18],[-44,18,17],[-58,34,14],[-4,-36,13]].map(([x,y,q],i)=>kwiat(x,y,q,i*31,i%2?'#f8dcd6':'#efb9b3')).join('')+[[-10,60],[20,78],[-36,88],[46,64],[4,98]].map(([x,y],i)=>platek(x,y,13,i*70,'#f6d5d0')).join('')+zn(34,-86,'∫'));
 // żuraw na tle słońca
 s+=kr('k2',200,214,0,'#efdcb6',c(0,-34,54,CY)+p('M-70 116V84C-50 74 -30 84 -10 78S40 70 70 84V116Z',IJ)+l('M-60 98q14 -8 28 0t28 0t28 0t28 0',KO,2)
  +g('translate(2 8) scale(.92)',l('M-2 44V84M12 42V84M-2 84l-9 3M12 84l-9 3',T,3)+p('M-44 38C-52 14 -30 -6 0 -4C20 -2 30 12 26 28C20 46 -14 50 -44 38Z',KO)+p('M-56 46C-60 26 -44 16 -20 18C-10 30 -18 44 -34 48C-44 50 -52 50 -56 46Z',T)+l('M-40 24q10 6 24 4M-34 32q8 4 16 2','#8f98a8',1.6)
   +l('M18 10C38 -4 26 -28 32 -50',KO,11)+l('M25 0C34 -10 27 -26 31 -40',T,9)+c(33,-54,8.4,KO)+p('M26 -58C30 -66 38 -65 41 -58Z',CY)+p('M40 -57L66 -51L40 -49Z',OC)+c(36,-54,1.7,T))
  +zn(-34,-80,'√2'));
 return s};

// Kółko: sangaku, czyli drewniana tablica z zadaniem geometrycznym, jakie wieszano w świątyniach; okręgi styczne liczone z twierdzenia Kartezjusza
I.kolo=()=>{let s=tlo([[0,'#8a5f3a'],[1,'#6f4729']]);
 for(let i=0;i<46;i++){const y=i*10+R(-3,3);s+=l(`M0 ${n(y)}C120 ${n(y+R(-7,7))} 260 ${n(y+R(-7,7))} 400 ${n(y+R(-4,4))}`,'#4f311b',R(.6,1.8),'opacity=".35"')}
 const X=200,Y=225,Q=182,ad=(a,b)=>[a[0]+b[0],a[1]+b[1]],mn=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sk=(a,k)=>[a[0]*k,a[1]*k];
 const F=[CY,IN,OC,'#8ea384',WI,'#7fa0ae','#efe3c8','#8f3a2b'];const O=[],wid=new Set();
 // okrąg: krzywizna k i iloczyn krzywizny ze środkiem
 const st=[{k:-1,z:[0,0]},{k:2,z:[1,0]},{k:2,z:[-1,0]},{k:3,z:[0,2]}];
 const dod=o=>{const t=o.k+'|'+o.z.map(v=>v.toFixed(4));if(wid.has(t))return false;wid.add(t);O.push(o);return true};st.forEach(dod);
 let kol=[st];while(kol.length){const nx=[];for(const q of kol)for(let i=0;i<4;i++){const in3=q.filter((_,j)=>j!==i),m={k:2*in3.reduce((a,b)=>a+b.k,0)-q[i].k,z:ad(sk(in3.reduce((a,b)=>ad(a,b.z),[0,0]),2),sk(q[i].z,-1))};if(m.k>86||m.k<=0||!dod(m))continue;nx.push([...in3,m])}kol=nx}
 s+=r(14,38,372,374,8,'#3f2716')+r(24,48,352,354,3,'#ead9b6');for(const[x,y]of[[34,58],[366,58],[34,392],[366,392]])s+=c(x,y,4,'#8a5f3a');
 const q0=Q*.93;s+=c(X,Y,q0,'#2b2f3d')+c(X,Y,q0-2,'#f3e7cd');
 O.filter(o=>o.k>0).forEach(o=>{const q=q0/o.k,x=X+q0*o.z[0]/o.k,y=Y-q0*o.z[1]/o.k,f=F[o.k===2?(o.z[0]>0?0:1):o.k===3?2:(o.k*5+Math.round(Math.abs(o.z[0])))%8];s+=c(x,y,q,f,`stroke="${T}" stroke-width="${q>20?1.8:q>6?1.1:.5}"`);
  if(q>40)s+=[.8,.6,.4,.2].map(k=>c(x,y,q*k,'none',`stroke="${KO}" stroke-width="1.6" opacity=".5"`)).join('');else if(q>13)s+=c(x,y,q*.5,'none',`stroke="${KO}" stroke-width="1.3" opacity=".55"`)});
 return s};

// tło nagłówka strony: ptaki i pasma gór we mgle, które bez krawędzi przechodzą w papier
const niebo=()=>{const B='#f4ebdd';let s=`<defs>${gr('t',[[0,'#d5dfdc'],[.45,'#f0e2d2'],[.8,B]])}${gr('ko',[[0,B,0],[.45,B,0],[1,B,1]])}${gr('le',[[0,B,.9],[.4,B,.55],[.75,B,0]],1,0)}</defs>`+r(0,0,1600,520,0,'url(#t)');
 const m=(y,a,f,o,q)=>{let d='M0 520';for(let x=0;x<=1600;x+=8)d+=`L${x} ${n(y-a*(.6*Math.sin(x/170+q)+.28*Math.sin(x/71+q*2)+.12*Math.sin(x/29+q*4)))}`;return p(d+'V520Z',f,`opacity="${o}"`)};
 s+=m(250,58,'#a9bcc0',.55,.6)+m(310,46,'#93aaae',.5,2.4)+m(372,34,'#8aa39c',.42,4.4)+m(424,26,'#9fb09c',.4,1.1);
 for(const[x,y,k]of[[1212,62,1],[1250,46,.8],[1282,68,.7]])s+=l(`M${x-14*k} ${y-5*k}Q${x-5*k} ${y-8*k} ${x} ${y}Q${x+5*k} ${y-8*k} ${x+14*k} ${y-5*k}`,'#5b6470',2.4,'opacity=".6"');
 return s+r(0,0,1600,520,0,'url(#ko)')+r(0,0,1600,520,0,'url(#le)')};
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:400,height:450},deviceScaleFactor:2});
 const f=fs.readFileSync(__dirname+'/../../vendor/fonts/cmu-serif/cmu-serif-700-roman.woff2').toString('base64'),NAZ={quiz:'quiz',glosowanie:'glos',pytania:'pyt',test:'test',impostor:'impo',impreza:'impr',matura:'mat',fiszki:'fisz',kolo:'kolo'};
 for(const[id,fn]of Object.entries(I)){if(process.argv[2]&&!id.startsWith(process.argv[2]))continue;seed=11;
  // faktura papieru: drobne ziarno i dłuższe włókna, na całym obrazie, żeby barwy wyglądały na odbite, a nie wyświetlone
  await pg.setContent(`<style>@font-face{font-family:CMU;src:url(data:font/woff2;base64,${f})}body{margin:0}svg{display:block;position:absolute}</style><svg viewBox="0 0 400 450" width="400" height="450">${fn()}</svg><svg width="400" height="450" style="mix-blend-mode:soft-light;opacity:.55"><filter id="z"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3"/><feColorMatrix type="saturate" values="0"/></filter><rect width="400" height="450" filter="url(#z)"/></svg><svg width="400" height="450" style="mix-blend-mode:soft-light;opacity:.4"><filter id="w"><feTurbulence type="fractalNoise" baseFrequency=".012 .22" numOctaves="3" seed="5"/><feColorMatrix type="saturate" values="0"/></filter><rect width="400" height="450" filter="url(#w)"/></svg>`);
  await pg.evaluate(()=>document.fonts.ready);
  const png=(await pg.screenshot()).toString('base64');
  const w=await pg.evaluate(async(b)=>{const i=new Image();i.src='data:image/png;base64,'+b;await i.decode();const k=document.createElement('canvas');k.width=i.width;k.height=i.height;k.getContext('2d').drawImage(i,0,0);return k.toDataURL('image/webp',.84)},png);
  fs.writeFileSync(`${__dirname}/../ilu/jp/${NAZ[id]}.webp`,Buffer.from(w.split(',')[1],'base64'))}
 if(!process.argv[2]||'niebo'.startsWith(process.argv[2])){await pg.setViewportSize({width:1600,height:520});await pg.setContent(`<style>body{margin:0}</style><canvas id="k" width="1600" height="520"></canvas>`);
  const w=await pg.evaluate(async(s)=>{const i=new Image();i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s);await i.decode();const k=document.getElementById('k');k.getContext('2d').drawImage(i,0,0);return k.toDataURL('image/webp',.86)},`<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="520" viewBox="0 0 1600 520">${niebo()}</svg>`);
  fs.writeFileSync(`${__dirname}/../ilu/jp/niebo.webp`,Buffer.from(w.split(',')[1],'base64'))}
 await b.close()})();

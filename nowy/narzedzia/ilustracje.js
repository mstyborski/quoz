// Ilustracje modułów (skórka „Galeria”), rysowane w SVG bez wzorów z zewnątrz. Użycie: node nowy/narzedzia/ilustracje.js [początek nazwy] -> nowy/ilu/<id>.webp (800 x 900)
const fs=require('fs'),{chromium}=require('playwright');
let seed=7;const R=(a=1,b)=>{seed=(seed*16807)%2147483647;const u=seed/2147483647;return b===undefined?u*a:a+u*(b-a)};
const P=a=>a[Math.floor(R(a.length))],n=v=>(+v).toFixed(1);
const c=(x,y,r,f,e='')=>`<circle cx="${n(x)}" cy="${n(y)}" r="${n(r)}" fill="${f}" ${e}/>`;
const p=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const l=(d,s,w,e='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const r=(x,y,w,h,q,f,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${f}" ${e}/>`;
const g=(t,s)=>`<g transform="${t}">${s}</g>`;
const lin=(id,a,b,x2=0,y2=1)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`;
const burst=(x,y,k,a,b,rot,f)=>{let d='';for(let i=0;i<k*2;i++){const t=rot+i*Math.PI/k,q=(i%2?b:a*(.82+R(.36)));d+=(i?'L':'M')+n(x+q*Math.cos(t))+' '+n(y+q*Math.sin(t))}return p(d+'Z',f)};
const txt=(x,y,s,f,t,e='')=>`<text x="${x}" y="${y}" font-size="${s}" fill="${f}" text-anchor="middle" font-family="RH" font-weight="800" ${e}>${t}</text>`;
const I={};

I.quiz=()=>{let s=`<defs>${lin('q1','#ff6a4d','#d3121f')}${lin('q2','#2b2d42','#0b0c16')}</defs>`+r(0,0,400,450,0,'#f6e7b4');
 s+=burst(200,250,13,268,150,.1,'#ffb02e')+burst(200,250,12,205,118,.3,'#f2431f')+burst(200,250,11,150,96,.2,'#ffd84a');
 // przycisk
 s+=`<ellipse cx="200" cy="372" rx="142" ry="46" fill="#0b0c16"/>`+r(58,326,284,46,0,'url(#q2)')+`<ellipse cx="200" cy="326" rx="142" ry="46" fill="#3c4063"/>`+`<ellipse cx="200" cy="318" rx="112" ry="35" fill="#0b0c16"/>`;
 s+=p('M96 312C96 232 142 196 200 196S304 232 304 312C304 330 257 345 200 345S96 330 96 312Z','url(#q1)')+l('M124 284C130 248 152 226 180 218','#ffd0bd',11);
 // dłoń
 s+=g('translate(232 40) rotate(14)',r(-34,-120,74,150,0,'#1d4ed8')+r(-40,18,86,26,9,'#fff')+p('M-30 40H38C52 74 50 104 40 128C30 146 6 148 -10 140L-34 108C-42 88 -38 60 -30 40Z','#1fb6a6')+l('M-18 112L-26 176','#1fb6a6',25)+l('M6 124L4 146M28 118L26 138','#1fb6a6',24)+l('M-6 118L-7 142M17 126L16 146','#0b7f77',3)+l('M38 74C58 88 60 104 54 120','#1fb6a6',19));
 // cztery odpowiedzi
 const t=(x,y,a,f,k,sh)=>g(`translate(${x} ${y}) rotate(${a})`,sh(f)+txt(0,14,40,'#fff',k));
 s+=t(66,92,-14,'#1d4ed8','A',f=>r(-37,-37,74,74,16,f))+t(338,120,12,'#8b2fc9','B',f=>c(0,0,40,f))+t(52,236,10,'#0b8f80','C',f=>p('M0 -46L44 0L0 46L-44 0Z',f,`stroke="${f}" stroke-width="10" stroke-linejoin="round"`))+t(352,254,-10,'#12131f','D',f=>r(-36,-36,72,72,36,f));
 for(const[x,y,a,f]of[[128,40,20,'#f2431f'],[28,160,60,'#8b2fc9'],[300,40,40,'#0b8f80'],[376,190,10,'#f2431f'],[24,316,30,'#1d4ed8'],[380,336,70,'#0b8f80'],[150,112,0,'#1d4ed8']])s+=g(`translate(${x} ${y}) rotate(${a})`,p('M-10 8L0 -12L10 8Z',f));
 return s+c(108,142,9,'none','stroke="#0b8f80" stroke-width="5"')+c(300,404,0,'#000')};

const hand=(x,y,a,f,d,sl,k=1)=>g(`translate(${x} ${y}) rotate(${a}) scale(${k})`,r(-27,60,54,420,0,f)+r(-37,122,74,400,10,sl)+r(-37,122,74,16,8,'#ffffff66')+r(-37,0,74,86,30,f)+l('M-27 14L-33 -56M-9 6L-11 -78M10 6L12 -74M28 14L35 -48',f,17)+l('M32 54C48 44 56 28 62 8',f,18)+l('M-22 34C-6 46 12 44 24 30M-14 56C0 64 12 60 20 52',d,3.5));
I.glosowanie=()=>{let s=`<defs>${lin('g1','#8fe3ff','#38b6f5')}</defs>`+r(0,0,400,450,0,'url(#g1)');
 s+=c(200,190,150,'#fff34d')+c(200,190,150,'none','stroke="#fff" stroke-width="6" stroke-dasharray="2 20" stroke-linecap="round"');
 s+=hand(70,214,-10,'#6b3fe0','#4623a8','#ffb02e',.86)+hand(332,206,10,'#ff5a36','#b92d10','#0b0c16',.88)+hand(140,140,-4,'#0b0c16','#6f7390','#ff3d7f')+hand(262,132,5,'#13a08d','#075f54','#fff',1.02);
 // kartka do głosowania
 s+=g('translate(196 78) rotate(-7)',r(-62,-54,124,98,10,'#fff')+r(-46,-38,26,26,6,'#12b886')+l('M-41 -26L-34 -19L-24 -33','#fff',5)+r(-10,-32,58,12,6,'#c9d3ea')+r(-46,2,26,26,6,'#e6ebf7')+r(-10,9,44,12,6,'#c9d3ea'));
 s+=l('M136 66C128 70 124 78 126 88','#0b0c16',17)+l('M254 70C262 66 268 62 270 54','#13a08d',17);
 s+=hand(200,322,-2,'#ff8cc6','#c23c86','#1d4ed8',1.05)+hand(32,356,-8,'#ffb02e','#b36a00','#e0252f',.9)+hand(372,350,9,'#1d4ed8','#0c2c91','#ffd84a',.9);
 return s};

I.pytania=()=>{let s=`<defs>${lin('p1','#5a1fd1','#b72be0')}${lin('p2','#ffe14d','#ff9d2e')}</defs>`+r(0,0,400,450,0,'url(#p1)');
 s+=p('M120 -10L280 -10L430 330H-30Z','#ffffff12');
 const b=(x,y,w,h,f,t,dir=1)=>r(x-w/2,y-h/2,w,h,Math.min(h,w)*.42,f)+p(`M${x-14*dir} ${y+h/2-6}L${x-34*dir} ${y+h/2+28}L${x+18*dir} ${y+h/2-6}Z`,f)+t;
 s+=b(204,142,196,170,'url(#p2)',l('M160 122C160 88 184 72 208 72C236 72 254 90 254 114C254 146 208 146 208 176','#2a0b6b',25)+c(208,205,15,'#2a0b6b'));
 s+=b(60,92,86,66,'#25d0c3',l('M36 84H84M36 100H68','#064d4a',8))+b(346,92,80,68,'#ff5a7d',txt(346,106,42,'#fff','∫'),-1)+b(50,212,72,58,'#fff',c(34,212,6,'#5a1fd1')+c(50,212,6,'#5a1fd1')+c(66,212,6,'#5a1fd1'))+b(352,212,76,60,'#4d8dff',txt(352,228,40,'#fff','!'),-1);
 // sala: rzędy głów
 const sk=['#ffb48a','#7a3b1d','#25d0c3','#ff8cc6','#ffd84a','#4d8dff'],hr=['#160738','#ff5a36','#ffe14d','#fff','#e0252f','#0b7f77'],sh=['#ff5a36','#ffd84a','#25d0c3','#ff5a7d','#fff','#4d8dff','#160738'];
 [[292,34,6],[352,42,5],[424,52,4]].forEach(([y,q,k],ri)=>{s+=r(0,y+q*.75,400,120,0,['#3c10a0','#2a0b6b','#160738'][ri]);for(let i=0;i<k;i++){const x=(i+.5)*400/k+(ri%2?0:R(-6,6)),a=sk[(i*5+ri*2)%6],h=hr[(i*3+ri)%6];
  s+=p(`M${n(x-q)} ${y+q*1.75}C${n(x-q)} ${y+q*.7} ${n(x+q)} ${y+q*.7} ${n(x+q)} ${y+q*1.75}Z`,sh[(i*2+ri*3)%7])+r(n(x-q*.2),y+q*.3,q*.4,q*.6,4,a)+c(x,y,q*.58,a);
  s+=i%3==0?p(`M${n(x-q*.64)} ${y+q*.3}C${n(x-q*.9)} ${y-q} ${n(x+q*.9)} ${y-q} ${n(x+q*.64)} ${y+q*.3}Z`,h):i%3==1?c(x,y-q*.12,q*.6,h)+c(x,y-q*.78,q*.26,h):p(`M${n(x-q*.6)} ${y+q*.9}V${y-q*.1}C${n(x-q*.6)} ${y-q*.9} ${n(x+q*.6)} ${y-q*.9} ${n(x+q*.6)} ${y-q*.1}V${y+q*.9}Z`,h)}});
 return s};

I.test=()=>{let s=`<defs>${lin('t1','#ffd52e','#ffb300')}${lin('t2','#ff7a59','#e02d3c',1,0)}</defs>`+r(0,0,400,450,0,'url(#t1)');
 for(let i=0;i<9;i++)s+=l(`M0 ${i*52+10}H400`,'#f5a200',2);for(let i=0;i<8;i++)s+=l(`M${i*52+18} 0V450`,'#f5a200',2);
 s+=c(306,112,104,'#e02d3c')+c(306,112,82,'#fff8e1');for(let i=0;i<12;i++)s+=g(`rotate(${i*30} 306 112)`,r(302,38,8,i%3?12:22,4,'#12131f'));
 s+=p('M306 112L306 36A76 76 0 0 1 379 133Z','#ffb300')+l('M306 112V56M306 112L352 126','#12131f',9)+c(306,112,11,'#e02d3c')+r(290,-14,32,24,6,'#12131f');
 s+=g('translate(150 250) rotate(-9)',r(-104,-176,208,372,32,'#12131f')+r(-90,-158,180,336,18,'#fff')+r(-26,-168,52,8,4,'#3b3d55')
  +[0,1,2,3].map(i=>{const y=-126+i*72,ok=i!=2;return c(-56,y+18,20,ok?'#12b886':'#fff',ok?'':'stroke="#1d4ed8" stroke-width="6"')+(ok?l(`M-66 ${y+18}L-58 ${y+26}L-46 ${y+9}`,'#fff',6):'')+r(-22,y+2,[92,70,88,60][i],12,6,'#12131f')+r(-22,y+24,[60,84,52,78][i],10,5,'#cdd4ea')}).join(''));
 s+=g('translate(258 330) rotate(38)',r(-27,-190,54,40,14,'#ff8cc6')+r(-27,-166,54,24,0,'#cdd4ea')+r(-27,-144,18,190,0,'#1d4ed8')+r(-9,-144,18,190,0,'#3b74ff')+r(9,-144,18,190,0,'#0c2c91')+p('M-27 46L27 46L0 106Z','#ffe3bd')+p('M-9 86L9 86L0 106Z','#12131f'));
 s+=l('M196 418C216 400 226 434 246 416S282 402 296 420S340 430 372 410','#1d4ed8',8);
 return s};

const fish=(x,y,k,a,b,d,ex='')=>g(`translate(${x} ${y}) scale(${k})`,p('M44 0L92 -34C84 -12 84 12 92 34Z',b)+p('M-10 -34C6 -62 34 -52 40 -22ZM0 34C8 54 28 50 32 24Z',b)+p('M-70 4C-54 -46 22 -52 58 0C22 52 -50 46 -70 4Z',a)+l('M-8 -36C4 -12 4 14 -8 38M18 -30C27 -10 27 12 18 31',d,8)+c(-40,-8,12,'#fff')+c(-43,-8,6,'#0b0c16')+l('M-60 16C-52 20 -46 20 -40 16','#0b0c16',4)+ex);
I.impostor=()=>{let s=`<defs>${lin('i1','#12c7b5','#063b6b')}</defs>`+r(0,0,400,450,0,'url(#i1)');
 for(let i=0;i<5;i++)s+=p(`M${40+i*80} -10L${70+i*84} -10L${-60+i*98} 460L${-130+i*92} 460Z`,'#ffffff10');
 for(const[x,y,k]of[[92,62,.72],[244,50,.66],[356,96,.7],[48,150,.74],[326,300,.76],[84,330,.78],[214,362,.72]])s+=fish(x,y,k,'#ff7a2e','#e0301e','#ffd84a');
 s+=c(196,206,112,'#ffe14d')+c(196,206,112,'none','stroke="#fff" stroke-width="5"');
 s+=fish(200,206,1.28,'#7b3ff2','#3f14a8','#ff8cc6',
  // przebranie
  c(-46,-10,19,'#fff','stroke="#0b0c16" stroke-width="6"')+c(-10,-12,19,'#fff','stroke="#0b0c16" stroke-width="6"')+l('M9 -14L34 -22','#0b0c16',5)+c(-50,-8,7,'#0b0c16')+c(-14,-10,7,'#0b0c16')+l('M-62 -36L-38 -34M-22 -36L0 -40','#0b0c16',7)+p('M-34 -4C-24 -2 -22 12 -34 14C-44 14 -44 -2 -34 -4Z','#ff9d7a')+p('M-34 14C-46 10 -58 16 -66 26C-52 32 -40 28 -34 22C-28 28 -14 32 -2 24C-10 14 -24 10 -34 14Z','#0b0c16'));
 // wodorosty, koral, bąbelki
 s+=p('M0 450V404C50 384 90 420 150 408S280 392 400 412V450Z','#ff5a7d')+p('M0 450V428C80 414 160 440 240 430S360 422 400 434V450Z','#8b1e6b');
 for(const[x,h,f]of[[24,100,'#7be04a'],[46,66,'#1f9e4d'],[372,120,'#7be04a'],[348,74,'#1f9e4d']])s+=l(`M${x} 420C${x-22} ${420-h*.35} ${x+22} ${420-h*.6} ${x} ${420-h}`,f,13);
 s+=l('M282 412V372M282 390L264 372V360M282 384L300 368V354','#ffd84a',12);
 for(let i=0;i<13;i++)s+=c(R(14,386),R(16,380),R(4,10),'none','stroke="#c9fff6" stroke-width="3"');
 return s};

I.impreza=()=>{let s=`<defs>${lin('m1','#2a0a5e','#f0217a')}<clipPath id="mk"><circle cx="200" cy="164" r="98"/></clipPath></defs>`+r(0,0,400,450,0,'url(#m1)');
 [['#ff3d7f',-62],['#ffd84a',-28],['#25d0c3',6],['#7b5cff',38],['#ff8a2e',68]].forEach(([f,a])=>s+=g(`rotate(${a} 200 164)`,p('M200 164L146 640H254Z',f,'opacity=".5"')));
 const fw=(x,y,q,f,k)=>{let o='';for(let i=0;i<k;i++)o+=g(`rotate(${i*360/k} ${x} ${y})`,l(`M${x} ${y-q*.35}V${y-q*.78}`,f,5)+c(x,y-q,4.5,f));return o};
 s+=fw(62,78,52,'#ffd84a',12)+fw(346,64,44,'#25d0c3',11)+fw(356,214,30,'#ff8a2e',9)+fw(38,214,28,'#ff8cc6',9);
 s+=l('M200 0V70','#fff',5)+r(184,54,32,20,5,'#fff')+c(200,164,98,'#5a3ae0');
 let k='';const cl=['#ff3d7f','#ffd84a','#25d0c3','#fff','#7b5cff','#ff8a2e','#c9b8ff','#3b1fae'];
 for(let j=-5;j<5;j++){const a0=j*Math.PI/10,a1=(j+1)*Math.PI/10,y0=164+98*Math.sin(a0),y1=164+98*Math.sin(a1),m=98*Math.cos((a0+a1)/2);for(let i=-6;i<6;i++){const x0=200+m*Math.sin(i*Math.PI/12),x1=200+m*Math.sin((i+1)*Math.PI/12);k+=r(n(x0+1.5),n(y0+1.5),n(Math.max(.5,x1-x0-3)),n(Math.max(.5,y1-y0-3)),2,P(cl))}}
 s+=`<g clip-path="url(#mk)">${k}<path d="M260 60C330 130 310 240 210 272H320V60Z" fill="#1a0540" opacity=".38"/></g>`+p('M150 96L158 116L178 124L158 132L150 152L142 132L122 124L142 116Z','#fff');
 // prezent
 s+=g('translate(200 372) rotate(-3)',r(-74,-42,148,112,10,'#25d0c3')+r(-74,-42,148,20,0,'#0b7f77')+r(-15,-42,30,112,0,'#ffd84a')+r(-86,-70,172,38,9,'#4be0d4')+r(-17,-70,34,38,0,'#ffe680')
  +p('M0 -70C-20 -126 -76 -122 -70 -90C-66 -72 -26 -68 0 -70Z','#ffd84a')+p('M0 -70C20 -126 76 -122 70 -90C66 -72 26 -68 0 -70Z','#ffd84a')+p('M-8 -72C-20 -102 -52 -106 -52 -90C-50 -78 -26 -74 -8 -72Z','#f0a81e')+p('M8 -72C20 -102 52 -106 52 -90C50 -78 26 -74 8 -72Z','#f0a81e')+r(-14,-84,28,24,9,'#ffe680')
  +[[-46,-2],[44,6],[-42,44],[48,46]].map(([x,y])=>c(x,y,7,'#fff')).join(''));
 for(let i=0;i<44;i++){const x=R(400),y=R(270,446);if(Math.abs(x-200)<98)continue;s+=g(`translate(${n(x)} ${n(y)}) rotate(${n(R(180))})`,P([0,1])?r(-7,-3.5,14,7,2,P(cl.slice(0,6))):c(0,0,5,P(cl.slice(0,6))))}
 s+=l('M-4 300C30 280 40 330 70 310S96 350 70 372','#25d0c3',9)+l('M404 306C372 290 360 336 336 322S310 360 334 380','#ffd84a',9);
 return s};

I.matura=()=>{let s=`<defs>${lin('a1','#3a1078','#ff6a4d')}${lin('a2','#1d4ed8','#0a1550')}${lin('a3','#7b3ff2','#2a0f7a')}${lin('a4','#ffe14d','#ff7a2e')}</defs>`+r(0,0,400,450,0,'url(#a1)');
 for(let i=0;i<34;i++)s+=c(R(400),R(150),R(1,2.8),'#fff');
 s+=c(286,196,110,'#ff9d5c','opacity=".35"')+c(286,196,82,'url(#a4)');
 // góry o zarysie wykresu
 const f=(q,b)=>{let d='';for(let x=0;x<=400;x+=5)d+=(x?'L':'M')+x+' '+n(q(x));return b?d+'L400 450L0 450Z':d};
 const h0=x=>300-52*Math.exp(-(((x-330)/70)**2))-44*Math.exp(-(((x-40)/80)**2))+8*Math.sin(x/22);
 const h1=x=>366-236*Math.exp(-(((x-156)/74)**2))-96*Math.exp(-(((x-330)/52)**2));
 s+=p(f(h0,1),'url(#a3)')+p(f(h1,1),'url(#a2)');
 s+=p('M156 130C140 130 126 146 114 170L130 164L142 184L156 166L172 186L184 166L198 172C186 146 172 130 156 130Z','#fff');
 for(let i=1;i<9;i++)s+=l(`M0 ${i*50}H400M${i*50-6} 0V450`,'#ffffff',1.2,'opacity=".16"');
 s+=l(f(h1),'#ffe14d',8)+l('M20 392H384M372 382L386 392L372 402M44 428V60M34 74L44 58L54 74','#fff',5);
 // flaga w maksimum, styczna
 s+=l('M156 130V56','#fff',6)+p('M158 56L214 72L158 92Z','#ff3d5e')+l('M92 130H220','#25d0c3',5,'stroke-dasharray="2 12"')+c(156,130,10,'#fff','stroke="#ff3d5e" stroke-width="6"');
 s+=l('M156 146V392','#fff',3.5,'stroke-dasharray="3 11"')+c(330,h1(330),8,'#fff','stroke="#7b3ff2" stroke-width="5"')+c(262,h1(262),8,'#fff','stroke="#25d0c3" stroke-width="5"');
 // ścieżka i drzewa
 for(const[x,k]of[[62,1],[88,.7],[238,.8],[290,1.05],[374,.9]])s+=g(`translate(${x} 392) scale(${k})`,r(-3,-12,6,14,0,'#0a1550')+p('M0 -74L20 -34H10L26 -8H-26L-10 -34H-20Z','#13c08a'));
 return s+r(0,394,400,56,0,'#0a0f38')+l('M20 392H384','#fff',5)+[94,144,194,244,294,344].map(x=>l(`M${x} 386V398`,'#fff',4)).join('')};

I.fiszki=()=>{let s=`<defs>${lin('f1','#ff9ac9','#ff5f8f')}${lin('f2','#1b2a8f','#0d1350')}</defs>`+r(0,0,400,450,0,'url(#f1)');
 s+=c(196,206,190,'#ffc2dc','opacity=".55"');
 // profil
 s+=p('M92 460C98 408 92 384 74 346C48 292 60 214 122 184C190 152 278 180 292 248C294 262 294 272 300 284L322 318C326 326 320 332 308 334C312 344 312 350 306 356C312 362 310 368 304 374C304 398 294 406 270 404C254 403 246 408 244 424L246 460Z','url(#f2)');
 s+=l('M284 356H299','#ff9ac9',4)+l('M262 284C270 278 280 278 286 284','#ff9ac9',5);
 // roślina z kart
 s+=l('M170 330C166 270 176 220 172 128M171 262C140 244 112 214 92 168M172 232C206 214 240 182 262 128M172 180C160 150 146 120 128 74M172 170C184 130 200 96 216 58','#1fbf75',9);
 const k=(x,y,a,f,t,q)=>g(`translate(${x} ${y}) rotate(${a})`,r(-34,-44,72,94,11,'#0d135033')+r(-36,-47,72,94,11,f)+r(-29,-40,58,80,7,'none',`stroke="${q}" stroke-width="2.5" opacity=".5"`)+txt(0,14,40,q,t,'style="font-family:CMU Serif,serif;font-weight:700"'));
 s+=k(78,150,-24,'#ffe14d','π','#0d1350')+k(126,62,-13,'#fff','√2','#e02d5c')+k(216,48,9,'#25d0c3','∑','#0d1350')+k(284,118,24,'#ff7a2e','∫','#fff')+k(176,136,-3,'#6b3fe0','x²','#fff');
 for(const[x,y,a]of[[150,250,-150],[198,218,-30],[196,276,-20],[146,300,-160]])s+=g(`translate(${x} ${y}) rotate(${a})`,p('M0 0C14 -20 36 -18 48 0C36 14 14 14 0 0Z','#7be04a'));
 s+=p('M116 330C130 316 208 316 226 330L210 372H132Z','#ff7a2e')+r(108,320,126,20,8,'#ffb02e');
 for(const[x,y,f]of[[346,214,'#ffe14d'],[36,266,'#fff'],[366,52,'#6b3fe0'],[30,48,'#25d0c3'],[350,400,'#fff']])s+=p(`M${x} ${y-15}L${x+5} ${y-5}L${x+15} ${y}L${x+5} ${y+5}L${x} ${y+15}L${x-5} ${y+5}L${x-15} ${y}L${x-5} ${y-5}Z`,f);
 return s};

// Kółko: parkietaż {6,4} płaszczyzny hiperbolicznej w modelu Poincarégo. Kafelki przechodzą na siebie przez półobroty wokół środków boków,
// a każdy bok jest krzywą symetryczną względem swojego środka, więc wszystkie kafelki są przystające i szczelnie do siebie pasują.
// Koło przechodzi na cały kafelek o zaokrąglonych rogach odwzorowaniem konforemnym (zachowuje kąty): f(z) = z·exp(Σ c_k z^k),
// a współczynniki daje iteracja Theodorsena dla brzegu R(θ) zaokrąglonego prostokąta.
const naKafelek=(W,H,ro)=>{const a=W/2,b=H/2,NN=1024,K=360,PI=Math.PI;
 const R=th=>{const x=Math.abs(Math.cos(th)),y=Math.abs(Math.sin(th)),cx=a-ro,cy=b-ro;let q=Math.min(x>1e-9?a/x:1e9,y>1e-9?b/y:1e9);if(q*x>cx&&q*y>cy){const d=x*cx+y*cy;q=d+Math.sqrt(d*d-(cx*cx+cy*cy-ro*ro))}return q};
 const cs=[...Array(NN).keys()].map(j=>Math.cos(2*PI*j/NN)),sn=[...Array(NN).keys()].map(j=>Math.sin(2*PI*j/NN));let th=cs.map((_,j)=>2*PI*j/NN),A=[],B=[];
 for(let it=0;it<80;it++){const u=th.map(x=>Math.log(R(x)));A=[];B=[];for(let k=0;k<=K;k+=2){let p=0,q=0;for(let j=0;j<NN;j++){const i=j*k%NN;p+=u[j]*cs[i];q+=u[j]*sn[i]}A[k]=p*(k?2:1)/NN;B[k]=q*2/NN}
  th=th.map((o,j)=>{let v=0;for(let k=2;k<=K;k+=2){const i=j*k%NN;v+=A[k]*sn[i]-B[k]*cs[i]}return o*.5+.5*(2*PI*j/NN+v)})}
 return z=>{const z2=[z[0]*z[0]-z[1]*z[1],2*z[0]*z[1]];let x=0,y=0;for(let k=K;k>=0;k-=2){const nx=x*z2[0]-y*z2[1]+A[k],ny=x*z2[1]+y*z2[0]-(k?B[k]:0);x=nx;y=ny}const e=Math.exp(x),c0=e*Math.cos(y),s0=e*Math.sin(y);return[z[0]*c0-z[1]*s0,z[0]*s0+z[1]*c0]}};
const kolo=(W,H,ro)=>{const X=W/2,Y=H/2,fk=naKafelek(W,H,ro),p6=6,q4=4,PI=Math.PI;
 const m=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],ad=(a,b)=>[a[0]+b[0],a[1]+b[1]],cj=a=>[a[0],-a[1]],dz=(a,b)=>{const d=b[0]**2+b[1]**2;return[(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]},e=t=>[Math.cos(t),Math.sin(t)],sk=(a,k)=>[a[0]*k,a[1]*k];
 // izometria z -> (az+b)/(b*z+a*)
 const T=(M,z)=>dz(ad(m(M[0],z),M[1]),ad(m(cj(M[1]),z),cj(M[0]))),Z=(M,N)=>[ad(m(M[0],N[0]),m(M[1],cj(N[1]))),ad(m(M[0],N[1]),m(M[1],cj(N[0])))];
 const rv=Math.sqrt(Math.cos(PI/p6+PI/q4)/Math.cos(PI/p6-PI/q4)),F0=.2,V=k=>sk(e(F0+2*PI*k/p6),rv);
 const c2=rv*Math.cos(PI/p6),h2=rv*Math.sin(PI/p6),D=(c2*c2+h2*h2+1)/(2*c2),ra=Math.sqrt(D*D-1),rm=D-ra;   // rm: odległość środka boku
 const Sr=k=>sk(e(F0+2*PI*(k+.5)/p6),rm),prz=(o,z)=>dz(ad(z,o),ad([1,0],m(cj(o),z)));   // przesunięcie 0 -> o
 const N=k=>{const o=Sr(k),n=1/(1-rm*rm),i=[0,1];return[m(i,[(1+rm*rm)*n,0]),m(i,sk(o,-2*n))]};   // półobrót wokół środka boku
 const bok=(k,g=14)=>{const o=Sr(k),a=prz(sk(o,-1),V(k)),out=[];for(let j=0;j<=g;j++){const t=1-2*j/g,w=ad(sk(a,t),m(a,[0,.62*Math.sin(PI*t)*1]));out.push(prz(o,w))}return out};
 const pro=(k,g=10)=>{const v=V(k),o=[];for(let j=0;j<=g;j++){const s=j/g;o.push(m(sk(v,s),e(.55*Math.sin(PI*s))))}return o};
 const pl=(a,b)=>[...Array(p6).keys()].map(k=>[...pro(k,a),...bok(k,b),...pro((k+1)%p6,a).reverse()]),plat=pl(10,14),gladki=pl(40,70);
 const HUE=[['#ff5a36','#ffb199'],['#ffd23f','#fff0a8'],['#17c3b2','#a5efe6'],['#3d6bff','#b3c6ff'],['#ff5fa2','#ffc4dd'],['#8a4bff','#d5bfff'],['#ff9124','#ffd3a1'],['#6fce3c','#cdf2b2']];
 let kol=[{M:[[1,0],[0,0]],c:[0,0],w:0}],wsz=[...kol];const zn=z=>wsz.find(t=>Math.hypot(t.c[0]-z[0],t.c[1]-z[1])<.0025*(1-z[0]**2-z[1]**2)+1e-6);
 while(kol.length){const nx=[];for(const t of kol)for(let k=0;k<p6;k++){const M=Z(t.M,N(k)),n=1/Math.sqrt(M[0][0]**2+M[0][1]**2-M[1][0]**2-M[1][1]**2);M[0]=sk(M[0],n);M[1]=sk(M[1],n);const z=T(M,[0,0]);if(Math.hypot(...z)>.9935||zn(z))continue;const o={M,c:z,w:t.w+1};wsz.push(o);nx.push(o)}kol=nx}
 // barwy: inna niż u wszystkich kafelków ze wspólnym bokiem albo wierzchołkiem
 const hd=(a,b)=>{const u=prz(sk(a,-1),b);return Math.hypot(...u)};
 const prog=hd(T(wsz[0].M,[0,0]),T(Z(N(0),N(1)),[0,0]))*1.0001,li0=[0,0,0,0,0,0,0,0];
 for(const t of wsz){const z=wsz.filter(o=>o!==t&&o.b!==undefined&&hd(o.c,t.c)<Math.max(prog,.86)).map(o=>o.b),w=[...Array(8).keys()].filter(b=>!z.includes(b)).sort((x,y)=>li0[x]-li0[y]);t.b=w.length?w[0]:0;li0[t.b]++}
 const na=z=>{const w=fk(z);return[X+w[0],Y+w[1]]},pk=z=>{const w=na(z);return n(w[0])+' '+n(w[1])},sc=z=>{const u=fk(z),v=fk([z[0]+1e-4,z[1]]);return Math.hypot(v[0]-u[0],v[1]-u[1])*1e4};
 let s=r(0,0,W,H,0,'#101436');
 for(const t of wsz){const g0=sc(t.c)*(1-t.c[0]**2-t.c[1]**2);(g0>14?gladki:plat).forEach((q,k)=>{s+=p('M'+q.map(z=>pk(T(t.M,z))).join('L')+'Z',HUE[t.b][k%2],g0>14?`stroke="#101436" stroke-width="${n(Math.min(3,g0*.02))}" stroke-linejoin="round"`:'');
   if(g0>26){const o=T(t.M,m(sk(e(F0+2*PI*(k+.5)/p6),.33),e(.42))),q=sc(o)*(1-o[0]**2-o[1]**2)*.027,w=na(o);s+=c(w[0],w[1],q*1.5,'#fff')+c(w[0],w[1],q*.8,'#101436')}})}
 return s};
// dwa kształty: niemal kwadratowy na telefon i listy, wyższy na komputer
I.kolo=()=>kolo(400,392,66);I['kolo-wys']=()=>kolo(400,450,62);

(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:400,height:450},deviceScaleFactor:2});
 const f=x=>fs.readFileSync(x).toString('base64'),v=__dirname+'/../../vendor/fonts/quoz/',NAZ={quiz:'quiz',glosowanie:'glos',pytania:'pyt',test:'test',impostor:'impo',impreza:'impr',matura:'mat',fiszki:'fisz',kolo:'kolo','kolo-wys':'kolo-wys'};
 for(const[id,fn]of Object.entries(I)){if(process.argv[2]&&!id.startsWith(process.argv[2]))continue;const H=id==='kolo'?392:450;await pg.setViewportSize({width:400,height:H});
  await pg.setContent(`<style>@font-face{font-family:RH;src:url(data:font/woff2;base64,${f(v+'red-hat-display.woff2')});font-weight:300 900}body{margin:0}svg{display:block;position:absolute}</style><svg viewBox="0 0 400 ${H}" width="400" height="${H}">${fn()}</svg><svg width="400" height="450" style="mix-blend-mode:soft-light;opacity:.38"><filter id="z"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/><feColorMatrix type="saturate" values="0"/></filter><rect width="400" height="450" filter="url(#z)"/></svg>`);
  await pg.evaluate(()=>document.fonts.ready);
  const png=(await pg.screenshot()).toString('base64');
  const w=await pg.evaluate(async(b)=>{const i=new Image();i.src='data:image/png;base64,'+b;await i.decode();const k=document.createElement('canvas');k.width=i.width;k.height=i.height;k.getContext('2d').drawImage(i,0,0);return k.toDataURL('image/webp',.86)},png);
  fs.writeFileSync(`${__dirname}/../ilu/${NAZ[id]}.webp`,Buffer.from(w.split(',')[1],'base64'))}
 await b.close()})();

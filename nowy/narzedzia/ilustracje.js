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

// znak Q Matury (pierścień prognozy z kreską celu, matura/ikona.svg) w barwach Galerii; promienie tła przechodzą przez wnętrze pierścienia, żeby znak się odznaczał
I.matura=()=>{const N='#101436',PI=Math.PI,X=200,Y=225,K=16,Z=184,W=112,C=['#ff5a36','#ff9124','#ffd23f','#6fce3c','#17c3b2','#3d6bff','#8a4bff','#ff5fa2'],pt=(q,t)=>n(X+q*Math.sin(t))+' '+n(Y-q*Math.cos(t));
 let s=r(0,0,400,450,0,'#2b46d8');for(let i=0;i<32;i+=2)s+=p(`M${X} ${Y}L${pt(420,PI*i/16)}L${pt(420,PI*(i+1)/16)}Z`,'#3d6bff');
 for(let i=0;i<K;i++){const a=2*PI*i/K,b=2*PI*(i+1)/K;s+=p(`M${pt(Z,a)}A${Z} ${Z} 0 0 1 ${pt(Z,b)}L${pt(W,b)}A${W} ${W} 0 0 0 ${pt(W,a)}Z`,i<K*.75?C[(i+1)%8]:'#dbe7ff',`stroke="${N}" stroke-width="3.6" stroke-linejoin="round"`)}
 const t=2*PI*.875,k=`M${pt(200,t)}L${pt(102,t)}`;
 return s+l(k,N,32)+l(k,'#fff',19)};

// Fiszki: słoń z profilu w ozdobnym czapraku, w którym są fiszki. Sylwetka to krzywe Catmulla-Roma przez punkty (trzecia liczba 1 = ostry narożnik).
const krz=(P,zam=true,k=.5)=>{const m=P.length,g=i=>zam?P[(i+m)%m]:P[Math.max(0,Math.min(m-1,i))];let d=`M${n(P[0][0])} ${n(P[0][1])}`;for(let i=0;i<(zam?m:m-1);i++){const a=g(i-1),b=g(i),c=g(i+1),e=g(i+2);const t1=b[2]?[0,0]:[(c[0]-a[0])*k/3*1.0,(c[1]-a[1])*k/3],t2=c[2]?[0,0]:[(e[0]-b[0])*k/3,(e[1]-b[1])*k/3];const L=Math.hypot(c[0]-b[0],c[1]-b[1]),s=v=>{const q=Math.hypot(...v);return q>L*.45?v.map(z=>z*L*.45/q):v};const u=s(t1.map(z=>z*1)),w=s(t2);d+=`C${n(b[0]+u[0])} ${n(b[1]+u[1])} ${n(c[0]-w[0])} ${n(c[1]-w[1])} ${n(c[0])} ${n(c[1])}`}return d+(zam?'Z':'')};
const SL={
 cialo:[[92,178],[104,152],[130,130],[168,114],[212,106],[258,107],[300,115],[334,124],[352,118],[366,98],[384,80],[404,72],[422,76],[434,90],[444,112],[456,136],[466,160],[474,190],[480,226],[483,266],[483,306],[480,344],[477,376],[480,400],[490,416],[506,422],[516,418,1],[520,428],[512,440],[492,442],[472,434],[459,416],[454,390],[453,356],[452,320],[449,286],[443,258],[434,240],[424,236],[416,246],[404,250],[392,242],[384,230],[378,246],[376,270],[378,296],[380,324],[376,356],[370,386],[366,416],[367,442],[374,458],[374,468,1],[314,468,1],[313,452],[317,428],[317,400],[312,372],[304,346],[294,330],[270,333],[236,336],[210,334],[204,346],[200,366],[190,388],[182,408],[180,430],[184,450],[191,460],[190,468,1],[130,468,1],[131,450],[138,430],[138,410],[130,390],[118,366],[104,338],[90,304],[82,266],[82,226]],
 przod2:[[330,300],[388,296],[400,330],[410,362],[414,392],[418,420],[428,444],[438,456],[437,467,1],[384,467,1],[384,448],[380,424],[374,398],[360,372],[344,346]],
 tyl2:[[150,300],[222,306],[226,336],[238,366],[240,392],[236,416],[240,442],[250,456],[249,467,1],[196,467,1],[196,450],[200,428],[196,404],[184,380],[166,350]],
 ucho:[[340,136],[358,122],[380,122],[396,134],[401,154],[397,178],[388,200],[380,222],[372,242],[360,252],[349,244],[338,226],[326,204],[318,178],[322,152]],
 kiel:[[428,226],[444,240],[464,250],[488,252],[510,243],[526,226],[534,206,1],[522,220],[504,232],[486,236],[466,232],[448,220],[438,212]],
 ogon:[[94,176],[80,190],[72,216],[70,250],[68,286],[64,312]],
};
const slon=(cz,tyl,uc,ki,x='')=>g('translate(-9 80) scale(.7)',p(krz(SL.przod2),tyl)+p(krz(SL.tyl2),tyl)+l(krz(SL.ogon,false),cz,7)+p('M62 306Q50 328 60 350Q71 336 68 308Z',cz)+p(krz(SL.cialo),cz)+x+p(krz(SL.ucho),uc[0],`stroke="${uc[1]}" stroke-width="3"`)+p('M411 190Q419 181 430 189Q420 195 411 190Z',uc[2]||uc[1])+l('M407 182Q418 172 432 182',uc[1],2.4)+l('M452 262Q468 268 482 262M453 300Q468 306 482 300M455 338Q467 344 479 338M455 374Q466 380 476 374',uc[1],2.2,'opacity=".6"')+p(krz(SL.kiel),ki));
const gr=(id,L)=>`<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${L.map(([o,f])=>`<stop offset="${o}" stop-color="${f}"/>`).join('')}</linearGradient>`;
I.fiszki=()=>{const Z='#f3c04b',CZ='#b3123e',GR='#1d1450';const hem=x=>322+10*Math.sin((x-120)/200*Math.PI);
 let s=`<defs>${gr('o1',[[0,'#0c3b52'],[1,'#0a6a63']])}${gr('o2',[[0,'#ff7a3d'],[.55,'#ffb545'],[1,'#ffe6a0']])}</defs>`+r(0,0,400,450,0,'url(#o1)');
 // tło: kratownica gwiazd i ostrołuk
 for(let y=0;y<10;y++)for(let x=0;x<9;x++)s+=g(`translate(${x*50+(y&1?25:0)} ${y*50+10})`,p([...Array(16)].map((_,i)=>{const q=i%2?6:13,t=i*Math.PI/8;return(i?'L':'M')+n(q*Math.cos(t))+' '+n(q*Math.sin(t))}).join('')+'Z','none',`stroke="#2fa394" stroke-width="1.4" opacity=".7"`));
 const luk=(m)=>`M${28-m} 420V${206-m*.2}C${28-m} ${118-m} ${128-m*.3} ${96-m} 200 ${40-m*1.3}C${272+m*.3} ${96-m} ${372+m} ${118-m} ${372+m} ${206-m*.2}V420Z`;
 s+=p(luk(9),Z)+p(luk(4),CZ)+p(luk(0),Z)+p(luk(-4),'url(#o2)')+c(200,236,104,'#fff3c4','opacity=".75"');
 // czaprak
 const x0=118,x1=316,kr1=(d,a=x0,b=x1)=>{let t='';for(let x=a;x<=b;x+=6)t+=(t?'L':'M')+x+' '+n(hem(x)-d);return t};
 let t=`<clipPath id="t1"><path d="${krz(SL.cialo)}"/></clipPath><clipPath id="t2"><path d="${kr1(0)}L${x1} 60L${x0} 60Z"/></clipPath><g clip-path="url(#t1)"><g clip-path="url(#t2)">`+r(x0,60,x1-x0,300,0,CZ);
 // drobny ornament pola
 for(let y=0;y<16;y++)for(let x=0;x<16;x++)t+=c(x0+8+x*13+(y&1?6.5:0),110+y*11,1.7,'#f0903f');
 t+=l(kr1(16),GR,32)+l(kr1(0),Z,5)+l(kr1(33),Z,4)+l(kr1(38),'#148f82',5)+l(kr1(43),Z,3)+l(kr1(61),'#e8553a',28)+l(kr1(77),Z,3.4);
 for(let x=x0+11;x<x1;x+=22){const y=hem(x)-16;t+=g(`translate(${x} ${n(y)})`,[0,60,120,180,240,300].map(a=>g(`rotate(${a})`,p('M0 0C-4 -5 -3 -9 0 -11C3 -9 4 -5 0 0Z',Z))).join('')+c(0,0,2.4,CZ))}
 for(let x=x0+8;x<x1;x+=16){const y=hem(x)-49;t+=p(`M${x-8} ${n(y)}C${x-7} ${n(y-12)} ${x-2} ${n(y-14)} ${x} ${n(y-22)}C${x+2} ${n(y-14)} ${x+7} ${n(y-12)} ${x+8} ${n(y)}Z`,'#ffe2a0')+p(`M${x-3.4} ${n(y)}Q${x-2} ${n(y-8)} ${x} ${n(y-12)}Q${x+2} ${n(y-8)} ${x+3.4} ${n(y)}Z`,GR)}
 t+=r(x0,60,8,300,0,Z)+r(x1-8,60,8,300,0,Z)+r(x0+11,60,3,300,0,Z)+r(x1-14,60,3,300,0,Z)+'</g>'+'</g>';
 for(const[x,f]of[[158,'π'],[210,'∑'],[262,'√2']])t+=r(x-22,150,44,82,8,Z)+r(x-19,153,38,76,6,GR)+r(x-16,156,32,70,5,'#fff4dc')+`<text x="${x}" y="200" font-size="26" text-anchor="middle" fill="#2a1650" style="font-family:CMU Serif,serif">${f}</text>`;
 for(let x=x0+6;x<x1;x+=11){const y=hem(x);t+=l(`M${x} ${n(y+2)}V${n(y+11)}`,Z,2)+c(x,y+13,2.6,'#e8553a')}
 // złote nakrycie czoła
 t+=p('M392 78C410 66 430 80 440 104C450 130 462 150 468 176C472 200 470 214 464 226C456 208 446 196 432 184C424 166 408 140 398 118Z',Z,`stroke="${CZ}" stroke-width="3"`);
 for(const[x,y,q]of[[414,92,6],[424,108,5.6],[411,111,5],[433,126,5.4],[419,130,5],[442,146,5.2],[428,149,4.8],[451,166,4.8],[439,168,4.4],[458,186,4.2],[449,186,3.6],[463,204,3.4]])t+=c(x,y,q,'#d98b1f')+c(x-1,y-1,q*.62,'#fff0b0');
 // obręcze na nogach
 let k='';for(const[a,b,y]of[[139,182,410],[317,366,412]])k+=r(a-2,y,b-a+4,5,2,Z)+r(a-2,y+8,b-a+4,5,2,Z);
 s+=slon('#2b2358','#181236',['#352b6b','#8d7cc4','#fff0c4'],'#fff8e6',t+k);
 return s+p('M0 405H400V450H0Z',GR)+r(0,405,400,5,0,Z)+[...Array(17)].map((_,i)=>p(`M${i*25-12} 427L${i*25} 418L${i*25+12} 427L${i*25} 436Z`,i%2?'#148f82':'#e8553a')).join('')};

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
  await pg.setContent(`<style>@font-face{font-family:CMU Serif;src:url(data:font/woff2;base64,${f(v+'../cmu-serif/cmu-serif-500-roman.woff2')})}@font-face{font-family:RH;src:url(data:font/woff2;base64,${f(v+'red-hat-display.woff2')});font-weight:300 900}body{margin:0}svg{display:block;position:absolute}</style><svg viewBox="0 0 400 ${H}" width="400" height="${H}">${fn()}</svg><svg width="400" height="450" style="mix-blend-mode:soft-light;opacity:.38"><filter id="z"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/><feColorMatrix type="saturate" values="0"/></filter><rect width="400" height="450" filter="url(#z)"/></svg>`);
  await pg.evaluate(()=>document.fonts.ready);
  const png=(await pg.screenshot()).toString('base64');
  const w=await pg.evaluate(async(b)=>{const i=new Image();i.src='data:image/png;base64,'+b;await i.decode();const k=document.createElement('canvas');k.width=i.width;k.height=i.height;k.getContext('2d').drawImage(i,0,0);return k.toDataURL('image/webp',.86)},png);
  fs.writeFileSync(`${__dirname}/../ilu/${NAZ[id]}.webp`,Buffer.from(w.split(',')[1],'base64'))}
 await b.close()})();

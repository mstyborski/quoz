// Rysunki kart Impostora w stylu Galerii (prośba właściciela, 2026-12-28): ławica na karcie z hasłem, przebrana ryba na karcie impostora.
// Układ i barwy obu odkrytych kart są celowo niemal takie same, żeby z boku nie było widać roli.
// Uruchomienie: NODE_PATH=$(npm root -g) node impo/narzedzia/karty.js; po zmianie podnieś ?v= w impo/index.html
const fs=require('fs'),{chromium}=require('playwright');
let seed=7;const R=(a=1,b)=>{seed=(seed*16807)%2147483647;const u=seed/2147483647;return b===undefined?u*a:a+u*(b-a)};
const n=v=>(+v).toFixed(1);
const c=(x,y,r,f,e='')=>`<circle cx="${n(x)}" cy="${n(y)}" r="${n(r)}" fill="${f}" ${e}/>`;
const p=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const l=(d,s,w,e='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const r=(x,y,w,h,q,f,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${f}" ${e}/>`;
const g=(t,s)=>`<g transform="${t}">${s}</g>`;
const fi=(x,y,k,a,b,d,ex='')=>g(`translate(${x} ${y}) scale(${k})`,p('M44 0L92 -34C84 -12 84 12 92 34Z',b)+p('M-10 -34C6 -62 34 -52 40 -22ZM0 34C8 54 28 50 32 24Z',b)+p('M-70 4C-54 -46 22 -52 58 0C22 52 -50 46 -70 4Z',a)+l('M-8 -36C4 -12 4 14 -8 38M18 -30C27 -10 27 12 18 31',d,8)+c(-40,-8,12,'#fff')+c(-43,-8,6,'#0b0c16')+l('M-60 16C-52 20 -46 20 -40 16','#0b0c16',4)+ex);
const O=['#ff7a2e','#e0301e','#ffd84a'],F=['#7b3ff2','#3f14a8','#ff8cc6'],MAS=c(-46,-10,19,'#fff','stroke="#0b0c16" stroke-width="6"')+c(-10,-12,19,'#fff','stroke="#0b0c16" stroke-width="6"')+l('M9 -14L34 -22','#0b0c16',5)+c(-50,-8,7,'#0b0c16')+c(-14,-10,7,'#0b0c16')+l('M-62 -36L-38 -34M-22 -36L0 -40','#0b0c16',7)+p('M-34 -4C-24 -2 -22 12 -34 14C-44 14 -44 -2 -34 -4Z','#ff9d7a')+p('M-34 14C-46 10 -58 16 -66 26C-52 32 -40 28 -34 22C-28 28 -14 32 -2 24C-10 14 -24 10 -34 14Z','#0b0c16');
const bab=m=>{let s='';for(let i=0;i<m;i++)s+=c(R(12,388),R(12,150),R(3,8),'none','stroke="#c9fff6" stroke-width="3"');return s};
const law=(sr)=>bab(9)+[[58,44,.5],[338,40,.52],[52,118,.56],[346,116,.54]].map(([x,y,k])=>fi(x,y,k,...O)).join('')+sr;
const K={lawica:[400,164,()=>law(fi(198,84,1.02,...O))],przebrany:[400,164,()=>law(fi(198,84,1.02,...F,MAS))],
 dno:[400,96,()=>[[24,86,'#7be04a'],[48,56,'#1f9e4d'],[374,90,'#7be04a'],[348,60,'#1f9e4d']].map(([x,h,f])=>l(`M${x} 100C${x-18} ${100-h*.35} ${x+18} ${100-h*.6} ${x} ${104-h}`,f,11)).join('')+l('M282 80V44M282 62L266 48V38M282 56L300 44V34','#ffd84a',10)+p('M0 100V70C50 54 90 84 150 74S280 60 400 76V100Z','#ff5a7d')+p('M0 100V88C80 78 160 98 240 90S360 84 400 92V100Z','#8b1e6b')],
 maska:[400,150,()=>fi(200,78,1.12,...F,MAS)+c(60,44,7,'none','stroke="#c9fff6" stroke-width="3"')+c(84,98,5,'none','stroke="#c9fff6" stroke-width="3"')+c(340,96,8,'none','stroke="#c9fff6" stroke-width="3"')+c(318,38,5,'none','stroke="#c9fff6" stroke-width="3"')],
 luska:[80,80,()=>{let s=r(0,0,80,80,0,'#0a7f93');for(let y=4;y>=-1;y--)for(let x=-1;x<4;x++){const X=x*40+(y&1?20:0),Y=y*20;s+=c(X,Y,20,(y&1)?'#0c94a4':'#0fa9b0','stroke="#076a80" stroke-width="2.5"')}return s}]};
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:400,height:200},deviceScaleFactor:2});
 for(const[id,[w,h,q]]of Object.entries(K)){await pg.setViewportSize({width:w,height:h});await pg.setContent(`<style>body{margin:0}svg{display:block}</style><svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}">${q()}</svg>`);
  const png=(await pg.screenshot({omitBackground:true})).toString('base64');
  const u=await pg.evaluate(async t=>{const i=new Image();i.src='data:image/png;base64,'+t;await i.decode();const k=document.createElement('canvas');k.width=i.width;k.height=i.height;k.getContext('2d').drawImage(i,0,0);return k.toDataURL('image/webp',.9)},png);
  fs.writeFileSync(`${__dirname}/../karty/${id}.webp`,Buffer.from(u.split(',')[1],'base64'))}
 await b.close()})();

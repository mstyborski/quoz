// Wspólne narzędzia rysunków modułów (ilustracje-japonia.js, ilustracje-plaza.js): krótkie zapisy SVG, mozaika z odłamków i zapis do webp.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
let seed=11;const R=(a,b)=>{seed=(seed*16807)%2147483647;return a+(b-a)*seed/2147483647},ziarno=v=>{seed=v};
const n=v=>(+v).toFixed(1),PI=Math.PI;
const c=(x,y,q,f,e='')=>`<circle cx="${n(x)}" cy="${n(y)}" r="${n(q)}" fill="${f}" ${e}/>`;
const p=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const l=(d,s,w,e='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const r=(x,y,w,h,q,f,e='')=>`<rect x="${n(x)}" y="${n(y)}" width="${n(w)}" height="${n(h)}" rx="${q}" fill="${f}" ${e}/>`;
const g=(t,s,e='')=>`<g transform="${t}" ${e}>${s}</g>`;
const gr=(id,L,x2=0,y2=1)=>`<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${L.map(([o,f,a])=>`<stop offset="${o}" stop-color="${f}"${a===undefined?'':` stop-opacity="${a}"`}/>`).join('')}</linearGradient>`;
const txt=(x,y,s,f,t,e='')=>`<text x="${x}" y="${y}" font-size="${s}" fill="${f}" text-anchor="middle" style="font-family:CMU" ${e}>${t}</text>`;
const tlo=(L,id='t')=>`<defs>${gr(id,L)}</defs>`+r(0,0,400,450,0,`url(#${id})`);

// mozaika: komórki Woronoja w prostokącie [x,y,w,h], każda odsunięta od sąsiadów o połowę fugi; barwa(x,y) zwraca kolor albo null (brak odłamka)
const mozaika=([x0,y0,w,h],odst,barwa,fuga=2.2,odl=v=>v)=>{const P=[];let brak=0;while(brak<400){const a=R(x0-odst,x0+w+odst),b=R(y0-odst,y0+h+odst),q=odl(odst,a,b);if(P.every(u=>Math.hypot(u[0]-a,u[1]-b)>q)){P.push([a,b]);brak=0}else brak++}
 let s='';for(const u of P){const f=barwa(u[0],u[1]);if(!f)continue;let W=[[-60,-60],[60,-60],[60,60],[-60,60]].map(([a,b])=>[u[0]+a,u[1]+b]);
  for(const v of P){if(v===u||Math.hypot(u[0]-v[0],u[1]-v[1])>odst*5)continue;const D=Math.hypot(v[0]-u[0],v[1]-u[1]),a=(v[0]-u[0])/D,b=(v[1]-u[1])/D,k=a*(u[0]+v[0])/2+b*(u[1]+v[1])/2-fuga/2,N=[];
   for(let i=0;i<W.length;i++){const A=W[i],B=W[(i+1)%W.length],da=a*A[0]+b*A[1]-k,db=a*B[0]+b*B[1]-k;if(da<=0)N.push(A);if(da*db<0){const t=da/(da-db);N.push([A[0]+t*(B[0]-A[0]),A[1]+t*(B[1]-A[1])])}}W=N;if(!W.length)break}
  if(W.length>2)s+=`<path d="M${W.map(q=>q.map(n).join(' ')).join('L')}Z" fill="${f}" stroke="${f}" stroke-width=".8" stroke-linejoin="round"/>`}
 return s};

// zapis: faktury to nakładki mieszane z rysunkiem [baseFrequency, siła, ziarno]
const rysuj=async(zad,faktury,{jak=.84,nasyc=1}={})=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:400,height:450},deviceScaleFactor:2});
 const f=fs.readFileSync(path.join(__dirname,'../../vendor/fonts/cmu-serif/cmu-serif-700-roman.woff2')).toString('base64');
 for(const[plik,fn]of zad){ziarno(11);await pg.setContent(`<style>@font-face{font-family:CMU;src:url(data:font/woff2;base64,${f})}body{margin:0;filter:saturate(${nasyc})}svg{display:block;position:absolute}</style><svg viewBox="0 0 400 450" width="400" height="450">${fn()}</svg>`+faktury.map(([q,o,k],i)=>`<svg width="400" height="450" style="mix-blend-mode:soft-light;opacity:${o}"><filter id="z${i}"><feTurbulence type="fractalNoise" baseFrequency="${q}" numOctaves="3"${k?` seed="${k}"`:''}/><feColorMatrix type="saturate" values="0"/></filter><rect width="400" height="450" filter="url(#z${i})"/></svg>`).join(''));
  await pg.evaluate(()=>document.fonts.ready);const png=(await pg.screenshot()).toString('base64');
  const w=await pg.evaluate(async([b,q])=>{const i=new Image();i.src='data:image/png;base64,'+b;await i.decode();const k=document.createElement('canvas');k.width=i.width;k.height=i.height;k.getContext('2d').drawImage(i,0,0);return k.toDataURL('image/webp',q)},[png,jak]);
  fs.writeFileSync(plik,Buffer.from(w.split(',')[1],'base64'))}
 await b.close()};
module.exports={R,ziarno,n,PI,c,p,l,r,g,gr,txt,tlo,mozaika,rysuj,chromium,fs};

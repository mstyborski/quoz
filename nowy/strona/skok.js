// Ruch kropki w znaku „Gość”: piłeczka odbija się coraz niżej i miękko wpasowuje się w krąg.
//
// skok(el,dx,dy,h,ms,o)  kropka przylatuje z (dx,dy) względem celu, wznosi się h nad cel, dwa razy lekko się odbija
//                        i siada na miejscu; ms – czas pierwszego lotu. Te same argumenty co w pierwszej wersji pliku.
// spadek(el,o)           sam symbol: kropka spada z prawej, odbija się obok kręgu i wskakuje na miejsce.
// poLiterach(svg)        napis QUOZ (plik napis-*.svg wstawiony w stronę): kropka odbija się jednakowo po Z, O i U, uderza
//                        w krąg Q, wraca do lewego boku U, spada na ziemię, wytraca energię i miękko osiada.
//
// el jest już w miejscu docelowym; odległości w px, a dla <circle> w jednostkach rysunku. o.krag – element, który lekko
// ugina się pod kropką. Zwracana obietnica spełnia się, gdy kropka jest już na miejscu (miękkie dosiadanie trwa jeszcze
// około 0,6 s) albo gdy ruch przerwano. Przy ograniczeniu animacji w systemie kropka od razu jest na miejscu.
const bezRuchu=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
const promien=el=>el.r?el.r.baseVal.value:el.offsetWidth/2;
// s – start {x,y}, d – kolejne miejsca odbić {x,y,h: wysokość lotu nad wyższym z dwóch punktów,e: uginany element,
// pch: [x,y] przesunięcie tego elementu, b: odbicie od pionowej ścianki po drodze {x,y,e,pch}}, g – ciążenie
function odbicia(el,s,d,g,o={}){
 if(bezRuchu())return Promise.resolve();
 const r=promien(el),K=[],U=[];let t=0,p=s;
 const k=(x,y,sx,sy,op=1)=>K.push({t,x,y,sx,sy,op});
 d.forEach((c,i)=>{const w=Math.min(p.y,c.y)-c.h,a=Math.sqrt(2*(p.y-w)/g),b=Math.sqrt(2*(c.y-w)/g),T=a+b,t0=t;
  // ścianka odwraca tylko ruch w poziomie, spadanie trwa dalej; B – chwila dotknięcia, BQ – ugięcie, BN – połowa kontaktu
  const B=c.b&&a+Math.sqrt(2*(c.b.y-w)/g),BQ=.16,BN=.02,N=c.b?36:14;if(c.b)U.push([t0+B-BN,BQ,c.b.e,c.b.pch]);
  for(let j=i?1:0;j<=N;j++){const u=T*j/N;t=t0+u;const v=Math.abs(u-a)/Math.max(a,b),z=1+.04*v*v; // w szybkim locie lekko się wydłuża
   const f=B?Math.max(0,Math.cos(Math.PI/2*(u-B)/BN))*(Math.abs(u-B)<BN):0,
    x=!B?p.x+(c.x-p.x)*j/N:u<B?p.x+(c.b.x-p.x)*u/B:c.b.x+(c.x-c.b.x)*(u-B)/(T-B);
   k(x+r*BQ*f*.5,w+g*(u-a)**2/2,(1-BQ*f)/z,z*(1+BQ*.6*f),i||o.widoczna?1:Math.min(1,j/4))}
  // odbicie jak na sprężynie: kropka wchodzi w ugięcie z prędkością, z jaką spadła, więc nie zatrzymuje się na podłożu;
  // czas kontaktu wynika z ugięcia i prędkości (około 0,03 s)
  const V=Math.sqrt(2*g*(c.y-w)),q=Math.min(.2,V*.036/(Math.PI*r)),n=Math.PI*r*q/V;U.push([t,q,c.e,c.pch]);
  if(i<d.length-1)for(let j=1,t1=t;j<=6;j++){const f=Math.sin(Math.PI*j/6),e=.04*Math.abs(Math.cos(Math.PI*j/6));t=t1+n*j/6;k(c.x,c.y+r*q*f,1+q*.7*f-e,1-q*f+e)}
  p=c});
 const koniec=t,q=U[U.length-1][1]+.05,D=.62;
 for(let j=1;j<=16;j++){const u=D*j/16,f=j==16?0:q*Math.exp(-6.5*u)*Math.sin(15*u)*1.5;t=koniec+u;k(p.x,p.y+r*f,1+f*.8,1-f)}
 if(el.r){el.style.transformBox='fill-box';el.style.transformOrigin='center'}
 const A=el.animate(K.map(f=>({offset:Math.min(1,f.t/t),opacity:f.op,transform:`translate(${f.x}px,${f.y}px) scale(${f.sx},${f.sy})`})),{duration:t*1000});
 for(const[c,f,e,h]of U){if(!e)continue;if(e.ownerSVGElement){e.style.transformBox='fill-box';e.style.transformOrigin='50% 100%'}
  if(h){e.animate([{transform:'none'},{transform:`translate(${h[0]}px,${h[1]}px)`,offset:.16},{transform:`translate(${-h[0]*.3}px,${-h[1]*.3}px)`,offset:.55},{transform:'none'}],{duration:340,delay:c*1000,easing:'ease-in-out'});continue}
  const m=f*.16;e.animate([{transform:'none'},{transform:`scale(${1+m},${1-m*1.6})`,offset:.14},{transform:`scale(${1-m*.4},${1+m*.5})`,offset:.6},{transform:'none'}],{duration:300,delay:c*1000,easing:'ease-in-out'})}
 return Promise.race([new Promise(z=>setTimeout(z,koniec*1000)),A.finished.catch(()=>{})]);
}
function skok(el,dx,dy,h,ms=620,o={}){
 const r=promien(el),y=Math.min(-h,dy-1),g=2*((Math.sqrt(dy-y)+Math.sqrt(-y))/(ms/1000))**2,e=o.krag;
 return odbicia(el,{x:dx,y:dy},[{x:0,y:0,h:Math.min(dy,0)-y,e},{x:0,y:0,h:r*1.05,e},{x:0,y:0,h:r*.32,e}],g,{widoczna:1});
}
function spadek(el,o={}){const r=promien(el),e=o.krag;
 return odbicia(el,{x:r*3.3,y:-r*6},[{x:r*2.5,y:0,h:0},{x:0,y:0,h:r*2.3,e},{x:0,y:0,h:r*.8,e},{x:0,y:0,h:r*.22,e}],r*72);
}
function poLiterach(svg){
 const c=svg.querySelector('circle'),q=svg.querySelector('path'),r=promien(c),x=+c.getAttribute('cx'),y=+c.getAttribute('cy');
 // litery mają atrybut transform, więc uginana jest grupa wokół nich; U ugina się dwa razy, raz pod każdym ramieniem
 const[u,l,z]=[...svg.querySelectorAll('path[transform]')].map(p=>{if(p.parentNode.dataset.l)return p.parentNode;const G=document.createElementNS('http://www.w3.org/2000/svg','g');G.dataset.l=1;p.replaceWith(G);G.append(p);return G});
 svg.style.overflow='visible';const na=(X,w)=>({x:X-x,y:w-r-y});
 // jedno ciążenie i stała strata: na literach każde odbicie ma 0,885 poprzedniej wysokości, więc odległości też maleją
 // (50,5, 47,5 i 45,5 jednostki); miękka ziemia oddaje około 0,3 wysokości
 const T=(X,Y)=>({x:X-x,y:Y-y}),H=r*1.5,e=.885;
 return odbicia(c,T(216,-.6-H/e),[{...na(190.5,7.9),h:0,e:z},{...T(140,-.15),h:H,e:l},{...na(92.5,7.9),h:H*e,e:u},
  {...T(47,3.6),h:H*e*e,e:q,pch:[-1.1,.9]}, // prawy górny łuk kręgu
  {x:1.6,y:0,h:r*.8,b:{...T(54.1,19),e:u,pch:[1.2,0]},e:q}, // powrót, lewy bok U i spadek na ziemię
  {x:.4,y:0,h:r*1.5,e:q},{x:0,y:0,h:r*.45,e:q},{x:0,y:0,h:r*.13,e:q}],r*92);
}

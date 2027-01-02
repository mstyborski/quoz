// Q Matura: gra „Gdzie spadnie?” do działu „Funkcja kwadratowa” (propozycja z 2027-01-02, zasady w CLAUDE.md).
// Cztery kroki: trzy rundy na wyczucie, prawo (stała druga różnica), rewanż i wzór, zadanie maturalne.
// Otwiera ją index.html w ramce (gra()); strona dostaje wiadomości {gra:'spadnie', e:'koniec' | 'zadania' | 'zamknij'}. Nic nie trafia na serwer.
// Rachunki (LOT) działają też w Node: node tests/gra_spadnie_test.js
'use strict';
const LOT={
 // trzy pierwsze wysokości w metrach i numer zdjęcia, na którym piłka dotyka ziemi
 RUNDY:[{h:[0,6,10],cel:7},{h:[40,45,48],cel:10},{h:[42,48,50],cel:7},{h:[0,8,14],cel:9},{h:[16,21,24],cel:8},{h:[14,24,30],cel:7},{h:[0,39,76],cel:40}],
 ZAD:{h:[7,12,15],odp:[15,16,17,18],ok:1},
 wzor(h){const a=(h[2]-2*h[1]+h[0])/2;return{a,b:h[1]-h[0]-a,c:h[0]}},
 wys(h,n){const w=LOT.wzor(h);return w.c+w.b*n+w.a*n*n},
 szczyt(h){const w=LOT.wzor(h);return LOT.wys(h,Math.max(0,-w.b/(2*w.a)))},
 // tor w metrach [x, y] przy starcie vx, vy (m/s); k: opór powietrza proporcjonalny do kwadratu prędkości (1/m), 0 = bez oporu
 // piłka nożna: 0,43 kg, promień 0,11 m, współczynnik oporu 0,25, powietrze 1,2 kg/m³, stąd k ≈ 0,0133
 START:[10,15.5],OPOR:.5*1.2*.25*Math.PI*.11**2/.43,
 tor(vx,vy,k){const dt=.002,p=[[0,0]];let x=0,y=0;for(;;){const s=k*Math.hypot(vx,vy),ax=-s*vx,ay=-9.81-s*vy;x+=vx*dt+ax*dt*dt/2;y+=vy*dt+ay*dt*dt/2;vx+=ax*dt;vy+=ay*dt;if(y<0)return p;p.push([x,y])}}};
if(typeof module!=='undefined')module.exports=LOT;else{
const $=i=>document.getElementById(i),RAMKA=(()=>{try{return window.parent!==window&&!!parent.document}catch(e){return false}})(),ZADN=RAMKA&&/[?&]zad=1/.test(location.search),powiedz=e=>{if(RAMKA)parent.postMessage({gra:'spadnie',e},location.origin)};
let cicho=matchMedia('(prefers-reduced-motion:reduce)').matches,FF='sans-serif';
// skórka ucznia i „Spokojny widok” ze strony, która otworzyła ramkę
try{if(RAMKA){const d=parent.document,cs=parent.getComputedStyle(d.documentElement),r=document.documentElement.style;['--bg','--card','--ink','--mut','--acc','--acc2','--line','--ok','--okb','--no','--nob'].forEach(v=>{const x=cs.getPropertyValue(v).trim();if(x)r.setProperty(v,x)});if(d.body.classList.contains('calm'))cicho=true}}catch(e){}
{const x=document.createElement('canvas').getContext('2d');x.fillStyle=getComputedStyle(document.documentElement).getPropertyValue('--acc').trim();const k=x.fillStyle,l=[1,3,5].map(i=>parseInt(k.substr(i,2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4),L=.2126*l[0]+.7152*l[1]+.0722*l[2];if(L>.25)document.documentElement.style.setProperty('--na','#12202f');FF=getComputedStyle(document.body).fontFamily}
const tex=(s,d)=>katex.renderToString(s,{throwOnError:false,displayMode:!!d}),mat=s=>s.replace(/\$([^$]+)\$/g,(_,x)=>tex(x));
const ile=x=>(Math.round(x*100)/100).toLocaleString('pl-PL'),znak=x=>x>0?'+'+x:x<0?'−'+-x:'0';

// ---------- rysunek (układ 360 × 400) ----------
const G='#12102b',K={nb:'#2d4fd0',mo:'#0f8f7e',mi:'#8fd8c4',zo:'#ffce54',po:'#f68b2c',cz:'#e8432a',ro:'#f7b8c8',li:'#c9b3f2'},Y0=336;
const kolo=(c,x,y,r,f)=>{c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=f;c.fill()};
function pilka(c,x,y,r){kolo(c,x,y,r,'#fff');c.save();c.beginPath();c.arc(x,y,r,0,7);c.clip();c.fillStyle=K.cz;c.beginPath();c.ellipse(x,y,r*.42,r,0,0,7);c.fill();c.restore();c.beginPath();c.arc(x,y,r,0,7);c.lineWidth=2.5;c.strokeStyle=G;c.stroke()}
function tlo(c){c.fillStyle=K.nb;c.fillRect(0,0,360,400);for(const[r,f]of[[150,'#4a5fdc'],[112,K.li],[78,K.ro],[46,K.zo]])kolo(c,266,302,r,f);
 const g=(a,b,f,p)=>{c.beginPath();c.moveTo(0,400);for(let x=0;x<=360;x+=4)c.lineTo(x,Y0-a-b*Math.sin(x/360*7+p));c.lineTo(360,400);c.fillStyle=f;c.fill();c.lineWidth=3;c.strokeStyle=G;c.stroke()};
 g(38,15,K.mo,.6);g(16,8,K.mi,3.4);c.fillStyle=K.po;c.fillRect(0,Y0,360,64);c.fillStyle=G;c.fillRect(0,Y0-1.5,360,3)}
// trafienie odróżnia znak ✓ albo ✕ na chorągiewce, nie sama barwa
function flaga(c,x,traf){c.fillStyle=G;c.fillRect(x-2,Y0-54,4,54);c.beginPath();c.rect(x+1,Y0-54,30,24);c.fillStyle=traf==null?K.zo:traf?K.mi:'#fff';c.fill();c.lineWidth=2.5;c.strokeStyle=G;c.stroke();
 if(traf!=null){const a=x+16,b=Y0-42;c.beginPath();if(traf){c.moveTo(a-7,b);c.lineTo(a-2,b+5);c.lineTo(a+7,b-6)}else{c.moveTo(a-5,b-5);c.lineTo(a+5,b+5);c.moveTo(a+5,b-5);c.lineTo(a-5,b+5)}c.lineWidth=3.5;c.stroke()}}
function etyk(c,t,x,y){c.font='700 15px '+FF;const w=c.measureText(t).width+14;c.beginPath();c.moveTo(x-w/2+11,y);c.lineTo(x+w/2-11,y);c.lineWidth=23;c.lineCap='round';c.strokeStyle=G;c.stroke();c.lineCap='butt';c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';c.fillText(t,x,y)}
const duzo=q=>q.cel>20,uklad=q=>{const N=duzo(q)?46:11,mx=LOT.szczyt(q.h);return{N,X:n=>22+n*316/N,Y:v=>Y0-8-v*236/mx}};
// st.t: do którego zdjęcia doleciała piłka, st.traf: wynik
function scena(c,q,g,st){const u=uklad(q),D=duzo(q),lot=st.t!=null,T=lot?st.t:2,W=n=>u.Y(Math.max(0,LOT.wys(q.h,n)));tlo(c);
 if(q.h[0]>0){const y=u.Y(q.h[0])+9;c.fillStyle=K.cz;c.fillRect(0,y,36,Y0-y);c.lineWidth=3;c.strokeStyle=G;c.strokeRect(-4,y,40,Y0-y);c.fillStyle=G;for(let k=y+18;k<Y0-10;k+=24){c.fillRect(8,k,6,9);c.fillRect(21,k,6,9)}}
 c.textAlign='center';c.textBaseline='middle';c.fillStyle=G;c.font='700 14px '+FF;for(let n=0;n<=u.N;n++){const d=!D||n%10===0;c.fillRect(u.X(n)-1,Y0,2,d?7:4);if(d)c.fillText(n,u.X(n),Y0+18)}
 c.font='600 13px '+FF;c.fillText('numer zdjęcia',180,Y0+44);
 if(lot){c.beginPath();for(let n=0;n<=T+1e-6;n+=q.cel/200)c.lineTo(u.X(n),W(n));c.lineWidth=3;c.strokeStyle='#fff';c.setLineDash([1,8]);c.lineCap='round';c.stroke();c.setLineDash([]);c.lineCap='butt'}
 for(let n=0;n<=Math.floor(T+1e-9);n++){const x=u.X(n),y=W(n);if(n<3&&!D&&q.h[n]>0){c.fillStyle=G;c.fillRect(x-1,y+10,2,Y0-y-10)}if(!D||n<3||n%5===0)pilka(c,x,y,D?5:n<3?11:8)}
 if(lot)pilka(c,u.X(T),W(T),D?8:11);
 if(D)q.h.forEach((v,n)=>etyk(c,`zdjęcie ${n}: ${v} m`,286,40+n*27));else{let p=1e3;q.h.forEach((v,n)=>{p=Math.min(u.Y(v)-24,p-26);etyk(c,v+' m',u.X(n)+(n?0:4),p)})}
 flaga(c,u.X(g),st.traf)}

// ---------- przebieg ----------
let nr=0,g=5,st={},bl=[],anim=0,krokT=0,cel=false,dalej=null,drugi=null;const cv=$('c'),q=()=>LOT.RUNDY[nr];
function rys(){const d=Math.min(3,devicePixelRatio||1),w=cv.clientWidth;if(!w)return;cv.width=w*d;cv.height=cv.clientHeight*d;const c=cv.getContext('2d');c.setTransform(w*d/360,0,0,w*d/360,0,0);scena(c,q(),g,st)}
function rozmiar(){const p=$('pole'),s=Math.max(.3,Math.min((p.clientWidth-24)/360,p.clientHeight/400));cv.style.width=360*s+'px';cv.style.height=400*s+'px';rys()}
// jeden widok: tytuł, tekst, przycisk główny [napis, działanie], drugi przycisk, panel zamiast rysunku, odpowiedzi
function widok(t,txt,o){$('tyt').textContent=t;$('runda').textContent=o.runda||'';$('txt').innerHTML=txt;cel=!!o.ster;$('ster').hidden=!o.ster;
 const p=(id,x)=>{const b=$(id);b.hidden=!x;b.disabled=false;if(x)b.textContent=x[0];return x&&x[1]};dalej=p('ok',o.ok);drugi=p('dr',o.dr);
 $('panel').hidden=!o.panel;if(o.panel){$('panel').innerHTML=mat(o.panel);$('panel').scrollTop=0}
 $('odp').hidden=!o.odp;$('odp').innerHTML=(o.odp||[]).map((x,i)=>`<button class="sec" data-i="${i}">${x}</button>`).join('');rozmiar()}
function zmien(v){if(!cel)return;const r=$('r');g=Math.min(+r.max,Math.max(+r.min,Math.round(v/+r.step)*+r.step));r.value=g;r.setAttribute('aria-valuetext','zdjęcie '+ile(g));rys()}
$('r').oninput=e=>zmien(+e.target.value);$('mn').onclick=()=>zmien(g-+$('r').step);$('pl').onclick=()=>zmien(g+ +$('r').step);
const palec=e=>{const b=cv.getBoundingClientRect();zmien(((e.clientX-b.left)/b.width*360-22)*uklad(q()).N/316)};
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);palec(e)};cv.onpointermove=e=>{if(e.buttons)palec(e)};
$('ok').onclick=()=>dalej&&dalej();$('dr').onclick=()=>drugi&&drugi();let odpF=null;$('odp').onclick=e=>{const b=e.target.closest('button');if(b&&!b.disabled)odpF(+b.dataset.i,b)};

const WZOR='<h2>Od różnic do wzoru</h2><p>Zmiany to +39 i +37, więc druga różnica jest równa −2. Szukamy wzoru</p><p class="wz">$f(n)=an^2+bn+c.$</p><p>Współczynnik $a$ to połowa drugiej różnicy, czyli $a=-1$.</p><p>Na zdjęciu 0 piłka jest na ziemi, więc $c=0$.</p><p>Na zdjęciu 1 jest na wysokości 39 m, więc $-1+b=39$, a stąd $b=40$.</p><p class="wz">$f(n)=-n^2+40n=n(40-n)$</p><p>Dla jakiego $n$ większego od zera ta wartość jest równa 0?</p>';
function runda(n){nr=n;st={};const D=duzo(q()),r=$('r'),h=q().h;r.min=3;r.max=D?46:11;r.step=D?1:.25;g=D?20:4.5;r.value=g;
 const t=n===0?'Piłkę sfotografowano trzy razy, w równych odstępach czasu. Na którym zdjęciu dotknie ziemi? Przesuń chorągiewkę.':n===1?'Teraz piłka leci z dachu wieży. Gdzie spadnie?':n===2?'Ostatnia próba na wyczucie. Gdzie spadnie?'
  :n<6?`Wysokość zmienia się o ${znak(h[1]-h[0])}, ${znak(h[2]-h[1])}, … Dopisz kolejne zmiany i sprawdź, na którym zdjęciu wysokość spadnie do zera.`:'Zdjęcia robiono teraz bardzo często, więc dopisywanie zmian potrwałoby długo. Tu przydaje się wzór.';
 const o={ster:1,ok:['Sprawdź',lec],runda:n<6?`${n%3+1} z 3`:''},T=n<3?'Na wyczucie':n<6?'Rewanż':'Dużo zdjęć';
 if(D){const zw=()=>widok(T,t,{...o,dr:['Jak zapisać to wzorem?',()=>widok(T,t,{...o,ster:0,ok:['Wróć do piłki',zw],panel:WZOR})]});zw()}else widok(T,t,o);zmien(g)}
function lec(){cel=false;$('ok').disabled=$('mn').disabled=$('pl').disabled=$('r').disabled=true;$('dr').hidden=true;const c=q().cel,t0=performance.now(),ms=cicho?1:2200;
 const kl=t=>{const k=Math.min(1,Math.max(0,(t-t0)/ms));st={t:2+k*(c-2)};if(k<1){rys();anim=requestAnimationFrame(kl)}else upadek()};cancelAnimationFrame(anim);anim=requestAnimationFrame(kl)}
function upadek(){const n=nr,c=q().cel,e=Math.abs(g-c);bl[n]=e;st={t:c,traf:e===0};$('mn').disabled=$('pl').disabled=$('r').disabled=false;if(window.qHaptic)qHaptic(e?'no':'ok');
 const b=`Piłka dotknęła ziemi na zdjęciu ${c}.`,lista=n>=3&&n<6&&e?` Kolejne wysokości: ${Array.from({length:c+1},(_,i)=>LOT.wys(q().h,i)).join(', ')}.`:'';
 widok($('tyt').textContent,(e?`${b} Chorągiewka stoi przy ${ile(g)}, o ${ile(e)} za ${g<c?'blisko':'daleko'}.`:`${n<3?'Dokładnie!':'Trafienie co do zdjęcia.'} ${b}`)+lista,
  {runda:$('runda').textContent,ok:n===2?['Zobacz, co się powtarza',prawo]:n===5?['Jeszcze jedna runda',()=>runda(6)]:n===6?['Zadanie maturalne',zadanie]:['Dalej',()=>runda(n+1)]})}

const H1=Array.from({length:8},(_,i)=>LOT.wys(LOT.RUNDY[0].h,i));
function schemat(k,druga){const p=(kl,w,i,t)=>`<span class="${kl}" style="grid-row:${w};grid-column-start:${i}"><i>${t}</i></span>`;let s='';
 for(let i=0;i<8;i++)s+=`<span class="n" style="grid-row:1;grid-column-start:${2*i+1}">${i}</span>`+(i<k?p('w0',2,2*i+1,H1[i]):p('pu',2,2*i+1,'?'));
 for(let i=0;i<k-1;i++)s+=p('w1',3,2*i+2,znak(H1[i+1]-H1[i]));if(druga)for(let i=0;i<k-2;i++)s+=p('w2',4,2*i+3,znak(H1[i+2]-2*H1[i+1]+H1[i]));
 return `<div class="sch">${s}</div><div class="leg"><span><i class="w0"></i>wysokość w metrach</span><span><i class="w1"></i>zmiana wysokości</span>${druga?'<span><i class="w2"></i>druga różnica</span>':''}</div>`}
function prawo(){widok('Prawo','O ile metrów zmieni się wysokość przed następnym zdjęciem?',{panel:'<h2>Pierwsza runda jeszcze raz</h2>'+schemat(3),odp:['+4','+2','0']});
 odpF=(i,b)=>{if(i===1){odkryj(4);return}b.className='sec nie';b.disabled=true;$('txt').textContent=i?'Piłka jeszcze się wznosi, tylko wolniej. Najpierw przybyło 6 metrów, potem 4.':'Przyrost maleje: najpierw 6 metrów, potem 4. Ile będzie teraz?'}}
function odkryj(k){clearTimeout(krokT);if(k<8){widok('Prawo','Dopisujemy kolejne zmiany, a z nich kolejne wysokości.',{panel:'<h2>Zmiana maleje za każdym razem o 2</h2>'+schemat(k,1)});krokT=setTimeout(()=>odkryj(k+1),cicho?0:520);return}
 widok('Prawo','Trzy pierwsze zdjęcia wystarczą, żeby odtworzyć cały lot. Te liczby były na ekranie od pierwszej rundy.',{ok:['Zagraj rewanż',()=>runda(3)],panel:'<h2>Druga różnica jest stała</h2>'+schemat(8,1)+'<p>Ziemia cały czas przyciąga piłkę jednakowo, więc zmiana wysokości maleje zawsze o tyle samo. Stałą drugą różnicę ma każda funkcja kwadratowa, gdy bierzemy argumenty w równych odstępach.</p>'})}

function zadanie(){const Z=LOT.ZAD;widok('Zadanie','Nie ma tu piłki ani zdjęć, ale są trzy wartości w równych odstępach.',{odp:['A','B','C','D'],panel:`<h2>Zadanie maturalne</h2><p>Funkcja kwadratowa $f$ spełnia warunki</p><p class="wz">$f(0)=${Z.h[0]},\\; f(1)=${Z.h[1]},\\; f(2)=${Z.h[2]}.$</p><p>Największa wartość funkcji $f$ jest równa</p><p class="wz">${Z.odp.map((x,i)=>'ABCD'[i]+'. $'+x+'$').join('&emsp;')}</p>`});
 odpF=(i,b)=>{if(i!==Z.ok){if(window.qHaptic)qHaptic('no');b.className='sec nie';b.disabled=true;$('txt').textContent=['15 to największa z podanych wartości. Sprawdź, czy funkcja nie rośnie jeszcze dalej.','','Zmiany to +5 i +3. O ile zmieni się wartość w następnym kroku?','Zmiana nie zostaje przy +3, tylko dalej maleje o 2.'][i];return}
  if(window.qHaptic)qHaptic('ok');powiedz('koniec');
  widok('Zadanie','Dobrze! Całe rozwiązanie mieści się w jednym wierszu zmian.',{ok:['Jak leci prawdziwa piłka?',tor],panel:'<h2>Odpowiedź B</h2><p>Zmiany to +5 i +3, więc następne są równe +1 i −1. Kolejne wartości to</p><p class="wz">$7,\\;12,\\;15,\\;\\mathbf{16},\\;15.$</p><p>Ponieważ $f(2)=f(4)=15$, oś symetrii paraboli ma równanie $x=3$. Druga różnica jest ujemna, więc ramiona paraboli są skierowane w dół i największą wartością jest $f(3)=16$.</p><p>Ze wzoru wychodzi to samo: $f(x)=-x^2+6x+7$.</p>'})}}
// po grze: parabola jest prawdziwym torem, a opór powietrza ją odkształca (prośba właściciela z 2027-01-02)
function tor(){const[vx,vy]=LOT.START,A=LOT.tor(vx,vy,0),B=LOT.tor(vx,vy,LOT.OPOR),d=p=>'M'+p.filter((_,i)=>i%40===0||i===p.length-1).map(([x,y])=>(10+x*9.2).toFixed(1)+' '+(126-y*9.2).toFixed(1)).join('L');
 widok('Po grze','Parabola z gry to tor prawdziwego lotu, gdy opór powietrza jest mały.',{ok:['Zobacz podsumowanie',koniec],panel:`<h2>Tak leci prawdziwa piłka</h2><svg class="tor" viewBox="0 0 312 132" role="img" aria-label="Dwa tory tej samej piłki: parabola bez oporu powietrza i krótszy tor z oporem"><path class="zi" d="M2 126H310"/><path class="t0" d="${d(A)}"/><path class="t1" d="${d(B)}"/></svg><div class="leg"><span><i class="l0"></i>bez oporu powietrza</span><span><i class="l1"></i>piłka nożna w powietrzu</span></div><p>W poziomie piłka porusza się ze stałą prędkością, a jej prędkość w pionie zmienia się jednostajnie, bo Ziemia stale przyciąga ją tak samo. Dlatego tor lotu jest parabolą.</p><p>To dokładny opis, gdy pominiemy opór powietrza. Mocno kopnięta piłka nożna spada bliżej i bardziej stromo, a przy krótkim, powolnym rzucie różnica jest mniejsza.</p>`})}
function koniec(){const s=a=>a.reduce((x,y)=>x+y,0)/3,A=s(bl.slice(0,3)),B=s(bl.slice(3,6)),m=Math.max(A,B,.5),w=x=>`<span><u style="width:${x/m*62}%"></u>${ile(Math.round(x*10)/10)}</span>`,zero=!A&&!B;
 widok('Podsumowanie','Zadanie z funkcji kwadratowej jest w każdym arkuszu podstawowym w naszej bazie.',{dr:['Zagraj jeszcze raz',start],ok:[ZADN?'Wróć do zadania':'Zadania z funkcji kwadratowej',()=>RAMKA?powiedz('zadania'):location.assign('./')],
  panel:`<h2>${B<A?'Prawo dało przewagę':zero?'Komplet trafień':'Dwie próby'}</h2><p>Średnia odległość chorągiewki od miejsca upadku, liczona w zdjęciach:</p><div class="por"><div>Na wyczucie ${w(A)}</div><div>Z prawem ${w(B)}</div></div><p>${B<A?'Na początku i w rewanżu dane były takie same: trzy wysokości. Zmieniło się tylko to, że w rewanżu było już wiadomo, jak działa prawo.':zero?'Wszystkie chorągiewki stanęły dokładnie na miejscu, także przed poznaniem prawa.':'W rewanżu warto wypisać na kartce zmiany, a pod nimi kolejne wysokości. Wtedy miejsce upadku wychodzi dokładnie.'}</p>`})}
function start(){bl=[];runda(0)}
addEventListener('resize',rozmiar);addEventListener('keydown',e=>{if(e.key==='Escape')powiedz('zamknij')});start();
}

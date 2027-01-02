// Nowe Fiszki (w budowie, bez odnośników z innych stron): te same konta, postępy i serwer co fiszki/index.html.
// Każda karta przedmiotu to kafelek mozaiki; jego barwa zależy od pudełka Leitnera. Zasady kart: zasady.js, rysunki: motywy.js.
(()=>{
const URL_S=QUOZ_API.fiszki;
const $=i=>document.getElementById(i),qa=(s,f)=>document.querySelectorAll(s).forEach(f);
const IK={karty:'<path d="M12 3l8 5v8l-8 5-8-5V8z"/><path d="M4 8l8 5 8-5M12 13v8"/>',czworki:'<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><path d="M16.5 13l4 7h-8z"/>',postepy:'<path d="M4 20V11M12 20V4M20 20v-6"/>',wroc:'<path d="M15 5l-7 7 7 7"/>',tlo:'<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>'};
const ic=k=>`<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">${IK[k]}</svg>`;
const NAW={karty:'Karty',czworki:'Czwórki',postepy:'Postępy'},PWN=['Zgaduję','Chyba wiem','Wiem na pewno'];
const kart=n=>n+' '+plK(n),odm=(n,a,b,c)=>n===1?a:n%10>1&&n%10<5&&(n%100<12||n%100>14)?b:c;
let CFG={idLabel:'',newMax:20},D=null,P=[],cur=0,KS={},ses=null,PG=null;   // PG: karty w podglądzie prowadzącego (wejście samym PIN-em panelu)

/* ---------- Serwer i kolejka zapisu (wspólna z dawną stroną, przetrwa zamknięcie karty i brak zasięgu) ---------- */
const odp=r=>{if(!r.ok)throw new Error('HTTP '+r.status);return r.json()};
const get=q=>fetch(URL_S+'?'+q+'&t='+Date.now()).then(odp);
const post=o=>fetch(URL_S,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(o)}).then(odp);
// Kolejkę trzyma pamięć urządzenia: przed każdą zmianą czytamy ją od nowa, żeby druga otwarta karta (albo strona przywrócona
// przyciskiem „Wstecz”) nie nadpisała cudzych odpowiedzi. Zmienna pend wystarcza, gdy przeglądarka nie pozwala zapisywać.
let pend=[],wysyla=null,hold=null;   // hold: ostatnia ocena czeka, dopóki można ją cofnąć
const ta=(a,b)=>!!a&&!!b&&a.id===b.id&&a.sid===b.sid;
const odswPend=()=>{try{const x=JSON.parse(ls('pend')||'null');if(Array.isArray(x))pend=x}catch(e){}return pend};
const zmienPend=f=>{pend=f(odswPend());ls('pend',JSON.stringify(pend))},doWyslania=()=>odswPend().filter(x=>!ta(x,hold));
odswPend();
function flush(){
 if(PG)return Promise.resolve();
 if(wysyla)return wysyla.then(()=>doWyslania().length&&!flush.blad?flush():undefined);
 const b=doWyslania().slice(0,100);if(!b.length||!ls('name'))return Promise.resolve();
 flush.blad=false;
 return wysyla=post({type:'sync',name:ls('name'),pin:ls('pin'),items:b}).then(d=>{wysyla=null;
  if(d.ok){zmienPend(p=>p.filter(x=>!b.some(y=>ta(x,y))));if(doWyslania().length)return flush()}
  else{flush.blad=true;if(d.relogin)wyloguj('Zaloguj się ponownie, żeby zapisać postępy.')}
 }).catch(()=>{wysyla=null;flush.blad=true});
}
setInterval(()=>{if(document.visibilityState==='visible')flush()},20000);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='hidden')flush()});
addEventListener('online',flush);

/* ---------- Wspólne części ekranów ---------- */
function toast(t){const e=$('toast');e.textContent=t;e.hidden=false;clearTimeout(toast.t);toast.t=setTimeout(()=>e.hidden=true,3500)}
const WYG={smart:['Smart','#0e110f'],'smart-jasna':['Smart jasna','#fffaf0'],ciemne:['Galeria','#0e110f'],jasne:['Galeria jasna','#ffffff'],morska:['Morska','#0f2a43']},wyglad=()=>document.documentElement.dataset.tlo||'ciemne',SM=()=>wyglad().startsWith('smart');
// Smart ma własne rysunki (smart.js), pozostałe skórki wspólne (motywy.js)
const rys=k=>((SM()&&SMART[k])||MOT[k]||MOT.kolo)(),mot=(k,g)=>{const x=SM()&&g!==undefined?SMART_OG[g%SMART_OG.length]:k;return`<svg class="mot" viewBox="0 0 100 100" aria-hidden="true" data-m="${k}"${g===undefined?'':` data-g="${g}"`}>${SM()&&g!==undefined?SMART[x]():rys(k)}</svg>`};
const pokazWyg=j=>{const w=$('wyg');if(w){w.hidden=!j;$('tlo').setAttribute('aria-expanded',j)}};
function ustawWyg(x){const r=document.documentElement;if(x==='ciemne')delete r.dataset.tlo;else r.dataset.tlo=x;ls('tlo',x);document.querySelector('meta[name=theme-color]').content=WYG[x][1];
 document.querySelectorAll('[data-w]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.w===x));document.querySelectorAll('.k[data-b]').forEach(e=>e.setAttribute('fill',odcien(e.dataset.f,+e.dataset.b)));document.querySelectorAll('.nad').forEach(e=>e.setAttribute('fill',odcien(e.dataset.f,5)));
 document.querySelectorAll('.mot[data-m]').forEach(e=>e.outerHTML=mot(e.dataset.m,e.dataset.g===undefined?undefined:+e.dataset.g))}
document.addEventListener('click',e=>{if(!e.target.closest('#wyg,#tlo'))pokazWyg(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')pokazWyg(false)});
const MARKA='<a class="marka" href="../" aria-label="QUOZ, strona główna"><svg class="wr" viewBox="6 3 11 18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg><svg viewBox="6 5 52 52" fill="none" stroke-linecap="round" aria-hidden="true"><circle cx="31" cy="30" r="19" stroke="currentColor" stroke-width="7"/><path d="M42.5 42.5l9.5 9.5" stroke-width="8"/></svg><span><i>Q</i>UOZ</span></a>';
// Gdy przejście do QUOZ jest włączone (budynek.js), znak QUOZ pokazuje uczestnikowi budynek; w pozostałych przypadkach prowadzi na stronę startową
const marka=()=>Budynek.wl&&D&&!PG&&!prow()?MARKA.replace('href="../" aria-label="QUOZ, strona główna"','href="#budynek" aria-label="QUOZ, cały budynek"'):MARKA;
const gora=(t,w)=>`<div class="top">${w?`<a class="kolko" href="#${w}" aria-label="Wróć">${ic('wroc')}</a>`:''}<div class="tyt">${w?'':marka()}<h1>${t}</h1>${PG&&!w?'<small class="mut">Podgląd prowadzącego, bez zapisu odpowiedzi</small>':''}</div><button class="kolko" id="tlo" aria-label="Wygląd" aria-expanded="false" aria-controls="wyg">${ic('tlo')}</button><div class="wyg" id="wyg" role="group" aria-label="Wygląd" hidden>${Object.keys(WYG).map(x=>`<button data-w="${x}" aria-pressed="${x===wyglad()}"><i class="w-${x}"><i></i><i></i><i></i></i>${WYG[x][0]}</button>`).join('')}</div></div>`;
// Po ponownym narysowaniu tego samego ekranu klawiatura zostaje na tym samym przycisku
function ekran(h,nav){const a=document.activeElement,zn=a&&$('m').contains(a)&&a.tagName==='BUTTON'&&(a.id?'#'+a.id:['data-c','data-g','data-p'].filter(x=>a.hasAttribute(x)).map(x=>`[${x}="${CSS.escape(a.getAttribute(x))}"]`)[0]);
 $('m').innerHTML=h;const e=zn&&$('m').querySelector(zn);if(e)e.focus({preventScroll:true});$('n').hidden=!nav;
 if(nav)$('n').innerHTML=Object.keys(NAW).map(x=>`<a href="#${x}"${x===nav?' aria-current="page"':''}>${ic(x)}${NAW[x]}</a>`).join('');
 math($('m'));
 if($('tlo')){$('tlo').onclick=()=>pokazWyg($('wyg').hidden);document.querySelectorAll('[data-w]').forEach(b=>b.onclick=()=>ustawWyg(b.dataset.w))}}

/* ---------- Mozaika ---------- */
const POZ=[0,.3,.48,.68,1,1];
const miesz=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
// w skórce Morskiej rysunki przemalowuje CSS (fiszki.css), a kafelki mozaiki ta lista: te same osiem barw w odcieniach morza
const MORZE={'#ff5a36':'#e8742b','#ffd23f':'#f2c94c','#17c3b2':'#4fb3bf','#3d6bff':'#2f78b7','#ff5fa2':'#f4f1ea','#8a4bff':'#6f9fd0','#ff9124':'#f0a56e','#6fce3c':'#8fd0c8'};
const odcien=(k,box)=>SM()?miesz('#262a55',SMART_K[k][0],POZ[box]||0):wyglad()==='morska'?miesz('#17395a',MORZE[k]||k,POZ[box]||0):miesz('#1d2350',k,POZ[box]||0);
const barwa=c=>odcien(c.g.k,c.box);
const naDzis=c=>c.box>0&&(!c.next||c.next<=D.today);
function ulozenie(S,karty){   // kafelki od środka: kolejność części przedmiotu, w części kolejność kart z serwera
 const poz={};S.czesci.forEach((x,i)=>poz[x.k.name]=i);karty.sort((a,b)=>poz[a.deck]-poz[b.deck]);
 const n=karty.length,sl=n>350||/zespolona/i.test(S.n),F=sl?slonecznik(n):penrose(n),nad=F.length-n;
 karty.forEach((c,i)=>c.g=F[i+nad]);let w=0;F.forEach(x=>x.p.match(/-?[\d.]+/g).forEach(v=>w=Math.max(w,Math.abs(v))));
 return{F,nad,w:w+7,obraz:sl?'Słonecznik i złoty kąt':'Parkietaż Penrose’a'}}
// Mniejsza figura w środku kafelka w pełnej barwie; widać ją tylko w skórce Smart (fiszki.css)
const wnetrze=(g,b=5)=>{const t=(1-.46)*g.c[0],u=(1-.46)*g.c[1];return`<path class="wn" data-b="${b}" d="${g.p}" transform="translate(${f1(t)} ${f1(u)}) scale(.46)" fill="${SMART_K[g.k][1]}"/>`};
function figury(K,wyb,klik){const w=c=>!wyb||wyb.has(c.deck);
 return K.F.slice(0,K.nad).map(x=>`<path class="nad" d="${x.p}" data-f="${x.k}" fill="${odcien(x.k,5)}" stroke="#101436" stroke-width="2"/>`+wnetrze(x)).join('')+
 K.cards.map((c,i)=>`<path class="k${w(c)?'':' cicho'}" data-k="${i}"${klik&&w(c)?` tabindex="0" role="button" aria-label="Karta ${i+1}, ${esc(c.cz)}, ${c.box?'pudełko '+c.box+' z 5':'nowa'}"`:''} d="${c.g.p}" data-f="${c.g.k}" data-b="${c.box||0}" fill="${barwa(c)}" stroke="#101436" stroke-width="2" stroke-linejoin="round"/>`+wnetrze(c.g,w(c)?c.box||0:0)).join('')+
 (klik?K.cards.filter(c=>naDzis(c)&&w(c)).map(c=>`<circle cx="${f1(c.g.c[0])}" cy="${f1(c.g.c[1])}" r="3.3" fill="#fff" pointer-events="none"/>`).join(''):'')}
const plotno=(K,h,l)=>`<div class="obraz"><svg viewBox="${-K.w} ${-K.w} ${2*K.w} ${2*K.w}" role="group" aria-label="${l}">${h}</svg></div>`;

/* ---------- Konto ---------- */
function wyloguj(info){ls('name',null);ls('pin',null);D=null;KS={};ses=null;logowanie(info||'')}
// Prowadzący nie ma pseudonimu. Na jego urządzeniu (tak samo rozpoznaje je nowy/nowy.js) wystarcza PIN panelu: serwer oddaje karty
// tą samą operacją co panelowi, a odpowiedzi nie trafiają ani na serwer, ani do kolejki zapisu.
const PINY=/^(pin|qt_pin|qt_.+_pin|qp_pin|qf_apin|impo_pin|qm_pin|qk_pin|qi_pin)$/;
const prow=()=>{try{return!!localStorage.getItem('quoz_prow')||Object.keys(localStorage).some(k=>PINY.test(k)&&localStorage.getItem(k))}catch(e){return false}};
const obrazLog=()=>`<div class="obraz"><svg viewBox="-150 -72 300 144" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${penrose(150).map(x=>`<path class="nad" d="${x.p}" data-f="${x.k}" fill="${odcien(x.k,5)}" stroke="#101436" stroke-width="2"/>`+wnetrze(x)).join('')}</svg></div>`;
function podglad(){const p=ls('apin');if(!p)return pinProw('');ekran(gora('Fiszki')+'<p class="mut">Wczytywanie kart…</p>');wejdzPin(p).then(b=>b&&pinProw(b)).catch(awaria)}
function pinProw(info){
 ekran(`<div class="log">${obrazLog()}${MARKA}<h1>Fiszki</h1><p class="mut" style="margin-top:8px">Wpisz PIN prowadzącego, ten sam co w panelu Fiszek. Obejrzysz i wypróbujesz wszystkie karty, a odpowiedzi nie będą zapisywane.</p>
 <form id="pf"><label for="ap">PIN prowadzącego</label><input class="in" id="ap" inputmode="numeric" maxlength="40" type="password" autocomplete="off"><button class="go" id="pb">Wejdź</button><p class="err" id="pe" role="alert">${esc(info)}</p></form>
 <button class="lnk" id="ju">Mam konto uczestnika</button></div>`);
 $('ju').onclick=()=>logowanie('','in');
 $('pf').onsubmit=e=>{e.preventDefault();const p=$('ap').value.trim(),bl=t=>{if($('pb')){$('pb').disabled=false;$('pe').textContent=t}};if(!p)return bl('Wpisz PIN.');
  $('pb').disabled=true;wejdzPin(p).then(b=>b&&bl(b)).catch(()=>bl('Brak połączenia z serwerem. Spróbuj ponownie.'))}}
// Oddaje komunikat o odmowie; odrzuconego PIN-u nie pamiętamy i nie próbujemy ponownie
function wejdzPin(pin){return post(QUOZ_URZ({type:'admin',op:'cards',pin})).then(d=>{
 if(!d.ok){if(d.error==='pin')ls('apin',null);return d.error==='pin'?'Błędny PIN.':d.error||'Nie udało się wejść.'}
 ls('apin',pin);ls.mem={};pend=[];hold=null;PG=d.cards.filter(c=>c.on).map(c=>({id:c.id,deck:c.deck,f:c.f,b:c.b,h:c.h,box:0,next:'',bad:0}));const T={};PG.forEach(c=>T[c.deck]=(T[c.deck]||0)+1);
 przyjmij({name:'',today:new Date().toLocaleDateString('sv-SE',{timeZone:'Europe/Warsaw'}),cal:null,terms:[],decks:Object.keys(T).map(n=>({name:n,n:T[n],known:0}))});trasa()})}
function zPodgladu(){PG=null;ls.mem=null;pend=[];odswPend();D=null;KS={};ses=null;history.replaceState(null,'','#karty');logowanie('','in')}
function logowanie(info,tryb){
 const m=location.search.match(/[?&]k=([^&#]+)/);if(m)ls('code',decodeURIComponent(m[1]).toUpperCase().replace(/[^A-Z0-9]/g,''));
 const kod=ls('code'),nowe=(tryb||(m?'new':ls('last')||!kod?'in':'new'))==='new';
 ekran(`<div class="log">${obrazLog()}${MARKA}<h1>Fiszki</h1>
 <div class="prz"><button data-lm="in" aria-pressed="${!nowe}">Mam konto</button><button data-lm="new" aria-pressed="${nowe}">Pierwsze wejście</button></div>
 <p class="mut">${nowe?'Wybierz pseudonim i PIN (od 4 do 8 cyfr). Studenci wpisują jako pseudonim swój numer albumu.':'Pseudonim i PIN są takie same jak w dotychczasowych Fiszkach.'}</p>
 <form id="lf"><label for="nm">Pseudonim lub numer albumu</label><input class="in" id="nm" maxlength="24" autocomplete="username" autocapitalize="off" value="${esc(nowe?'':ls('last'))}">
 <label for="pn">PIN</label><input class="in" id="pn" inputmode="numeric" pattern="[0-9]*" maxlength="8" type="password" autocomplete="${nowe?'new-password':'current-password'}">
 ${nowe?`<label for="pn2">Powtórz PIN</label><input class="in" id="pn2" inputmode="numeric" pattern="[0-9]*" maxlength="8" type="password" autocomplete="new-password">${CFG.idLabel?`<div id="udw"><label for="ud">${esc(CFG.idLabel)} (nieobowiązkowo, widzi tylko prowadzący)</label><input class="in" id="ud" maxlength="80"></div>`:''}
 <label for="kc">Kod zaproszenia</label><input class="in" id="kc" maxlength="12" autocomplete="off" autocapitalize="characters" value="${esc(kod)}"><p class="drob">Kod przekazuje prowadzący. Student, którego numer albumu jest na liście przedmiotu, może zostawić to pole puste.</p>
 <div class="okon"><p><b>Zanim założysz konto.</b> Fiszki układają powtórki osobno dla każdej osoby, dlatego potrzebują konta.</p><p><b>Co zyskujesz:</b> plan powtórek i postępy czekają na Ciebie na każdym urządzeniu. Gdy zapomnisz PIN-u, prowadzący nada nowy, a postępy zostaną.</p><p><b>Co trzeba wiedzieć:</b> prowadzący widzi przy Twoim pseudonimie lub numerze albumu, kiedy korzystasz z Fiszek, jak odpowiadasz i ile kart masz opanowanych. PIN-u, który ustawisz, nie widzi. Konto i wszystkie dane usunie na Twoją prośbę, a konta studentów ARiZ i AM3 najpóźniej 30 września 2027 roku.</p></div>`:`<p class="drob">Nie pamiętasz PIN-u? Napisz do prowadzącego (studenci: z poczty uczelnianej). Dostaniesz nowy PIN, a postępy zostaną.</p>`}
 <button class="go" id="lb">${nowe?'Załóż konto':'Wejdź'}</button><p class="err" id="le" role="alert">${esc(info||'')}</p></form>${prow()?'<button class="lnk" id="jp">Wejdź PIN-em prowadzącego</button>':''}</div>`);
 if($('jp'))$('jp').onclick=()=>podglad();
 qa('[data-lm]',b=>b.onclick=()=>logowanie('',b.dataset.lm));
 if($('udw'))$('nm').oninput=()=>$('udw').hidden=/^[\d\s-]{3,}$/.test($('nm').value.trim());
 $('lf').onsubmit=e=>{e.preventDefault();const n=$('nm').value.trim(),p=$('pn').value.trim(),bl=t=>{$('lb').disabled=false;$('le').textContent=t};
  if(nowe&&p!==$('pn2').value.trim())return bl('PIN-y się różnią. Wpisz ten sam PIN dwa razy.');
  $('lb').disabled=true;const o={type:'login',name:n,pin:p};if(nowe)Object.assign(o,{create:1,code:$('kc').value.trim(),uid:$('ud')?$('ud').value.trim():''});
  post(o).then(d=>{if(!d.ok)return bl(d.error||'Nie udało się zalogować.');ls('name',n);ls('pin',p);ls('last',n);przyjmij(d);if(d.created)toast('Konto założone. Zapamiętaj pseudonim i PIN.');trasa()}).catch(()=>bl('Brak połączenia z serwerem. Spróbuj ponownie.'))}}
function przyjmij(d){D=d;KS={};const M={};
 d.decks.forEach(k=>{const m=k.name.match(/^(.+?)\s+\/\s+(.+)$/),n=m?m[1]:k.name;(M[n]=M[n]||{n,czesci:[]}).czesci.push({cz:m?m[2]:k.name,k})});
 P=Object.values(M);const gr=c=>({'Wykłady':1,'Karty pracy':0}[grupa(c)]??2);
 P.forEach(S=>S.czesci.sort((a,b)=>gr(a.cz)-gr(b.cz)||a.cz.localeCompare(b.cz,'pl',{numeric:true,sensitivity:'base'})));
 cur=Math.max(0,P.findIndex(S=>S.n===ls('przedmiot')))}
const awaria=()=>{ekran(gora('Fiszki')+'<p>Brak połączenia z serwerem.</p><button class="go" id="zn">Spróbuj ponownie</button>');$('zn').onclick=trasa};
function start(){ekran(gora('Fiszki')+'<p class="mut">Wczytywanie kart…</p>');
 return flush().then(()=>post({type:'login',name:ls('name'),pin:ls('pin')})).then(d=>{if(!d.ok){wyloguj(d.error);return}przyjmij(d);trasa()}).catch(awaria)}

/* ---------- Karty: mozaika i części przedmiotu ---------- */
const grupa=c=>{const m=String(c).match(/^(.+?)\s+\/\s+/);return m?m[1]:/^KP\s*\d/i.test(c)?'Karty pracy':/^W\s*\d/i.test(c)?'Wykłady':''};
// Wybrane części zapisuje ten sam klucz co dawna strona: lista części wyłączonych. Pusta lista oznacza cały przedmiot;
// qf_all|… pamięta, że wszystkie części zaznaczono wprost, więc wszystkie mają ramkę i ✓.
function wybrane(S){let off=[];try{off=JSON.parse(ls('off|'+S.n)||'[]')}catch(e){}
 const w=S.czesci.filter(x=>!off.includes(x.cz));return w.length&&(w.length<S.czesci.length||ls('all|'+S.n))?new Set(w.map(x=>x.k.name)):null}
const ustaw=(S,w)=>{const n=w?w.size:0;ls('all|'+S.n,n===S.czesci.length?'1':null);ls('off|'+S.n,JSON.stringify(n&&n<S.czesci.length?S.czesci.filter(x=>!w.has(x.k.name)).map(x=>x.cz):[]))};
function wczytaj(S){return KS[S.n]?Promise.resolve(KS[S.n]):(PG?Promise.resolve({ok:1,cards:PG.filter(c=>S.czesci.some(x=>x.k.name===c.deck)),extra:PG,ivals:CFG.ivals,newMax:CFG.newMax}):post({type:'load',name:ls('name'),pin:ls('pin'),deck:S.czesci[0].k.name,decks:S.czesci.map(x=>x.k.name)})).then(d=>{
 if(!d.ok){if(d.relogin)wyloguj(d.error);throw new Error(d.error||'Błąd')}
 const cz={};S.czesci.forEach(x=>cz[x.k.name]=x.cz);d.cards.forEach(c=>c.cz=cz[c.deck]);
 return KS[S.n]=Object.assign({cards:d.cards,extra:d.extra||[],ivals:d.ivals||[1,2,4,8,16],newMax:d.newMax||20},ulozenie(S,d.cards))})}
// Linia pudełek przy kartach; wyłącznik w Postępach
const LINIA=()=>ls('lp')!=='0';
function terminy(S,K){return(D.terms||[]).map(t=>{const h=S.czesci.filter(x=>t.decks.includes(x.k.name));if(!h.length)return'';const n=dDiff(D.today,t.date),Z=K.cards.filter(c=>t.decks.includes(c.deck)),pl=Z.filter(c=>c.box).length;
 return`<p class="term"><b>${esc(t.name)}</b>, ${fmtDay(t.date)}, ${n===0?'dziś':n===1?'jutro':'za '+n+' dni'}${h.length<S.czesci.length?'. Zakres: '+h.map(x=>esc(x.cz)).join(', '):''}. W planie jest już ${pl} z ${Z.length} kart.</p>`}).join('')}
function vKarty(){
 if(!P.length){ekran(gora('Fiszki')+'<p>Prowadzący nie dodał jeszcze żadnej talii.</p>','karty');return}
 const S=P[cur],K=KS[S.n],wsz=(x=>!!x&&x.size===S.czesci.length)(wybrane(S));
 if(!K){ekran(gora('Fiszki')+przelacznik()+'<p class="mut">Wczytywanie kart…</p>','karty');podlP();
  wczytaj(S).then(()=>{if(trasaKarty()&&P[cur]===S)vKarty()}).catch(e=>{if(!D)return;ekran(gora('Fiszki')+przelacznik()+`<p>${e instanceof TypeError||/^HTTP/.test(e.message)?'Brak połączenia z serwerem.':esc(e.message)}</p><button class="go" id="zn">Spróbuj ponownie</button>`,'karty');podlP();$('zn').onclick=vKarty});return}
 const w=wybrane(S),L=K.cards.filter(c=>!w||w.has(c.deck)),pelne=L.filter(c=>c.box>3).length,q=L.filter(naDzis).length,nw=Math.min(K.newMax,L.filter(c=>!c.box).length),n=q+nw;
 const nast=L.map(c=>c.next).filter(x=>x&&x>D.today).sort()[0],GR=[...new Set(S.czesci.map(x=>grupa(x.cz)))];
 ekran(gora('Fiszki')+`<div class="kol"><div>${przelacznik()}${plotno(K,figury(K,w,1),`${K.obraz}: ${pelne} z ${L.length} kafelków w pełnej barwie`)}
  <p class="stan">${w&&!wsz?esc([...w].map(d=>S.czesci.find(x=>x.k.name===d).cz).join(', ')):K.obraz}: ${pelne} z ${L.length} w pełnej barwie</p>
  <button class="go" id="uc"${n?'':' disabled'}>${n?`Ucz się: ${kart(n)}`:'Na dziś zrobione'}</button>
  <p class="stan">${n?[q?`${q} do powtórki`:'',nw?`${nw} ${odm(nw,'nowa','nowe','nowych')}`:''].filter(Boolean).join(', '):nast?`Następna powtórka ${fmtDay(nast)}.`:''}</p>
  <div class="dwa">${(w?w.size:S.czesci.length)>1?'<button class="go d" id="mi">Przeplatane</button>':''}<button class="go d" id="ws">Wszystkie karty</button></div>${terminy(S,K)}${LINIA()?`<div class="lin"><div class="ngl"><h2>Linia pudełek</h2><a class="lnk" href="#plan">Jak to działa</a></div>${Linia.schody(Linia.rozklad(L),K.ivals)}<p class="stan">Liczba kart w każdym pudełku i przerwa do powtórki.</p></div>`:'<p class="stan"><a class="lnk" href="#plan">Jak działa plan powtórek</a></p>'}
  <p class="stan">Kropka oznacza powtórkę na dziś. Dotknij kafelka, a zobaczysz jego kartę.</p></div>
  <div class="czesci${w?' wybor':''}"><div class="wybr" role="status"><span>${wsz?`<b>Wybrane wszystkie:</b> ${S.czesci.length}`:w?`<b>Wybrane${w.size>3?' '+w.size:''}:</b> ${esc(S.czesci.filter(x=>w.has(x.k.name)).map(x=>x.cz.replace(/^.+?\s+\/\s+/,'')).join(', '))}`:'<b>Cały przedmiot</b>'}</span>${S.czesci.length>1?`<button id="caly">${wsz?'Wyczyść':'Wszystkie'}</button>`:''}</div>${GR.map(g=>{const X=S.czesci.filter(x=>grupa(x.cz)===g),cala=w&&w.size===X.length&&X.every(x=>w.has(x.k.name));
   return`<div class="gru"><h2>${esc(g||(GR.length>1?'Pozostałe':S.n))}</h2>${GR.length>1?`<button class="lnk" data-g="${esc(g)}">${cala?'wyczyść':'tylko te'}</button>`:''}</div><div class="wyk">${X.map((x,i)=>{const[m,t]=czesc(S.n,x.cz,i),og=t?undefined:i,k=K.cards.filter(c=>c.deck===x.k.name&&naDzis(c)).length;
    return`<button data-c="${esc(x.k.name)}" aria-pressed="${!!(w&&w.has(x.k.name))}"><span class="ob">${mot(m,og)}</span><b>${esc(x.cz.replace(/^.+?\s+\/\s+/,''))}</b><small>${t}${t&&k?', ':''}${k?`<span>${k} na dziś</span>`:''}</small></button>`}).join('')}</div>`}).join('')}${Budynek.wejscie()}</div></div>`,'karty');
 podlP();
 qa('[data-c]',b=>b.onclick=()=>{const s=new Set(w||[]);s.has(b.dataset.c)?s.delete(b.dataset.c):s.add(b.dataset.c);ustaw(S,s);vKarty()});
 if($('caly'))$('caly').onclick=()=>{ustaw(S,wsz?null:new Set(S.czesci.map(x=>x.k.name)));vKarty()};
 qa('button[data-g]',b=>b.onclick=()=>{const X=S.czesci.filter(x=>grupa(x.cz)===b.dataset.g),cala=w&&w.size===X.length&&X.every(x=>w.has(x.k.name));ustaw(S,cala?null:new Set(X.map(x=>x.k.name)));vKarty()});
 qa('.k:not(.cicho)',p=>{p.onclick=()=>zacznij(S,'one',[K.cards[+p.dataset.k]]);p.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();p.onclick()}}});
 $('uc').onclick=()=>zacznij(S,'due',shuffle(L.filter(naDzis).concat(shuffle(L.filter(c=>!c.box)).slice(0,K.newMax))));
 $('ws').onclick=()=>zacznij(S,'free',shuffle(L));
 if($('mi'))$('mi').onclick=()=>zacznij(S,'mix',mixQueue(L,D.today,MIXN));
}
const skrot=n=>({'analiza matematyczna 3':'AM3','analiza rzeczywista i zespolona':'ARiZ'}[n.trim().toLowerCase()]||n);
// Pozycje do wyboru talii (talie.js); pojedyncze talie bez nazwy w CZE dostają kolejne wzory
const pozycje=()=>P.map((S,i)=>{const c=S.czesci.length,m=czesc(S.n,S.czesci[0].cz,i),n=S.czesci.reduce((a,x)=>a+(x.k.n||0),0),due=PG?0:S.czesci.reduce((a,x)=>a+(x.k.due||0),0);
 return{n:S.n,s:skrot(S.n),o:[c>1?`${c} ${odm(c,'część','części','części')}`:n?kart(n):'',due?due+' na dziś':''].filter(Boolean).join(', '),r:mot(m[0],m[1]?undefined:i)}});
const przelacznik=()=>Talie.html(pozycje(),cur);
const podlP=()=>Talie.podlacz(pozycje(),cur,i=>{cur=i;ls('przedmiot',P[cur].n);vKarty()});

/* ---------- Nauka ---------- */
const okno=c=>{const[x,y]=c.g.c;return[x-62,y-20,124,40]};
const romb=(w,k,i)=>`<svg viewBox="0 0 54 40" aria-hidden="true"><defs><clipPath id="c${i}"><path d="M27 2L52 20L27 38L2 20Z"/></clipPath></defs><rect y="${40-40*w}" width="54" height="40" fill="${k}" clip-path="url(#c${i})"/><path d="M27 2L52 20L27 38L2 20Z" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/></svg>`;
// Pewność jako wykres gęstości: im większa pewność, tym węższy i wyższy
const kopula=i=>{const q=[17,9,4.5][i],h=[11,21,34][i];return`<svg viewBox="0 0 54 40" aria-hidden="true"><path d="M${pk(zak(1,53,44,x=>[x,37-h*Math.exp(-((x-27)**2)/(2*q*q))]))}V38H1Z" fill="${[C[6],C[1],C[2]][i]}"/><path d="M1 38H53" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>`};
function zacznij(S,tryb,lista){
 const K=KS[S.n],pula={};K.cards.concat(K.extra).forEach(c=>pula[c.id]=c);
 // Sesja pracuje na kopiach (wariant liczbowy, znacznik pojęcia), a pudełko i termin zmienia w oryginale (o)
 const kop=c=>pickVariant(Object.assign({},c,{o:c}));
 ses={S,K,tryb,pula,kop,q:lista.map(kop),i:0,sid:Date.now().toString(36)+Math.random().toString(36).slice(2,6),first:{},rep:{},pc:{},karty:{},zm:{},od:{},total:lista.length,flip:false,hint:false,pv:null,wa:'',wn:[],werr:false,undo:null};
 ses.q.forEach(c=>ses.karty[c.id]=c);
 if(location.hash==='#nauka')vNauka();else location.hash='nauka'}
// Karta spoza planu na dziś: termin zmienia tylko odpowiedź „Nie wiem”
const pozaPlanem=c=>ses.tryb==='free'||ses.tryb==='again'||((ses.tryb==='mix'||ses.tryb==='one'||c._for)&&c.box>0&&!!c.next&&c.next>D.today);
const dodaj=(d,n)=>{const p=d.split('-').map(Number);return new Date(Date.UTC(p[0],p[1]-1,p[2]+n)).toISOString().slice(0,10)};
function leitner(c,r,pv){const iv=ses.K.ivals,td=D.today;   // ta sama reguła co na serwerze
 if(pv===0&&r==='ok')r='almost';
 if(pozaPlanem(c)&&r!=='bad')return c.box>0?{box:c.box,next:c.next||td}:{box:1,next:dodaj(td,iv[0])};
 const b=r==='ok'?Math.min(5,Math.max(1,c.box)+1):r==='bad'?1:Math.max(1,c.box);return{box:b,next:dodaj(td,r==='almost'?1:iv[b-1])}}
function kiedy(c,r){if(ses.first[c.id])return r==='bad'?'jeszcze raz':'dalej';if(r==='bad')return'wróci za chwilę';if(pozaPlanem(c)&&c.box)return'plan bez zmian';return'wróci '+days(dDiff(D.today,leitner(c,r,ses.pv).next))}
const lukaKarty=(c,B)=>{const st=B.segs.length-1,l=gapLvl(c.id);return st>=2&&l>0?Math.min(l,st-1):0};
function vNauka(){
 if(!ses){location.hash='karty';return}
 const s=ses;ekran(`<div class="ucz"><div class="top"><a class="kolko" id="ex" href="#karty" aria-label="Zakończ">${ic('wroc')}</a><b id="lic" style="font-size:18px"></b><span class="mut" id="czk" style="min-width:46px;text-align:right"></span></div>
 <div class="obraz okno"><svg id="ok" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${figury(s.K)}<path id="ob" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/></svg></div><div id="tr"></div></div>`);
 $('ex').onclick=e=>{e.preventDefault();koniec()};karta(true)}
function przesun(c,od){const sv=$('ok');if(!c.o.g)return;$('ob').setAttribute('d',c.o.g.p);const b=okno(c.o),a=sv.viewBox.baseVal;const n=przesun.n=(przesun.n||0)+1;
 if(od||matchMedia('(prefers-reduced-motion:reduce)').matches){sv.setAttribute('viewBox',b.join(' '));return}
 const z=[a.x,a.y],t0=performance.now()+260,kr=t=>{if(przesun.n!==n||!sv.isConnected)return;const u=Math.max(0,Math.min(1,(t-t0)/480)),e=u*u*(3-2*u);sv.setAttribute('viewBox',`${z[0]+(b[0]-z[0])*e} ${z[1]+(b[1]-z[1])*e} 124 40`);if(u<1)requestAnimationFrame(kr)};requestAnimationFrame(kr)}
function karta(od){
 const s=ses,c=s.q[s.i];if(!c)return koniec();if(od||s.pok!==s.i){s.pok=s.i;przesun(c,od);if(!od)scrollTo(0,0)}
 const byla=!!s.first[c.id],B=backOf(c.b),G=lukaKarty(c,B),N=byla?null:numsOf(B),wr=!N&&WRITE()&&!byla&&isCalc(c,B),pyta=CONF()&&!byla&&!s.flip;
 const et=k=>{const p=(B.meta.pola||'').split(';')[k];return p&&p.trim()?p.trim():N.length>1?'('+'abcdefghij'.charAt(k)+')':'Wynik'},f=(t,k='')=>`<div class="face ${k}">${esc(t)}</div>`;
 $('lic').textContent=Math.min(Object.keys(s.first).length+(byla?0:1),s.total)+' z '+s.total;$('czk').textContent=c.cz||'';
 let h=`<div class="fc" id="fc"><div class="tag">${c._for?'Pojęcie, na którym opiera się poprzednia karta':'Pytanie'}${c._n?`, wariant ${c._v+1} z ${c._n}`:''}${s.rep[c.id]?', jeszcze raz':''}</div>${f(c.f)}`;
 if(G&&!s.flip)h+=`<div class="odp"><div class="tag">Rozwiązanie z luką</div>${B.segs.slice(1,B.segs.length-G).map(x=>f(x)).join('')}${B.segs.slice(B.segs.length-G).map((x,k)=>`<div class="hole">Krok ${B.segs.length-G+k}: ${k?'dokończ':'uzupełnij'} samodzielnie</div>`).join('')}</div>`;
 if(s.flip&&N)h+=`<div class="odp"><div class="tag">Twoje wyniki</div><div class="face">${N.map((v,k)=>{const x=numVal(s.wn[k]),tl=Number(String(B.meta.tol||'').replace(',','.'))||.01,ok=isFinite(x)&&Math.abs(x-v)<=tl+1e-12;return`<div class="nck ${ok?'y':'n'}">${esc(et(k))} ${esc(s.wn[k]||'')} <b>${ok?'✓':'✗'}</b>${ok?'':` <small>(z karty: ${numTxt(v)})</small>`}</div>`}).join('')}</div></div>`;
 else if(s.flip&&s.wa.trim())h+=`<div class="odp"><div class="tag">Twój wynik</div>${f(s.wa.trim())}</div>`;
 if(s.flip)h+=`<div class="odp"><div class="tag">Odpowiedź</div>${B.segs.length?B.segs.map((x,k)=>f(x,'seg'+(G&&k>B.segs.length-1-G?' gapn':''))).join(''):f('(brak odpowiedzi)')}</div>`;
 h+='</div>';
 if(!s.flip){
  if(N)h+=`<div class="pole"><b>Wyniki kroków</b>${N.map((_,k)=>`<label><span>${esc(et(k))}</span><input class="in" data-wn="${k}" maxlength="40" autocapitalize="off" autocomplete="off" value="${esc(s.wn[k]||'')}"></label>`).join('')}<p class="drob" id="wnm">Odpowiedź pokaże się po wpisaniu wyników. Liczba może być całkowita, ułamkowa, dziesiętna albo z π, np. 3π/2.</p></div>`;
  else if(wr)h+=`<div class="pole"><input class="in" id="wa" maxlength="80" autocapitalize="off" autocomplete="off" enterkeyhint="done" aria-label="Twój wynik" placeholder="Twój wynik (nieobowiązkowo)" value="${esc(s.wa)}"></div>`;
  h+=pyta?`<p class="py">Jak dobrze znasz odpowiedź?</p><div class="oc" id="cf">${['Zgaduję','Chyba wiem','Na pewno'].map((t,p)=>`<button data-p="${p}">${kopula(p)}${t}</button>`).join('')}</div>`:'<button class="go" id="od">Pokaż odpowiedź</button>';
 }else h+=`<p class="py">Jak poszło?${s.pv!==null?` <span class="mut">Wcześniej: ${PWN[s.pv].toLowerCase()}</span>`:''}</p><div class="oc">${[['bad','Nie wiem',0],['almost','Prawie',.5],['ok','Wiem',1]].map(([r,t,w],i)=>`<button data-r="${r}">${romb(w,c.o.g?c.o.g.k:C[2],i)}${t}<small>${kiedy(c,r)}</small></button>`).join('')}</div>`;
 h+=`<div class="rzad">${s.undo?`<button class="lnk" id="un">Cofnij ostatnią ocenę</button>`:'<span></span>'}${!s.flip&&c.h&&!s.hint?'<button class="lnk" id="hb">Podpowiedź</button>':''}</div>${s.undo&&!s.flip&&LINIA()&&!s.undo.byla&&s.undo.c.o.box?Linia.ruch(s.undo.box||0,s.undo.c.o.box):''}${!s.flip&&s.hint?`<div class="hint"><span class="htx">${esc(c.h)}</span></div>`:''}`;
 $('tr').innerHTML=h;math($('tr'));
 const brak=()=>{if(!N)return false;const k=N.findIndex((_,j)=>!isFinite(numVal(s.wn[j])));if(k<0)return false;$('wnm').textContent='Wpisz liczbę w każdym polu, np. 3/8, -2,5 albo 3π/2.';$('wnm').classList.add('zle');document.querySelector(`[data-wn="${k}"]`).focus();return true};
 const pokaz=p=>{if(brak())return;s.pv=p;s.flip=true;karta()};
 if($('wa'))$('wa').oninput=e=>s.wa=e.target.value;
 qa('[data-wn]',e=>e.oninput=()=>{s.wn[+e.dataset.wn]=e.value;s.wa=s.wn.join('; ')});
 qa('#tr [data-p]',b=>b.onclick=()=>pokaz(+b.dataset.p));if($('od'))$('od').onclick=()=>pokaz(null);
 qa('[data-r]',b=>b.onclick=()=>ocen(b.dataset.r));
 if($('hb'))$('hb').onclick=()=>{s.hint=true;karta()};if($('un'))$('un').onclick=cofnij}
const zamaluj=c=>{const k=ses.K.cards.indexOf(c.o),p=k>=0&&document.querySelector(`#ok [data-k="${k}"]`);if(p){p.style.fill=barwa(c.o);const q=p.nextElementSibling;if(q&&q.classList.contains('wn'))q.dataset.b=c.o.box}};
function ocen(r){
 const s=ses,c=s.q[s.i],byla=!!s.first[c.id],B=backOf(c.b),G=lukaKarty(c,B),gl=gapLvl(c.id);let it=null;
 if(B.segs.length>=3){if(G)ls('gap|'+c.id,r==='ok'?(G+1>=Math.min(3,B.segs.length-1)?null:String(G+1)):String(G));else if(r!=='ok')ls('gap|'+c.id,'1')}
 s.undo={gl,total:s.total,dod:[],i:s.i,q:s.q.slice(),c,byla,r,rep:s.rep[c.id],pv:s.pv,wa:s.wa,wn:s.wn.slice(),box:c.o.box,next:c.o.next,zm:s.zm[c.id]};
 if(!byla){s.first[c.id]=r;const poza=pozaPlanem(c),nx=leitner(c,r,s.pv);
  it={id:c.id,r,sid:s.sid};if(poza)it.free=1;if(c._for)it.m='k';else if(s.tryb==='mix')it.m='m';else if(s.tryb==='again')it.m='r';
  if(c._n)it.v=c._v+1;if(s.pv!==null){it.p=s.pv;s.pc[c.id]=s.pv}if(s.wa.trim())it.w=1;if(G)it.g=G;
  zmienPend(p=>p.concat(it));s.od[c.id]=c.o.box||0;s.zm[c.id]=(POZ[nx.box]||0)>(POZ[c.o.box]||0);s.next=s.next||{};s.next[c.id]=nx.next;c.o.box=nx.box;c.o.next=nx.next;zamaluj(c)}
 s.undo.it=it;hold=it||null;if(doWyslania().length>=5)flush();
 // Nieznana karta wraca jeszcze w tej sesji (do 3 razy, po 3–6 innych), na serwer trafia tylko pierwsza ocena
 if(r==='bad'&&(s.rep[c.id]||0)<3){s.rep[c.id]=(s.rep[c.id]||0)+1;s.q.splice(Math.min(s.i+3+Math.floor(Math.random()*4),s.q.length),0,c)}
 // Po błędzie: karta pojęcia, od którego ta karta zależy (najwyżej dwie, każda raz w sesji)
 if(!byla&&r!=='ok'&&B.meta.pojecia){let n=0;B.meta.pojecia.split(/[,;\s]+/).forEach(id=>{const o=s.pula[id];if(!o||s.karty[id]||n>=2)return;const k=s.kop(o);k._for=c.f;s.karty[id]=k;s.undo.dod.push(id);s.q.splice(s.i+1+n,0,k);n++;s.total++})}
 s.i++;Object.assign(s,{flip:false,hint:false,pv:null,wa:'',wn:[]});if(window.qHaptic)qHaptic('tap');karta()}
function cofnij(){const s=ses,u=s.undo;if(!u)return;s.undo=null;hold=null;
 if(u.it){zmienPend(p=>p.filter(x=>!ta(x,u.it)));u.c.o.box=u.box;u.c.o.next=u.next;zamaluj(u.c)}
 if(!u.byla){delete s.first[u.c.id];delete s.pc[u.c.id];delete s.zm[u.c.id];delete s.od[u.c.id];if(s.next)delete s.next[u.c.id]}
 ls('gap|'+u.c.id,u.gl?String(u.gl):null);u.dod.forEach(id=>delete s.karty[id]);if(u.rep===undefined)delete s.rep[u.c.id];else s.rep[u.c.id]=u.rep;
 Object.assign(s,{total:u.total,q:u.q,i:u.i,flip:true,hint:false,pv:u.pv,wa:u.wa,wn:u.wn});karta()}
const calN=(c,p)=>c&&c[p]?c[p][0]+c[p][1]+c[p][2]:0;
const calHtml=c=>[2,1,0].map(p=>{const n=calN(c,p);return n?`<div class="cal"><span>${PWN[p]}</span><span class="cbar" role="img" aria-label="wiem ${c[p][2]}, prawie ${c[p][1]}, nie wiem ${c[p][0]}"><i class="b5" style="width:${100*c[p][2]/n}%"></i><i class="b3" style="width:${100*c[p][1]/n}%"></i><i class="b1" style="width:${100*c[p][0]/n}%"></i></span><span class="cn">wiem ${Math.round(100*c[p][2]/n)}%</span></div>`:''}).join('');
const lista=(L,f)=>`<ul class="lista">${L.slice(0,8).map(c=>`<li><i class="${f[c.id]==='bad'?'b1':'b3'}"></i><span>${esc(c.f)}</span></li>`).join('')}</ul>${L.length>8?`<p class="drob">i ${L.length-8} więcej</p>`:''}`;
function zamknij(){hold=null;const s=ses;ses=null;przesun.n=(przesun.n||0)+1;flush();return s}
function koniec(){
 const s=zamknij();if(!s)return;const ids=Object.keys(s.first),n=ids.length;if(!n){location.hash='karty';return}
 history.replaceState(null,'','#karty');
 const ile=r=>ids.filter(i=>s.first[i]===r).length,trud=ids.filter(i=>s.first[i]!=='ok').map(i=>s.karty[i]),zm=ids.filter(i=>s.zm[i]&&s.karty[i].o.g).map(i=>s.karty[i].o);
 const R={bad:0,almost:1,ok:2},cal=[[0,0,0],[0,0,0],[0,0,0]];ids.forEach(i=>{if(s.pc[i]!==undefined)cal[s.pc[i]][R[s.first[i]]]++});
 const chyb=ids.filter(i=>s.pc[i]===2&&s.first[i]!=='ok').map(i=>s.karty[i]),plan={};ids.forEach(i=>{const d=s.next&&s.next[i];if(d&&d>D.today){const k=dDiff(D.today,d);plan[k]=(plan[k]||0)+1}});
 const ru=[0,0,0,0];ids.forEach(i=>{const a=s.od[i],b=s.karty[i].o.box;ru[a===0?0:b>a?1:b===a?2:3]++});
 ekran(`<div class="kol"><div>${gora('Koniec serii','karty')}${plotno(s.K,figury(s.K)+zm.map(c=>`<path d="${c.g.p}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>`).join(''),'Mozaika po tej serii')}
 <p class="stan">${zm.length?`${zm.length} ${odm(zm.length,'kafelek nabrał','kafelki nabrały','kafelków nabrało')} barwy.`:'Kafelki zachowały swoją barwę.'}</p>
 <div class="pole3"><div><b>${ile('ok')}</b>wiem</div><div><b>${ile('almost')}</b>prawie</div><div><b>${ile('bad')}</b>nie wiem</div></div>
 <button class="go" id="bk">Wróć do mozaiki</button>${trud.length?`<button class="go d" id="ag">Powtórz teraz: ${kart(trud.length)}</button>`:''}</div>
 <div>${trud.length?`<h2>Do powtórzenia</h2>${lista(trud,s.first)}<p class="drob">Powtórka teraz nie przesuwa terminów. Zmienia je tylko odpowiedź „Nie wiem”.</p>`:''}
 ${calN(cal,0)+calN(cal,1)+calN(cal,2)?`<h2>Pewność a wynik</h2>${calHtml(cal)}${chyb.length?`<p class="mut" style="margin-top:12px">Przy ${chyb.length===1?'tej karcie':'tych kartach'} pewność była większa niż wynik:</p>${lista(chyb,s.first)}`:''}`:''}
 ${LINIA()?`<h2>Gdzie teraz leżą te karty</h2>${Linia.schody(Linia.rozklad(ids.map(i=>s.karty[i].o)),s.K.ivals)}<p class="stan">${[['Nowe w planie',0],['Dalej',1],['Bez zmian',2],['Z powrotem w pierwszym',3]].filter(x=>ru[x[1]]).map(x=>`${x[0]}: <b>${ru[x[1]]}</b>`).join(' · ')}</p>`:''}
 <h2>Kiedy wrócą te karty</h2><div class="plan">${Object.keys(plan).map(Number).sort((a,b)=>a-b).map(k=>`<span>${days(k)}: <b>${plan[k]}</b></span>`).join('')}</div></div></div>`,'karty');
 scrollTo(0,0);$('bk').onclick=e=>{e.preventDefault();vKarty();scrollTo(0,0)};document.querySelector('.top a').onclick=$('bk').onclick;
 if($('ag'))$('ag').onclick=()=>zacznij(s.S,'again',shuffle(trud.map(c=>c.o)))}

/* ---------- Czwórki i postępy ---------- */
function vCzworki(id){const Z=id&&Czworki.daj(id);
 if(Z){ekran(`<div class="ucz">${gora(Z.n,'czworki')}${Czworki.html(Z)}</div>`);Czworki.podlacz(Z,()=>ls('czw|'+Z.id,'1'));return}
 const L=Czworki.dla(P.map(S=>S.n));
 ekran(gora('Czwórki')+(L.length?`<p class="mut" style="margin:-4px 0 18px">Szesnaście kafelków, cztery ukryte grupy po cztery. Gra nie zmienia planu powtórek.</p><div class="gry">${L.map(z=>`<a class="gra" href="#czworki-${z.id}">${mot(z.mot)}<span><b>${z.n}</b><small>${z.o}</small>${ls('czw|'+z.id)?'<em>Rozwiązana</em>':''}</span></a>`).join('')}</div>`:'<p class="mut">Do Twoich przedmiotów nie ma jeszcze zagadek.</p>'),'czworki')}
function vPostepy(){
 const c=D.cal,ma=c&&calN(c,0)+calN(c,1)+calN(c,2)>=10,roz=(k,S)=>{const K=KS[S.n];if(K)return Linia.rozklad(K.cards.filter(x=>x.deck===k.name));const b=k.boxes||[0,0,0,0,0];return[k.n-b.reduce((a,x)=>a+x,0),...b]},iv=CFG.ivals||[1,2,4,8,16];
 ekran(gora('Postępy')+`<div class="kol"><div>${P.map(S=>`<h2>${esc(S.n)}</h2>${Linia.schody(S.czesci.map(x=>roz(x.k,S)).reduce((a,b)=>a.map((v,i)=>v+b[i])),iv)}<p class="stan" style="margin-bottom:10px">Liczba kart w każdym pudełku. <a class="lnk" href="#plan">Jak to działa</a></p>${S.czesci.map((x,i)=>{const[m,t]=czesc(S.n,x.cz,i),n=roz(x.k,S),z=n[4]+n[5];return`<div class="wrs">${mot(m,t?undefined:i)}<span><b>${esc(x.cz)}${t?', '+t.charAt(0).toLowerCase()+t.slice(1):''}</b><small class="mut">${z} z ${x.k.n} w pełnej barwie</small>${Linia.pasek(n)}</span></div>`}).join('')}`).join('')}</div>
 <div>${ma?`<h2>Pewność a wynik w ostatnich 30 dniach</h2>${calHtml(c)}<p class="drob">Pasek pokazuje, jak wypadły odpowiedzi przy danej pewności: wiem, prawie, nie wiem.</p>`:''}
 <h2>Sposób nauki</h2><label class="opt"><input type="checkbox" id="pwo"${CONF()?' checked':''}><span>Przed odsłonięciem odpowiedzi oceniam, jak dobrze ją znam.</span></label>
 <label class="opt"><input type="checkbox" id="wpo"${WRITE()?' checked':''}><span>Przy kartach rachunkowych wpisuję wynik przed odsłonięciem.</span></label>
 <label class="opt"><input type="checkbox" id="lpo"${LINIA()?' checked':''}><span>Przy kartach widzę linię pudełek.</span></label>
 ${PG?'<h2>Podgląd prowadzącego</h2><p>Barwy i liczby w tym podglądzie znikną po odświeżeniu strony.</p><a class="go d" href="../../fiszki/#admin">Panel Fiszek</a><button class="go d" id="ku">Zaloguj na konto uczestnika</button></div></div>':`<h2>Konto</h2><p>${esc(D.name)}</p>${odswPend().length?`<p class="drob">Odpowiedzi czekające na zapis: ${pend.length}</p>`:''}<button class="go d" id="lo">Wyloguj</button></div></div>`}`,'postepy');
 $('pwo').onchange=e=>ls('pw',e.target.checked?null:'0');$('lpo').onchange=e=>ls('lp',e.target.checked?null:'0');$('wpo').onchange=e=>ls('wp',e.target.checked?null:'0');
 if(PG){$('ku').onclick=zPodgladu;return}
 $('lo').onclick=()=>{$('lo').disabled=true;flush().then(()=>wyloguj())}}

function vPlan(){const K=Object.values(KS)[0],iv=(K&&K.ivals)||CFG.ivals||[1,2,4,8,16];ekran(`<div class="planp">${gora('Jak działa plan','karty')}${Linia.strona(iv,CFG.newMax||20)}<a class="go" href="#karty">Wróć do kart</a></div>`,'karty');Linia.podlacz(iv)}

// Budynek QUOZ: w środkowym oknie jest mozaika studenta (gdy karty nie są wczytane, przykładowa)
function vBudynek(){const S=P[cur],K=S&&KS[S.n],F=K?null:penrose(70),w=K?K.w:Math.max(...F.map(x=>Math.hypot(...x.c)))+8;
 const moz=`<svg viewBox="${-w} ${-w} ${2*w} ${2*w}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${K?figury(K,wybrane(S)):F.map((x,i)=>`<path d="${x.p}" fill="${odcien(x.k,1+i*7%5)}" stroke="#101436" stroke-width="2"/>`).join('')}</svg>`;
 Budynek.wyjscie();ekran(Budynek.strona(moz,SM()));Budynek.podlacz()}

/* ---------- Trasa ---------- */
const trasaKarty=()=>!/^#(czworki|postepy|nauka|plan|budynek)/.test(location.hash);
function trasa(){const h=location.hash.slice(1);
 if(h==='admin'){location.replace('../../fiszki/#admin');return}
 if(PG?!D:!ls('name')){prow()&&!/[?&]k=/.test(location.search)?podglad():logowanie('');return}
 if(ses&&h!=='nauka')zamknij();
 if(!D){start();return}
 if(h==='budynek'&&Budynek.wl){vBudynek();return}
 const y=Budynek.powrot();scrollTo(0,0);if(h==='nauka')vNauka();else if(/^czworki/.test(h))vCzworki(h.slice(8));else if(h==='postepy')vPostepy();else if(h==='plan')vPlan();else{vKarty();if(y)scrollTo(0,y)}}
addEventListener('hashchange',trasa);
// Powrót do strony następnego dnia: nowy plan powtórek z serwera
document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible'&&D&&!ses&&new Date().toLocaleDateString('sv-SE',{timeZone:'Europe/Warsaw'})!==D.today){D=null;trasa()}});
addEventListener('keydown',e=>{if(!ses||location.hash!=='#nauka'||e.ctrlKey||e.metaKey||e.altKey)return;if(e.target.tagName==='INPUT'){if(e.key==='Enter'||e.key==='Escape')e.target.blur();return}
 const b='123'.indexOf(e.key);if(b>=0&&e.key.length===1){const x=document.querySelectorAll('#tr .oc button')[b];if(x)x.click()}else if((e.key===' '||e.key==='Enter')&&$('od')&&e.target.tagName!=='BUTTON'){e.preventDefault();$('od').click()}});
get('action=config').then(d=>{if(d&&d.ok)CFG=d}).catch(()=>{}).then(trasa);
})();

// Przejście z Fiszek do QUOZ (wybór właściciela z 2027-01-02): mozaika studenta okazuje się witrażem, obraz oddala się, widać gmach
// wzorowany na Politechnice Gdańskiej (nowy/narzedzia/gmach.py), a gmach przenika w stronę z pokojami QUOZ. Nazwy i adresy pokojów są tylko tutaj.
const Budynek=(()=>{
 // Wyłączone do czasu, aż powstanie prawdziwa strona główna QUOZ (ustalenie z 2027-01-02). Włączenie: WLACZONE=true; testy i podgląd ustawiają window.QUOZ_GMACH.
 const WLACZONE=false,wl=WLACZONE||!!window.QUOZ_GMACH;
 const BAZA='../../';   // położenie pozostałych modułów względem tej strony
 // [nazwa, adres, rysunek Smart (smart.js), ilustracja Galerii (nowy/ilu/)]
 const POKOJE=[['Quiz','v2/','gwiazda','quiz'],['Impostor','impo/','hiperboloida','impo'],['Głosowanie','v2/?glosowanie','fale','glos'],['Pytania','pytania/','struny','pyt'],
  ['Impreza','impreza/','slonce','impr'],['Matura','matura/','rozeta','mat'],['Kółko','kolo/','trojkaty','kolo'],['Kolokwium','test/','kostki','test']];
 const gmach=()=>`gmach-${/jasn/.test(document.documentElement.dataset.tlo||'')?'dzien':'zmierzch'}.webp?v=2`;
 const IKONA='<svg width="44" height="44" viewBox="0 0 44 44" aria-hidden="true"><path d="M3 43V23h5v-5q6 0 6-7h3a5 5 0 0 1 10 0h3q0 7 6 7v5h5v20z" fill="#b0452f"/><path d="M3 23h38M8 18h28M3 39h38" stroke="#f0dcb4" stroke-width="2"/><circle cx="22" cy="28" r="8.500" fill="#12132e" stroke="#f0dcb4" stroke-width="2.500"/><path d="M22 21.500l3.700 4.500-3.700 2.500-3.700-2.500z" fill="#ffcf54"/><path d="M17.500 27.500l4 2v4.500l-4.500-2.500z" fill="#17a08f"/><path d="M26.500 27.500l-4 2v4.500l4.500-2.500z" fill="#ee553d"/></svg>';
 // Obraz wczytuje się razem z ekranem kart, żeby był gotowy, zanim zacznie się ruch
 const wejscie=()=>{if(!wl)return'';new Image().src=gmach();return`<a class="dobud" href="#budynek">${IKONA}<span><b>Fiszki są częścią QUOZ</b><small>Zobacz cały budynek</small></span></a>`};
 const obraz=(x,smart)=>smart?`<svg viewBox="0 0 100 100" aria-hidden="true">${SMART[x[2]]()}</svg>`:`<img src="${BAZA}nowy/ilu/${x[3]}.webp?v=1" alt="">`;
 const strona=(mozaika,smart)=>`<div class="bud" id="bud"><div class="sce" id="sce"><div class="gma" id="gma"><img src="${gmach()}" alt=""><a class="wit" id="wit" href="#karty" aria-label="Fiszki, wróć do kart">${mozaika}</a></div></div>
  <div class="hol" id="hol"><h1>QUOZ</h1><p>Witraż w gmachu to Twoje Fiszki.</p><nav class="pok" aria-label="Pokoje QUOZ">${POKOJE.map(x=>`<a href="${BAZA+x[1]}"><i>${obraz(x,smart)}</i>${x[0]}</a>`).join('')}</nav>
  <p class="drob">Do gier i zajęć wchodzi się z kodem od prowadzącego.</p></div><div class="wro"><a class="go" href="#karty">Wróć do Fiszek</a></div></div>`;
 // Ruch: witraż zaczyna w miejscu mozaiki z ekranu kart. Przy ograniczeniu ruchu wszystko pokazuje się od razu.
 const spokoj=()=>matchMedia('(prefers-reduced-motion:reduce)').matches||!Element.prototype.animate,$=i=>document.getElementById(i);
 let skad=null,trwa=false;   // położenie mozaiki i przewinięcie ekranu kart, do powrotu w to samo miejsce
 const koniec=a=>a.finished.catch(()=>{});
 function duch(e){if(spokoj())return;const r=e.getBoundingClientRect(),d=e.cloneNode(true);d.querySelectorAll('[id]').forEach(x=>{if(x.tagName!=='clipPath')x.removeAttribute('id')});
  d.removeAttribute('id');d.inert=true;d.setAttribute('aria-hidden','true');d.classList.add('duch');Object.assign(d.style,{position:'fixed',left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px',margin:0});
  document.body.append(d);koniec(d.animate({opacity:[1,0]},{duration:420,easing:'ease-out',fill:'forwards'})).then(()=>d.remove())}
 const zblizenie=()=>{const o=$('wit').getBoundingClientRect(),k=$('gma').getBoundingClientRect(),s=skad.h/o.height;
  return`translate(${skad.x+skad.w/2-k.left-s*(o.left+o.width/2-k.left)}px,${skad.y+skad.h/2-k.top-s*(o.top+o.height/2-k.top)}px) scale(${s})`};
 // naprzód: gmach się oddala, a pokoje wyłaniają się pod koniec ruchu; wstecz: odwrotnie i szybciej
 const ruch=(naprzod)=>{const b=$('bud'),z=zblizenie(),T=naprzod?1900:1050;b.classList.add('jedzie');
  const A=[$('gma').animate({transform:naprzod?[z,'none']:['none',z]},{duration:T,easing:'cubic-bezier(.55,0,.15,1)',fill:'forwards'})];
  ['hol',null].forEach(i=>{const e=i?$(i):b.querySelector('.wro');A.push(naprzod?e.animate({opacity:[0,1],transform:['translateY(26px)','none']},{duration:800,delay:1050,easing:'ease-out',fill:'both'}):e.animate({opacity:[1,0]},{duration:260,fill:'forwards'}))});
  return Promise.all(A.map(koniec)).then(()=>{if(naprzod)A.forEach(a=>a.cancel());b.classList.remove('jedzie');return A})};
 // Wywoływane przed narysowaniem budynku, gdy na ekranie są jeszcze karty
 function wyjscie(){const m=$('m'),o=m.querySelector('.kol .obraz');skad=null;if(!o)return;
  const r=o.getBoundingClientRect();skad={x:r.left,y:r.top,w:r.width,h:r.height,prz:scrollY};duch(m)}
 function podlacz(){
  trwa=false;if(skad&&!spokoj())ruch(true);
  document.querySelectorAll('#bud a[href="#karty"]').forEach(a=>a.onclick=e=>{if(!skad||spokoj())return;e.preventDefault();if(trwa)return;trwa=true;const b=$('bud');b.getAnimations({subtree:true}).forEach(x=>x.finish());
   b.scrollTo(0,0);ruch(false).then(()=>{if($('bud')!==b)return;duch($('sce'));a.onclick=null;a.click()})})}
 const powrot=()=>{const y=skad?skad.prz:0;skad=null;return y};
 return{wl,wejscie,strona,wyjscie,podlacz,powrot}})();

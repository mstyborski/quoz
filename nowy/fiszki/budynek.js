// Przejście z Fiszek do QUOZ (wybór właściciela z 2027-01-02: „Okno w kamienicy”): mozaika okazuje się oknem,
// obraz oddala się i widać cały budynek z pokojami. Wspólne nazwy i adresy pokojów są tylko tutaj.
const Budynek=(()=>{
 const BAZA='../../';   // położenie pozostałych modułów względem tej strony
 // [nazwa, adres, rysunek Smart (smart.js), ilustracja Galerii (nowy/ilu/)]; Fiszki są w środkowym oknie
 const POKOJE=[['Quiz','v2/','gwiazda','quiz'],['Impostor','impo/','hiperboloida','impo'],['Głosowanie','v2/?glosowanie','fale','glos'],
  ['Pytania','pytania/','struny','pyt'],null,['Impreza','impreza/','slonce','impr'],
  ['Matura','matura/','rozeta','mat'],['Kółko','kolo/','trojkaty','kolo'],['Kolokwium','test/','kostki','test']];
 const IKONA='<svg width="40" height="42" viewBox="0 0 40 42" aria-hidden="true"><path d="M8 2h24l6 10H2z" fill="var(--b-da)"/><path d="M4 12h32v30H4z" fill="var(--b-mu)"/><path d="M8 16h6v8H8zM26 16h6v8h-6zM8 29h6v8H8zM17 29h6v13h-6zM26 29h6v8h-6z" fill="var(--b-ok)"/><path d="M16.5 15h7v10h-7z" fill="#ffcf54" stroke="#fff" stroke-width="2"/></svg>';
 const wejscie=()=>`<a class="dobud" href="#budynek">${IKONA}<span><b>Pokój w budynku QUOZ</b><small>Zobacz cały budynek</small></span></a>`;
 const obraz=(x,smart)=>smart?`<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${SMART[x[2]]()}</svg>`:`<img src="${BAZA}nowy/ilu/${x[3]}.webp?v=1" alt="">`;
 const strona=(mozaika,smart)=>`<div class="bud" id="bud"><div class="kam" id="kam"><h1 class="dach">QUOZ</h1><nav class="okna" aria-label="Pokoje w budynku QUOZ">${POKOJE.map(x=>x?`<a class="okn" href="${BAZA+x[1]}"><i>${obraz(x,smart)}</i>${x[0]}</a>`:`<a class="okn tu" href="#karty" aria-label="Fiszki, jesteś tutaj"><i id="tuo">${mozaika}</i>Fiszki</a>`).join('')}</nav>
  <div class="stopa"><p>Do gier i zajęć wchodzi się z kodem od prowadzącego.</p><a class="go" href="#karty">Wróć do Fiszek</a></div></div></div>`;
 // Ruch: okno Fiszek zaczyna w miejscu mozaiki z ekranu kart. Przy ograniczeniu ruchu wszystko pokazuje się od razu.
 const spokoj=()=>matchMedia('(prefers-reduced-motion:reduce)').matches||!Element.prototype.animate;
 let skad=null,trwa=false;   // położenie mozaiki i przewinięcie ekranu kart, do powrotu w to samo miejsce
 function duch(e){if(spokoj())return;const r=e.getBoundingClientRect(),d=e.cloneNode(true);d.querySelectorAll('[id]').forEach(x=>{if(x.tagName!=='clipPath')x.removeAttribute('id')});
  d.removeAttribute('id');d.inert=true;d.setAttribute('aria-hidden','true');d.classList.add('duch');Object.assign(d.style,{position:'fixed',left:r.left+'px',top:r.top+'px',width:r.width+'px',height:r.height+'px',margin:0});
  document.body.append(d);d.animate({opacity:[1,0]},{duration:380,easing:'ease-out',fill:'forwards'}).finished.catch(()=>{}).then(()=>d.remove())}
 const zblizenie=()=>{const o=document.getElementById('tuo').getBoundingClientRect(),k=document.getElementById('kam').getBoundingClientRect(),s=skad.h/o.height;
  return`translate(${skad.x+skad.w/2-k.left-s*(o.left+o.width/2-k.left)}px,${skad.y+skad.h/2-k.top-s*(o.top+o.height/2-k.top)}px) scale(${s})`};
 const ruch=(od,d,k)=>{const b=document.getElementById('bud'),e=document.getElementById('kam');b.classList.add('ruch');
  return e.animate({transform:[od,d]},{duration:k,easing:'cubic-bezier(.6,0,.2,1)',fill:'forwards'}).finished.catch(()=>{}).then(()=>b.classList.remove('ruch'))};
 // Wywoływane przed narysowaniem budynku, gdy na ekranie są jeszcze karty
 function wyjscie(){const m=document.getElementById('m'),o=m.querySelector('.kol .obraz');skad=null;if(!o)return;
  const r=o.getBoundingClientRect();skad={x:r.left,y:r.top,w:r.width,h:r.height,prz:scrollY};duch(m)}
 function podlacz(){
  if(skad&&!spokoj())ruch(zblizenie(),'none',1150);
  document.querySelectorAll('#bud a[href="#karty"]').forEach(a=>a.onclick=e=>{if(!skad||spokoj())return;e.preventDefault();if(trwa)return;trwa=true;
   ruch('none',zblizenie(),800).then(()=>{trwa=false;const b=document.getElementById('bud');if(!b)return;duch(b);a.onclick=null;a.click()})})}
 const powrot=()=>{const y=skad?skad.prz:0;skad=null;return y};
 return{wejscie,strona,wyjscie,podlacz,powrot}})();

// Wybór przedmiotu lub talii nad mozaiką (uwaga właściciela z 2027-01-02: belka przewijana w bok wracała na początek, a myszą nie dało się jej przesunąć).
// Nic nie przewija się w bok: do trzech krótkich nazw widać wszystkie obok siebie, a przy większej liczbie przycisk otwiera okno z listą wszystkich talii.
// Pozycja listy: {s: nazwa na przycisku, n: pełna nazwa, o: opis, r: rysunek}
const Talie=(()=>{
 const obok=L=>L.length<4&&L.every(x=>x.s.length<=[0,0,18,11][L.length]);
 const nazwa=x=>{const o=[x.n!==x.s?x.n:'',x.o].filter(Boolean).join(', ');return`<b>${esc(x.s)}</b>${o?`<small>${esc(o)}</small>`:''}`};
 const html=(L,i)=>L.length<2?'':obok(L)?`<div class="prz" role="group" aria-label="Przedmiot">${L.map((x,j)=>`<button data-p="${j}" aria-pressed="${j===i}">${esc(x.s)}</button>`).join('')}</div>`
  :`<button class="wtal" id="wtal" aria-haspopup="dialog"><span class="ob">${L[i].r}</span><span>${nazwa(L[i])}</span><em>Zmień</em></button>`;
 function podlacz(L,i,wybierz){
  document.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>wybierz(+b.dataset.p));
  const w=document.getElementById('wtal');if(!w)return;
  w.onclick=()=>{const d=document.createElement('dialog');d.className='talie';d.setAttribute('aria-labelledby','talh');
   d.innerHTML=`<header><h2 id="talh">Wybierz talię</h2><button class="kolko" aria-label="Zamknij"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header><div class="tal">${L.map((x,j)=>`<button data-t="${j}" aria-pressed="${j===i}"><span class="ob">${x.r}</span>${nazwa(x)}</button>`).join('')}</div>`;
   document.body.append(d);d.onclose=()=>d.remove();d.querySelector('.kolko').onclick=()=>d.close();d.onclick=e=>{if(e.target===d)d.close()};
   d.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{d.close();if(+b.dataset.t!==i){wybierz(+b.dataset.t);const n=document.getElementById('wtal');if(n)n.focus({preventScroll:true})}});
   d.showModal();const a=d.querySelector('[aria-pressed=true]');a.focus({preventScroll:true});a.scrollIntoView({block:'center'})}}
 return{html,podlacz}})();

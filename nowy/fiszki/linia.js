// Linia pudełek: gdzie w planie powtórek leżą karty (schody z licznikami, pasek, ruch jednej karty) oraz strona „Jak działa plan” (#plan).
// Liczby opisują wyłącznie miejsce kart w planie. Celowo nie ma tu liczby odpowiedzi dziennie, serii dni ani porównań z innymi osobami.
// Barwy pudełek: --p0…--p5 w fiszki.css.
const Linia=(()=>{
const K='#12132e',dni=d=>d===1?'1 dzień':d+' dni';
const strz=(id,k)=>`<marker id="${id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="${k}"/></marker>`;
// n[0] to karty jeszcze nierozpoczęte, n[1…5] to pudełka
const rozklad=L=>{const n=[0,0,0,0,0,0];L.forEach(c=>n[c.box||0]++);return n};
const opis=n=>`nowe ${n[0]}, `+[1,2,3,4,5].map(i=>`pudełko ${i}: ${n[i]}`).join(', ');
const schody=(n,iv)=>`<svg class="sch" viewBox="0 0 372 132" role="img" aria-label="Linia pudełek: ${opis(n)}">${n.map((x,i)=>{const X=3+i*62,h=i?34+i*13:34,y=112-h;
 return`<rect x="${X}" y="${y}" width="58" height="${h}" rx="11" fill="${i&&x?`var(--p${i})`:'none'}" stroke="${i?`var(--p${i})`:'var(--mut)'}" stroke-width="2"${i?'':' stroke-dasharray="5 4"'}/><text class="li" x="${X+29}" y="${y+24}" fill="${i&&x?K:x?'var(--ink)':'var(--mut)'}">${x}</text><text class="pod" x="${X+29}" y="129">${i?dni(iv[i-1]):'nowe'}</text>`}).join('')}</svg>`;
const pasek=(n,r)=>{const s=Math.max(1,r||n.reduce((a,b)=>a+b));return`<span class="pasek" role="img" aria-label="${opis(n)}">${[1,2,3,4,5].map(i=>n[i]?`<i style="width:${100*n[i]/s}%;background:var(--p${i})"></i>`:'').join('')}</span>`};
// Ruch ostatnio ocenionej karty: pięć pudełek na linii i kafelek, który przechodzi na nowe miejsce
const ruch=(a,b)=>{const x=i=>12+(i-1)*26,t=a===0?`nowa karta weszła do pudełka ${b}`:a===b?`pudełko ${b}, bez zmian`:`z pudełka ${a} do ${b}`;
 return`<span class="ruch"><svg viewBox="0 0 128 26" role="img" aria-label="Poprzednia karta: ${t}"><path d="M12 13H116" stroke="var(--pl2)" stroke-width="3"/>${[1,2,3,4,5].map(i=>`<circle cx="${x(i)}" cy="13" r="${i===b?11:6}" fill="var(--p${i})"/>`).join('')}<path class="idz" style="--od:${(Math.max(1,a)-b)*26}px" d="M${x(b)} 6l7 7-7 7-7-7z" fill="${K}"/></svg><small>${t.charAt(0).toUpperCase()+t.slice(1)}</small></span>`};

/* Strona „Jak działa plan” */
const sesja=m=>`<svg class="sxm" viewBox="0 0 380 330" role="img" aria-label="Karty do powtórki i najwyżej ${m} nowych tworzą serię, a ocena wyznacza następny termin każdej karty"><defs>${strz('ms','var(--ink)')}</defs>
<rect x="6" y="6" width="176" height="76" rx="20" fill="var(--p5)"/><rect x="198" y="6" width="176" height="76" rx="20" fill="var(--p2)"/><rect x="70" y="124" width="240" height="66" rx="20" fill="#fbefd5"/><rect x="70" y="240" width="240" height="80" rx="20" fill="var(--p3)"/>
<g stroke="var(--ink)" stroke-width="2.4" fill="none"><path d="M94 82C94 104 130 100 140 120" marker-end="url(#ms)"/><path d="M286 82C286 104 250 100 240 120" marker-end="url(#ms)"/><path d="M190 190V236" marker-end="url(#ms)"/><path d="M70 280H36V90" marker-end="url(#ms)" stroke-dasharray="6 5"/></g>
<g text-anchor="middle" fill="${K}" font-size="15"><text class="b" x="94" y="38">Do powtórki</text><text x="94" y="61">termin dziś lub minął</text><text class="b" x="286" y="38">Nowe</text><text x="286" y="61">najwyżej ${m} w serii</text><text class="b" x="190" y="152">Seria</text><text x="190" y="175">odpowiedź i ocena</text><text class="b" x="190" y="273">Następny termin</text><text x="190" y="297">osobny dla każdej karty</text></g></svg>`;
function pudla(iv,b){let s=`<defs>${strz('mw','var(--wie)')}${strz('mn','var(--nie)')}</defs>`;
 iv.forEach((d,i)=>{const x=6+i*74,h=56+i*34,y=262-h;
  s+=`<rect x="${x}" y="${y}" width="72" height="${h}" rx="12" fill="var(--p${i+1})"/><text class="b" x="${x+36}" y="${y+27}" text-anchor="middle" style="font-size:21px" fill="${K}">${i+1}</text><text x="${x+36}" y="${y+46}" text-anchor="middle" font-size="14" fill="${K}">${dni(d)}</text>`;
  if(i<4)s+=`<path d="M${x+34} ${y-6}C${x+36} ${y-34} ${x+72} ${y-54} ${x+98} ${y-40}" fill="none" stroke="var(--wie)" stroke-width="3" marker-end="url(#mw)"/>`});
 const h=56+(b-1)*34;
 return`<svg class="sxm" viewBox="0 30 380 290" role="img" aria-label="Pięć pudełek z przerwami ${iv.join(', ')} dni. Karta leży w pudełku ${b}.">${s}<path d="M338 266C330 306 60 306 44 270" fill="none" stroke="var(--nie)" stroke-width="3" marker-end="url(#mn)"/><text class="b" x="191" y="316" text-anchor="middle" style="font-size:15px" fill="var(--nie)">Nie wiem: z każdego pudełka do pierwszego</text><text class="b" x="10" y="78" fill="var(--wie)">Wiem: o jedno wyżej</text>
 <g class="kartka" style="transform:translate(${6+(b-1)*74+36}px,${262-h-20}px)"><rect x="-21" y="-15" width="42" height="30" rx="6" fill="#fffaf0" stroke="${K}" stroke-width="2"/><path d="M0-8L8 0L0 8L-8 0Z" fill="#e8402a"/></g></svg>`}
// Przykład policzony funkcjami serwera (examNext, leitner) dla przerw 1, 2, 4, 8, 16; przy innych przerwach strona go nie pokazuje
const PRZ=[[1,'ok',2,'Nowa karta, od razu drugie pudełko. Wraca za 2 dni.'],[3,'ok',3,'Trzecie pudełko. Wraca za 4 dni.'],[7,'bad',1,'Pomyłka, więc pierwsze pudełko. Wraca w tej samej serii i jutro.'],[8,'ok',2,'Drugie pudełko. Wraca za 2 dni.'],[10,'almost',2,'Pudełko bez zmian. Wraca jutro.'],[11,'ok',3,'Trzecie pudełko. Wraca za 4 dni.'],[15,'ok',4,'Czwarte pudełko. Zwykły termin wypadłby po kolokwium, więc karta wraca 17. dnia.'],[17,'ok',5,'Ostatnia powtórka przed kolokwium, piąte pudełko.']];
const NZ={ok:'Wiem',almost:'Prawie',bad:'Nie wiem'},FZ={ok:'var(--ok)',almost:'var(--mid)',bad:'var(--bad)'};
function przyklad(){const X=d=>40+(d-1)*17.6,Y=b=>196-(b-1)*40;let o='',q='';
 for(let b=1;b<6;b++)o+=`<path d="M34 ${Y(b)}H374" stroke="var(--pl2)" stroke-width="1.5"/><text class="b" x="16" y="${Y(b)+5}" text-anchor="middle" style="font-size:15px" fill="var(--ink)">${b}</text>`;
 o+=`<path d="M${X(19)} 26V208" stroke="var(--ac)" stroke-width="3" stroke-dasharray="6 4"/><text class="b" x="${X(19)}" y="16" text-anchor="end" dx="18" style="font-size:14px" fill="var(--ac)">kolokwium</text>`;
 PRZ.forEach(([d,,b],i)=>q+=i?`H${X(d)}V${Y(b)}`:`M${X(d)} ${Y(b)}`);o+=`<path d="${q}H${X(19)}" fill="none" stroke="var(--ink)" stroke-width="2.6" stroke-linejoin="round"/>`;
 PRZ.forEach(([d,r,b])=>o+=`<circle cx="${X(d)}" cy="${Y(b)}" r="8" fill="${FZ[r]}" stroke="${K}" stroke-width="2"/>`);
 [1,3,7,10,15,19].forEach(d=>o+=`<text x="${X(d)}" y="228" text-anchor="middle" font-size="14" fill="var(--ink)">${d}</text>`);
 return`<h2>Jedna karta dzień po dniu</h2><div class="dwk"><svg class="sxm" viewBox="0 0 380 236" role="img" aria-label="Pudełko przykładowej karty w kolejnych dniach przed kolokwium">${o}<text x="4" y="16" font-size="14" fill="var(--ink)">pudełko</text></svg>
 <ol class="dz">${PRZ.map(([d,r,,t])=>`<li><b>${d}. dzień</b><span><em class="o-${r}">${NZ[r]}</em> ${t}</span></li>`).join('')}</ol></div>`}
function strona(iv,nowe){return`<p class="wst">Karta wraca coraz rzadziej, dopóki ją znasz. Po pomyłce wraca następnego dnia. Przed kolokwium przypomina się jeszcze raz.</p>
<div class="dwk"><div><h2>Co czeka danego dnia</h2><p>„Ucz się” zbiera karty z wybranych części: te, których termin nadszedł, i trochę nowych. Pozostałe czekają na swój dzień.</p><p>Do planu liczy się pierwsza odpowiedź w serii. Karta z oceną „Nie wiem” wraca jeszcze w tej samej serii, najwyżej trzy razy, żeby ją utrwalić.</p></div>${sesja(nowe)}</div>
<h2>Jak ocena przesuwa kartę</h2><div class="dwk"><div><p>Karta leży w jednym z pięciu pudełek. Im wyższe pudełko, tym dłuższa przerwa do następnej powtórki. Oceń kartę na rysunku i zobacz, dokąd trafi.</p>
<div class="oce" id="proba"><button data-o="bad">Nie wiem</button><button data-o="almost">Prawie</button><button data-o="ok">Wiem</button></div><p class="stan" id="wynik" role="status">Karta leży w pierwszym pudełku.</p>
<p>„Prawie” zostawia kartę w tym samym pudełku i przypomina ją jutro. Nowa karta z oceną „Wiem” trafia od razu do drugiego pudełka. Jeśli przed odsłonięciem wybierzesz „Zgaduję”, to nawet „Wiem” liczy się jak „Prawie”.</p></div><div id="pudla">${pudla(iv,1)}</div></div>
<div class="termin"><h2>Kolokwium</h2><p>Dzień i zakres kolokwium wpisuje prowadzący. Nie musisz niczego ustawiać. Jeśli powtórka wypadłaby po kolokwium albo tuż przed nim, karta wróci wcześniej, w jednym z trzech ostatnich dni. Karty rozkładają się na te dni, żeby nie przyszły wszystkie naraz.</p></div>
${iv.join()==='1,2,4,8,16'?przyklad():''}
<h2>O czym warto pamiętać</h2><p><b>Nowe karty najlepiej zacząć co najmniej dwa tygodnie przed kolokwium.</b> Plan pilnuje tylko tych, które już znasz choć z jednej serii.</p>
<p><b>Oceniaj według tego, co naprawdę pamiętasz.</b> Karta z pierwszego pudełka wróci już jutro i szybko ją poprawisz. Karta, która trafiła wysoko na wyrost, wróci za późno.</p>
<p><b>„Wszystkie karty” służą dodatkowemu ćwiczeniu.</b> „Wiem” i „Prawie” nie zmieniają wtedy terminu karty, która jest już w planie. Zmienia go tylko „Nie wiem”.</p>
<p class="mut">Liczby na linii pudełek widzisz przy swoich kartach i nikt nie układa z nich rankingu. Prowadzący widzi postępy poszczególnych osób w swoim panelu. Linię przy kartach możesz wyłączyć w Postępach.</p>`}
function podlacz(iv){let b=1;document.querySelectorAll('#proba button').forEach(x=>x.onclick=()=>{const o=x.dataset.o,z=b;b=o==='ok'?Math.min(5,b+1):o==='bad'?1:b;const s=document.getElementById('pudla'),g=s.querySelector('.kartka'),d=document.createElement('div');d.innerHTML=pudla(iv,b);
  const n=d.querySelector('.kartka').getAttribute('style');g.setAttribute('style',n);s.firstElementChild.setAttribute('aria-label',d.firstElementChild.getAttribute('aria-label'));
  const k=o==='almost'?1:iv[b-1];document.getElementById('wynik').textContent=`Pudełko ${b}${b===z?', bez zmian':''}. Karta wróci ${k===1?'jutro':'za '+k+' dni'}.`})}
return{rozklad,schody,pasek,ruch,strona,podlacz}})();

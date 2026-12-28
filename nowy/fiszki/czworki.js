// Czwórki: szesnaście kafelków, cztery grupy po cztery. Zagadka widoczna jest u osoby, która ma w Fiszkach jej przedmiot (pole p).
// g: [nazwa grupy, cztery kafelki, zdanie wyjaśnienia]. Kafelek może pasować tylko do jednej grupy; wyniki sprawdza tests/czworki_test.py.
const ZAG=[
{id:'calki',p:'analiza matematyczna 3',mot:'fubini',n:'Cztery wartości',o:'Całki, pola i długości, które łatwo pomylić.',opis:'Znajdź cztery grupy po cztery kafelki o tej samej wartości.',g:[
 ['Równe $\\tfrac12$',['$\\int_0^1 x\\,\\mathrm dx$','$\\int_0^\\infty\\! xe^{-x^2}\\mathrm dx$','$\\int_{[0,1]^2}\\! x\\,\\mathrm d(x,y)$','pole trójkąta o bokach $1,1,\\sqrt2$'],'W drugiej całce pomaga podstawienie $u=x^2$, w trzeciej twierdzenie Fubiniego.'],
 ['Równe $1$',['$\\int_0^\\infty\\! e^{-x}\\,\\mathrm dx$','$\\int_1^\\infty\\!\\frac{\\mathrm dx}{x^2}$','$\\int_0^{\\pi/2}\\!\\cos x\\,\\mathrm dx$','$\\sum_{n\\ge1}2^{-n}$'],'Szereg zaczyna się od $n=1$. Z wyrazem $n=0$ miałby sumę $2$.'],
 ['Równe $\\pi$',['$\\int_{-\\infty}^{\\infty}\\!\\frac{\\mathrm dx}{1+x^2}$','$\\Gamma(\\tfrac12)^2$','$\\int_0^{\\pi}\\!2\\sin^2\\!x\\,\\mathrm dx$','pole koła o promieniu 1'],'Równość $\\Gamma(\\tfrac12)=\\sqrt\\pi$ wynika z całki Gaussa.'],
 ['Równe $2\\pi$',['długość okręgu o promieniu 1','pole półsfery o promieniu 1','pole elipsy o półosiach 1 i 2','$\\int_0^{2\\pi}\\!2\\sin^2\\!x\\,\\mathrm dx$'],'Pole elipsy o półosiach $a$, $b$ jest równe $\\pi ab$, a pole całej sfery jednostkowej $4\\pi$.']]},
{id:'wymiar',p:'analiza matematyczna 3',mot:'styczna',n:'Jaki to zbiór?',o:'Punkty, krzywe, powierzchnie i bryły w przestrzeni.',opis:'Każdy kafelek opisuje podzbiór przestrzeni $\\mathbb R^3$. Połącz zbiory tego samego rodzaju.',g:[
 ['Punkt',['$\\begin{gathered}x^2+y^2\\\\[-2pt]{}+z^2=0\\end{gathered}$','$\\begin{gathered}x^2+y^2+z^2\\\\[-2pt]=2z-1\\end{gathered}$','$\\begin{gathered}|x|+|y|\\\\[-2pt]{}+|z|=0\\end{gathered}$','$\\begin{gathered}x=1,\\ y=2,\\\\[-2pt]z=3\\end{gathered}$'],'Drugie równanie to $x^2+y^2+(z-1)^2=0$, spełnia je tylko punkt $(0,0,1)$.'],
 ['Krzywa',['$\\begin{gathered}x^2+y^2=1,\\\\[-2pt]z=0\\end{gathered}$','$x=y=z$','$(\\cos t,\\sin t,t)$','$\\begin{gathered}x^2+y^2\\\\[-2pt]{}+z^2=4,\\\\[-2pt]z=1\\end{gathered}$'],'Dwa niezależne równania w $\\mathbb R^3$ zostawiają jeden wymiar. Ostatni zbiór to okrąg o promieniu $\\sqrt3$.'],
 ['Powierzchnia',['$z=x^2+y^2$','$x^2+y^2=1$','$\\begin{gathered}x^2+y^2\\\\[-2pt]{}+z^2=4\\end{gathered}$','$\\begin{gathered}x+y\\\\[-2pt]{}+z=1\\end{gathered}$'],'Równanie $x^2+y^2=1$ nie ogranicza $z$, więc w $\\mathbb R^3$ opisuje walec.'],
 ['Bryła',['$\\begin{gathered}x^2+y^2\\\\[-2pt]{}\\le z\\le1\\end{gathered}$','$\\begin{gathered}x^2+y^2\\\\[-2pt]{}+z^2\\le1\\end{gathered}$','$[0,1]^3$','$\\begin{gathered}|x|+|y|\\\\[-2pt]{}+|z|\\le1\\end{gathered}$'],'Nierówności nieostre wycinają zbiory o niepustym wnętrzu: wycinek paraboloidy, kulę, sześcian i ośmiościan.']]},
{id:'wyznacznik',p:'analiza matematyczna 3',mot:'odwracanie',n:'Ile razy większe pole?',o:'Odwzorowania liniowe płaszczyzny i moduł wyznacznika.',opis:'Każda macierz zadaje odwzorowanie liniowe płaszczyzny. Połącz te, które zmieniają pole tyle samo razy.',g:[
 ['Pole równe $0$',['$\\begin{pmatrix}1&2\\\\2&4\\end{pmatrix}$','$\\begin{pmatrix}1&1\\\\1&1\\end{pmatrix}$','$\\begin{pmatrix}0&1\\\\0&0\\end{pmatrix}$','$\\begin{pmatrix}2&-2\\\\-1&1\\end{pmatrix}$'],'Obraz płaszczyzny leży na prostej, bo kolumny są liniowo zależne.'],
 ['Pole bez zmian',['$\\begin{pmatrix}1&5\\\\0&1\\end{pmatrix}$','$\\begin{pmatrix}0&-1\\\\1&0\\end{pmatrix}$','$\\begin{pmatrix}2&1\\\\1&1\\end{pmatrix}$','$\\begin{pmatrix}0&1\\\\1&0\\end{pmatrix}$'],'Pierwsza macierz to ścinanie, druga to obrót. Ostatnia ma wyznacznik $-1$: zmienia orientację, pola nie zmienia.'],
 ['Pole $2$ razy większe',['$\\begin{pmatrix}1&1\\\\-1&1\\end{pmatrix}$','$\\begin{pmatrix}2&0\\\\0&1\\end{pmatrix}$','$\\begin{pmatrix}3&1\\\\1&1\\end{pmatrix}$','$\\begin{pmatrix}0&2\\\\1&0\\end{pmatrix}$'],'Pierwsza macierz to obrót o $-45^\\circ$ złożony z jednokładnością o skali $\\sqrt2$.'],
 ['Pole $3$ razy większe',['$\\begin{pmatrix}2&1\\\\1&2\\end{pmatrix}$','$\\begin{pmatrix}3&0\\\\7&1\\end{pmatrix}$','$\\begin{pmatrix}1&-1\\\\2&1\\end{pmatrix}$','$\\begin{pmatrix}1&2\\\\2&1\\end{pmatrix}$'],'Liczy się moduł wyznacznika, dlatego ostatnia macierz o wyznaczniku $-3$ też należy do tej grupy.']]},
{id:'promien',p:'analiza rzeczywista i zespolona',mot:'kolo',n:'Promień zbieżności',o:'Szeregi potęgowe o podobnych wyrazach i różnych promieniach.',opis:'Każdy kafelek to wyraz ogólny szeregu potęgowego. Połącz szeregi o tym samym promieniu zbieżności.',g:[
 ['Promień $R=0$',['$n!\\,z^n$','$n^n z^n$','$2^{n^2}z^n$','$\\dfrac{(2n)!}{n!}z^n$'],'Ciąg $\\sqrt[n]{|a_n|}$ jest nieograniczony, więc szereg jest zbieżny tylko w zerze.'],
 ['Promień $R=1$',['$z^n$','$\\dfrac{z^n}{n^2}$','$n^5z^n$','$z^{n!}$'],'Czynnik potęgowy $n^k$ nie zmienia promienia, bo $\\sqrt[n]{n}\\to1$.'],
 ['Promień $R=2$',['$\\dfrac{z^n}{2^n}$','$\\dfrac{n\\,z^n}{2^n}$','$\\dfrac{z^n}{2^n+1}$','$\\dfrac{z^{2n}}{4^n}$'],'W ostatnim szeregu warunek $|z|^2<4$ daje $|z|<2$.'],
 ['Promień $R=\\infty$',['$\\dfrac{z^n}{n!}$','$\\dfrac{z^n}{n^n}$','$\\dfrac{z^n}{2^{n^2}}$','$\\dfrac{(-1)^nz^{2n}}{(2n)!}$'],'Tu $\\sqrt[n]{|a_n|}\\to0$. Ostatni szereg to rozwinięcie cosinusa.']]},
{id:'sumy',p:'analiza rzeczywista i zespolona',mot:'garby',n:'Sumy i całki',o:'Ta sama liczba zapisana szeregiem, całką i granicą.',opis:'Znajdź cztery grupy po cztery kafelki o tej samej wartości.',g:[
 ['Równe $\\ln2$',['$\\begin{gathered}1-\\tfrac12\\\\[-2pt]{}+\\tfrac13-\\dots\\end{gathered}$','$\\sum\\limits_{n\\ge1}\\dfrac1{n2^n}$','$\\int_0^1\\!\\frac{\\mathrm dx}{1+x}$','$\\int_0^1\\!\\frac{x-1}{\\ln x}\\,\\mathrm dx$'],'Drugi szereg to $-\\ln(1-x)$ dla $x=\\tfrac12$. Ostatnią całkę daje różniczkowanie $\\int_0^1\\frac{x^t-1}{\\ln x}\\,\\mathrm dx$ po $t$.'],
 ['Równe $\\tfrac\\pi4$',['$\\begin{gathered}1-\\tfrac13\\\\[-2pt]{}+\\tfrac15-\\dots\\end{gathered}$','$\\int_0^1\\!\\frac{\\mathrm dx}{1+x^2}$','$\\int_0^1\\!\\sqrt{1-x^2}\\,\\mathrm dx$','$\\operatorname{arctg}1$'],'Trzecia całka jest polem ćwiartki koła jednostkowego.'],
 ['Równe $2$',['$\\sum\\limits_{n\\ge0}\\dfrac1{2^n}$','$\\sum\\limits_{n\\ge1}\\dfrac n{2^n}$','$\\int_0^\\infty\\! x^2e^{-x}\\mathrm dx$','$\\sum\\limits_{n\\ge0}\\dfrac{(\\ln2)^n}{n!}$'],'Ostatni szereg to $\\mathrm e^{\\ln2}$, a całka to $\\Gamma(3)=2!$.'],
 ['Równe $\\mathrm e$',['$\\sum\\limits_{n\\ge0}\\dfrac1{n!}$','$\\sum\\limits_{n\\ge1}\\dfrac n{n!}$','$\\lim\\limits_{n\\to\\infty}\\!\\left(1+\\tfrac1n\\right)^{\\!n}$','$1+\\int_0^1\\!\\mathrm e^x\\mathrm dx$'],'W drugim szeregu $\\frac n{n!}=\\frac1{(n-1)!}$.']]},
{id:'baire',p:'analiza rzeczywista i zespolona',mot:'cantor',n:'Małe i duże zbiory',o:'Podzbiory prostej według kategorii Baire’a.',opis:'Każdy kafelek to podzbiór prostej. Wskaż dla niego najdokładniejszy opis według kategorii Baire’a.',g:[
 ['Nigdziegęste',['$\\mathbb Z$','zbiór Cantora','$\\{\\tfrac1n:n\\in\\mathbb N\\}$','$\\{0,1,2\\}$'],'Domknięcie żadnego z tych zbiorów nie zawiera przedziału.'],
 ['I kategorii, ale nie nigdziegęste',['$\\mathbb Q$','$\\mathbb Q\\cap[0,1]$','liczby $\\frac m{2^n}$','liczby algebraiczne'],'Zbiory przeliczalne są I kategorii, a te są gęste w pewnym przedziale.'],
 ['II kategorii, ale nie rezydualne',['$[0,1]$','$(0,\\infty)$','$[0,1]\\setminus\\mathbb Q$','$(0,1)\\cup\\mathbb Q$'],'Dopełnienie każdego z tych zbiorów jest II kategorii.'],
 ['Rezydualne',['$\\mathbb R$','$\\mathbb R\\setminus\\mathbb Q$','$\\mathbb R\\setminus\\mathbb Z$','liczby przestępne'],'Dopełnienie każdego z tych zbiorów jest I kategorii.']]}
];
const JB=['#ffd23f','#5fd9cb','#ffa14a','#ff8fbd','#9be070','#9db6ff','#c9a8ff','#ff9a82'];
const Czworki=(()=>{
 const st={},E=i=>document.getElementById(i);
 const nowa=Z=>{const T=shuffle(Z.g.flatMap((g,i)=>g[1].map((t,j)=>({t,g:i,id:i*4+j}))));T.forEach((x,i)=>x.k=JB[(i*3+(i>>2)*2)%8]);return st[Z.id]={T,W:[],R:[],kom:''}};
 const plansza=(Z,s)=>s.R.map(i=>`<div class="rz" style="background:${JB[[0,1,3,5][i]]}"><b>${Z.g[i][0]}</b><div>${Z.g[i][1].map(t=>`<span>${t}</span>`).join('')}</div><small>${Z.g[i][2]}</small></div>`).join('')+
  s.T.filter(x=>!s.R.includes(x.g)).map(x=>`<button data-t="${x.id}" class="${/^\$/.test(x.t)?'':'tx'}" style="background:${x.k}" aria-pressed="${s.W.includes(x.id)}"><span>${x.t}</span></button>`).join('');
 // zmniejsza zapis, który nie mieści się na kafelku; dwa przebiegi, bo szerokość wzoru nie maleje dokładnie proporcjonalnie
 const dopasuj=()=>document.querySelectorAll('.cz button>span').forEach(s=>{const b=s.parentNode;s.style.fontSize='';for(let i=0;i<2;i++){const q=Math.min((b.clientWidth-8)/s.scrollWidth,(b.clientHeight-8)/s.scrollHeight);if(q<1)s.style.fontSize=parseFloat(getComputedStyle(s).fontSize)*q*.98+'px'}});
 return{dla:nazwy=>ZAG.filter(z=>nazwy.some(n=>String(n).trim().toLowerCase()===z.p)),daj:id=>ZAG.find(z=>z.id===id),
  html(Z){const s=st[Z.id]||nowa(Z);return`<p class="mut" style="margin:-4px 0 12px">${Z.opis}</p><div class="cz" id="cz">${plansza(Z,s)}</div><p class="kom" id="ko" role="status">${s.kom}</p><div class="dwa" id="pr"></div>`},
  podlacz(Z,koniec){let s=st[Z.id];
   const kom=t=>{s.kom=t;E('ko').textContent=t};
   const rys=()=>{E('cz').innerHTML=plansza(Z,s);kom(s.kom);math(E('cz'));dopasuj();klik();dol()};
   const dol=()=>{if(s.R.length===4){E('pr').innerHTML='<button class="go d" id="od">Jeszcze raz</button><a class="go" href="#czworki">Inne zagadki</a>';E('od').onclick=()=>{s=nowa(Z);rys()};E('pr').scrollIntoView({block:'end',behavior:'smooth'});return}
    E('pr').innerHTML=`<button class="go d" id="po">Podpowiedź</button><button class="go" id="sp"${s.W.length===4?'':' disabled'}>Sprawdź</button>`;
    E('po').onclick=()=>{const g=[0,1,2,3].find(i=>!s.R.includes(i));s.W=s.T.filter(x=>x.g===g).slice(0,2).map(x=>x.id);s.kom='Te dwa kafelki należą do jednej grupy.';rys()};
    E('sp').onclick=()=>{const gs=s.W.map(i=>i>>2),ile=Math.max(...gs.map(g=>gs.filter(h=>h===g).length));
     if(ile===4){s.R.push(gs[0]);s.W=[];s.kom=s.R.length===4?'Wszystkie cztery grupy znalezione.':'';if(s.R.length===4)koniec();if(window.qHaptic)qHaptic('tap');rys();return}
     kom(ile===3?'Trzy z tych kafelków pasują do siebie, jeden należy do innej grupy.':'To jeszcze nie jest jedna grupa.');
     document.querySelectorAll('.cz [aria-pressed=true]').forEach(b=>{b.classList.remove('nie');void b.offsetWidth;b.classList.add('nie')})}};
   const klik=()=>document.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{const i=+b.dataset.t;if(s.W.includes(i))s.W=s.W.filter(x=>x!==i);else if(s.W.length<4)s.W.push(i);else return;b.setAttribute('aria-pressed',s.W.includes(i));if(s.kom)kom('');dol()});
   dopasuj();klik();dol();if(document.fonts)document.fonts.ready.then(dopasuj)}}
})();

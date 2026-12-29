// Nowe Fiszki: zasady kart przeniesione bez zmian z fiszki/index.html (skład tekstu, wyniki liczbowe, kroki „---”, warianty „===”,
// przykłady z luką, przeplatanie, kolejka zapisu). Obie strony mają te same klucze w pamięci urządzenia (qf_…) i ten sam serwer,
// dlatego zmianę zasady trzeba wprowadzić w obu plikach, dopóki nowa strona nie zastąpi dawnej.
function esc(s){return String(s===undefined||s===null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
// ls.mem: podgląd prowadzącego trzyma postęp tylko w pamięci strony (nowy/fiszki/fiszki.js)
function ls(k,v){if(ls.mem&&/^(pend$|gap\||var\||czw\|)/.test(k)){if(v===undefined)return ls.mem[k]||"";if(v===null)delete ls.mem[k];else ls.mem[k]=v;return}
 try{if(v===undefined)return localStorage.getItem("qf_"+k)||"";if(v===null)localStorage.removeItem("qf_"+k);else localStorage.setItem("qf_"+k,v)}catch(e){return ""}}
function math(el){if(window.renderMathInElement)try{renderMathInElement(el,{delimiters:[{left:"$$",right:"$$",display:true},{left:"\\[",right:"\\]",display:true},{left:"$",right:"$",display:false},{left:"\\(",right:"\\)",display:false}],throwOnError:false})}catch(e){};typo(el);fitMath(el)}
// Skład tekstu karty: jednoliterowe spójniki i przyimki łączymy twardą spacją z następnym słowem, wzór w tekście sklejamy
// z przylegającym nawiasem i znakiem interpunkcyjnym, dłuższy tekst justujemy. Krótki wzór się nie łamie; dłuższy (ponad 40% wiersza)
// łamie się tylko po relacji, nie po działaniu (klasa brk, grupy bg), żeby justowanie nie robiło dużych odstępów.
function typo(el){Array.prototype.forEach.call((el||document).querySelectorAll(".fc .face,.hint .htx"),function(f){if(f._ty)return;f._ty=1;
 var w=document.createTreeWalker(f,NodeFilter.SHOW_TEXT,null),t,ts=[];while((t=w.nextNode()))if(!(t.parentNode.closest&&t.parentNode.closest(".katex")))ts.push(t);
 ts.forEach(function(t){var v=t.nodeValue.replace(/(^|[\s(„\u00a0])([aiouwzAIOUWZ]|[0-9]{1,3}|np\.|tj\.|m\.in\.|tzw\.|Tw\.)[ ]+(?=\S|$)/g,function(m,a,b){return a+b+"\u00a0"});if(v!==t.nodeValue)t.nodeValue=v});
 var W=f.clientWidth;Array.prototype.forEach.call(f.querySelectorAll(".katex"),function(k){if(k.closest(".katex-display"))return;var bs=k.querySelectorAll(".katex-html>.base");if(!bs.length)return;
  var h=k.parentNode!==f&&k.parentNode.childNodes.length===1?k.parentNode:k,n=h.nextSibling,p=h.previousSibling,mn=n&&n.nodeType===3&&/^[.,;:!?…)\]”»'’]+/.exec(n.nodeValue),mp=p&&p.nodeType===3&&/(?:(?:^|[\s(„\u00a0])[aiouwzAIOUWZ][ \u00a0]+|[(\[„«])$/.exec(p.nodeValue),e;
  if(mn){n.nodeValue=n.nodeValue.slice(mn[0].length);e=document.createElement("span");e.className="pk";e.textContent=mn[0];bs[bs.length-1].appendChild(e)}
  if(mp){var q=mp[0].replace(/^[\s(„\u00a0]+(?=[a-zA-Z])/,"");p.nodeValue=p.nodeValue.slice(0,p.nodeValue.length-q.length);e=document.createElement("span");e.className="pk";e.textContent=q.replace(/[ \u00a0]+$/,"\u00a0");bs[0].insertBefore(e,bs[0].firstChild)}
  if(k.offsetWidth>.4*W){k.classList.add("brk");var g=null;Array.prototype.forEach.call(bs,function(b){var l=b.lastElementChild;while(l&&l.classList.contains("mspace"))l=l.previousElementSibling;
   if(g){g.appendChild(b)}else if(l&&l.classList.contains("mbin")){g=document.createElement("span");g.className="bg";b.parentNode.insertBefore(g,b);g.appendChild(b)}
   if(g&&!(l&&l.classList.contains("mbin")))g=null})}});
 var lh=parseFloat(getComputedStyle(f).lineHeight)||28;if(f.offsetHeight>1.7*lh||f.querySelector(".katex-display"))f.classList.add("just")})}
// Wzór wyświetlany szerszy niż karta: zmniejszamy go, żeby mieścił się w całości (najwyżej do 55%), dopiero potem przewijanie.
function fitMath(el){Array.prototype.forEach.call((el||document).querySelectorAll(".katex-display"),function(d){var k=d.querySelector(".katex");if(!k)return;d.style.fontSize="";
 var w=d.clientWidth,kw=k.scrollWidth;if(w>0&&kw>w)d.style.fontSize=Math.max(.55,Math.floor(100*w/kw)/100)+"em"})}
window.addEventListener("resize",function(){clearTimeout(fitMath.t);fitMath.t=setTimeout(function(){fitMath(document)},150)});
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function plK(n){var d=n%10,s=n%100;return n===1?"karta":(d>=2&&d<=4&&(s<12||s>14))?"karty":"kart"}
function fmtDay(s){if(!s)return"";var p=s.split("-");return p[2]+"."+p[1]}
function CONF(){return ls("pw")!=="0"}
function dDiff(a,b){var p=a.split("-").map(Number),q=b.split("-").map(Number);return Math.round((Date.UTC(q[0],q[1]-1,q[2])-Date.UTC(p[0],p[1]-1,p[2]))/864e5)}
function WRITE(){return ls("wp")!=="0"}
// Karta rachunkowa (pole na wynik przed odsłonięciem): tył z krokami „---”, warianty „===” albo wiersz „@wynik: tak”.
// Wiersz „@liczby: 4; -1/4; 3π/2” (osobny w każdym wariancie): pola na wyniki kroków (a), (b), …, które trzeba wypełnić przed
// odsłonięciem odpowiedzi; po odsłonięciu aplikacja porównuje je z liczbami z karty (tolerancja 0,01 albo „@tol: …”).
function numsOf(B){var t=B.meta.liczby;if(!t)return null;var v=t.split(";").map(function(x){return numVal(x)});return v.length&&v.every(isFinite)?v:null}
function numVal(v){var s=String(v||"").replace(/\s/g,"").replace(/,/g,".").replace(/[−–]/g,"-").replace(/[·×]/g,"*").replace(/:/g,"/").replace(/sqrt/gi,"√").replace(/pi/gi,"π");
 if(!s||s.length>40||!/^[0-9.eE+\-*\/^()π√]+$/.test(s))return NaN;var i=0;function pk(){return s.charAt(i)}
 function ex(){var x=tm();while(pk()==="+"||pk()==="-"){var o=s.charAt(i++),y=tm();x=o==="+"?x+y:x-y}return x}
 function tm(){var x=un();for(;;){var c=pk();if(c==="*"||c==="/"){i++;var y=un();x=c==="*"?x*y:x/y}else if(c==="π"||c==="√"||c==="("||/[0-9.]/.test(c))x*=pw();else return x}}
 function un(){var c=pk();if(c==="-"){i++;return -un()}if(c==="+"){i++;return un()}return pw()}
 function pw(){var b=pr();if(pk()==="^"){i++;return Math.pow(b,un())}return b}
 function pr(){var c=pk();if(c==="π"){i++;return Math.PI}if(c==="√"){i++;return Math.sqrt(pw())}if(c==="("){i++;var x=ex();if(pk()!==")")throw 0;i++;return x}
  var m=s.slice(i).match(/^(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i);if(!m)throw 0;i+=m[0].length;return Number(m[0])}
 try{var x=ex();return i===s.length&&isFinite(x)?x:NaN}catch(e){return NaN}}
function numTxt(x){return String(Math.round(x*1e4)/1e4).replace(".",",").replace("-","−")}
function isCalc(c,B){return !!(c._n>1||B.segs.length>=2||/^(tak|1)$/i.test(B.meta.wynik||""))}
// Tył karty: kroki rozwiązania oddzielone wierszem „---” (pierwszy fragment to odpowiedź), wiersze „@nazwa: …” to opis karty, niewidoczny.
function backOf(b){var meta={},t=String(b||"").split("\n").filter(function(l){var m=l.match(/^@(\w+):\s*(.*)$/);if(m){meta[m[1]]=m[2].trim();return false}return true}).join("\n");
 return{segs:t.split(/\n[ \t]*---[ \t]*\n/).map(function(x){return x.trim()}).filter(function(x){return x}),meta:meta}}
// Przykład z luką: po błędzie przy karcie z krokami pierwsze ponowne pokazanie zasłania ostatni krok, następne dwa, potem cała karta.
function gapLvl(id){return +ls("gap|"+id)||0}
// Warianty liczbowe: przód i tył z tą samą liczbą wariantów oddzielonych wierszem „===”; sesja bierze inny wariant niż ostatnio.
var VSEP=/\n[ \t]*===[ \t]*\n/;
function pickVariant(c){if(c._v!==undefined)return c;var meta=[],F=String(c.f||"").split(VSEP),Bk=String(c.b||"").split("\n").filter(function(l){if(/^@\w+:/.test(l)&&!/^@liczby:/.test(l)){meta.push(l);return false}return true}).join("\n").split(VSEP);c._v=0;
 if(F.length>1&&F.length===Bk.length){var last=ls("var|"+c.id),k=Math.floor(Math.random()*F.length);if(String(k)===last)k=(k+1+Math.floor(Math.random()*(F.length-1)))%F.length;
  ls("var|"+c.id,String(k));c._v=k;c._n=F.length;c.f=F[k].trim();c.b=Bk[k].trim()+(meta.length?"\n"+meta.join("\n"):"")}
 return c}
function days(n){return n<=1?"jutro":"za "+n+" dni"}
var MIXN=20;
function mixQueue(cards,td,n){
 var by={},order=[];
 shuffle(cards).forEach(function(c){var k=c.deck||"";if(!by[k]){by[k]=[];order.push(k)}by[k].push(c)});
 function rank(c){if(c.box>0&&(!c.next||c.next<=td))return c.box;if(!c.box)return 10;return 20+c.box*2-Math.min(c.bad||0,3)}
 order.forEach(function(k){by[k].sort(function(a,b){return rank(a)-rank(b)})});
 // Udział części w serii możliwie równy; kolejność: zawsze część inna niż poprzednia, z największą liczbą kart do podania.
 var quota={},left=n,mv=true;order.forEach(function(k){quota[k]=0});
 while(left>0&&mv){mv=false;shuffle(order).forEach(function(k){if(left>0&&quota[k]<by[k].length){quota[k]++;left--;mv=true}})}
 var out=[],last=null;
 while(true){var cand=shuffle(order.filter(function(k){return quota[k]>0}));if(!cand.length)break;
  var alt=cand.filter(function(k){return k!==last});if(alt.length)cand=alt;
  cand.sort(function(a,b){return quota[b]-quota[a]});
  var k=cand[0];out.push(by[k].shift());quota[k]--;last=k}
 return out;
}

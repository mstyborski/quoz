// nagrywa klatki ekranu (30 kl./s) do /tmp/kd/f/<dev>_<seg>/
const {chromium}=require('playwright');const fs=require('fs');
const DEV={tel:{w:390,h:844,dpr:2,kw:844,kh:390,ks:40},tab:{w:1180,h:820,dpr:1.5,kw:1180,kh:820,ks:50}};
const only=process.argv[3];
const KARTKA=`Ciąg $(2m+11,\\ m^2+3,\\ 5-m)$ ma być arytmetyczny.

$$2\\left(m^2+3\\right)=(2m+11)+(5-m)$$

$$2m^2-m-10=0$$

$$m=-2\\ \\ \\text{lub}\\ \\ m=\\frac52$$ [v]`;
async function shot(pg,dir,i){await pg.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:88})}
async function login(b,d){const pg=await b.newPage({viewport:{width:d.w,height:d.h},deviceScaleFactor:d.dpr});
 await pg.route('https://fonts.googleapis.com/**',r=>r.abort());await pg.route('https://script.google.com/**',r=>r.abort());
 await pg.addInitScript(()=>{const s=document.createElement('style');s.textContent='.hmat .hc,.hmat circle,.hmat .hf{animation:none!important}*{caret-color:transparent}';document.addEventListener('DOMContentLoaded',()=>document.head.appendChild(s))});
 await pg.goto('http://localhost:8791/matura/?k=ABC234');await pg.waitForSelector('#code');await pg.click('#go');await pg.waitForTimeout(2000);return pg}
(async()=>{const b=await chromium.launch();const dev=process.argv[2];const d=DEV[dev];
 if(!only||only==='ring'){const dir=`/tmp/kd/f/${dev}_ring`;fs.mkdirSync(dir,{recursive:true});
  const pg=await login(b,d);
  await pg.evaluate(()=>{const L=TASKS.filter(t=>CKE(t)&&t.latwosc_cke!=null&&(t.poziom||'PP')==='PP'&&!t.blizniak_od);window.__L=L;window.__k=0;
   window.__set=k=>{if(k===__k)return false;const now=Date.now();for(let i=__k;i<k;i++){const t=L[i];const p=i<8?(i%3==0?t.pkt:0):t.pkt;const dd=new Date(now-(40-i)*3600e3*12);S.attempts[t.id]=[{p,ts:+dd,d:dd.toISOString().slice(0,10),tr:'a'}]}__k=k;return true}});
  const sc=async()=>{await pg.evaluate(dev=>{vStart();const h=document.querySelector('.hero');const y=h.getBoundingClientRect().top+scrollY;window.scrollTo(0,dev==='tel'?y-66:0)},dev)};
  await pg.evaluate("__set(8)");await sc();await pg.waitForTimeout(400);
  const N=105;for(let i=0;i<N;i++){const k=8+Math.round(32*Math.min(1,Math.max(0,(i-12)/80))**1.1);if(await pg.evaluate(k=>__set(k),k))await sc();await shot(pg,dir,i)}
  console.log(dev,'ring',await pg.evaluate("forecast('PP').pct"));await pg.close()}
 if(!only||only==='anim'){const dir=`/tmp/kd/f/${dev}_anim`;fs.mkdirSync(dir,{recursive:true});
  const pg=await login(b,d);await pg.evaluate("pomoc('kwadratowa')");await pg.waitForTimeout(2500);
  const f=pg.frames().find(f=>f.url().includes('pomoce'));await f.evaluate(dev==='tel'?'scrollTo(0,250)':'scrollTo(0,140)');await pg.waitForTimeout(300);
  const steps=[];const add=(id,from,to,st)=>{for(let v=from;Math.abs(v-to)>1e-9;){v+=Math.sign(to-from)*st;steps.push([id,+v.toFixed(2)])}};
  add('p',2,-1,.5);add('q',-3,1,.5);add('a',1,-.75,.25);add('q',1,3,.5);
  const N=118;for(let i=0;i<N;i++){const j=Math.floor((i-8)/4);if(i>=8&&(i-8)%4===0&&j<steps.length){await f.evaluate(([id,v])=>{const s=document.getElementById(id);s.value=v;s.dispatchEvent(new Event('input',{bubbles:true}))},steps[j])}
   await shot(pg,dir,i)}
  await pg.close()}
 if(!only||only==='kartka'){const dir=`/tmp/kd/f/kartka`;fs.mkdirSync(dir,{recursive:true});
  const pg=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1.5});
  await pg.clock.install();await pg.addInitScript(()=>{localStorage.setItem('qm_pisz_tryb','przyg')});
  await pg.goto('http://localhost:8800/matura/mowione/pisz.html');await pg.clock.runFor(1500);
  await pg.evaluate(([ws,tx])=>{const e=document.getElementById('wielkosc');e.value=ws;e.dispatchEvent(new Event('change'));const t=document.getElementById('tempo');t.value=2.2;t.dispatchEvent(new Event('input'));
   const s=document.getElementById('skrypt');s.value=tx;s.dispatchEvent(new Event('input'));document.body.classList.add('sama-kartka');dispatchEvent(new Event('resize'))},[60,KARTKA]);
  await pg.clock.runFor(800);
  const N=165;let idle=0,done=0;for(let i=0;i<N;i++){const busy=await pg.evaluate('!!aktywne||zajety');if(busy)idle=0;else idle++;if(i>=6&&idle>=7&&done<4){await pg.keyboard.press('Space');done++;idle=0}await pg.clock.runFor(1000/30);await shot(pg,dir,i)}
  await pg.close()}
 await b.close()})();

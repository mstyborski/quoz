const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const m=process.argv[2],N=+process.argv[3],only=process.argv[4],szer=!!process.env.SZEROKI;const out=`/tmp/kd/out_${m}${szer?'_szer':''}`;fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch();const pg=await b.newPage({viewport:szer?{width:1920,height:1080}:{width:1080,height:1350}});
 await pg.goto('file:///tmp/kd/scene.html');await pg.evaluate(([m,s])=>setup(m,s),[m,szer]);
 const L=only?only.split(',').map(Number):[...Array(N).keys()];
 for(const f of L){await pg.evaluate(f=>render(f),f);await pg.screenshot({path:`${out}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
 await b.close()})();

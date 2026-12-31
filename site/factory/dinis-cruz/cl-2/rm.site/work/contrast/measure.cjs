// node measure.cjs <folder that holds axe/node_modules/axe-core> <port of a local server> <folder site> <out.json> [width, 1280]: text with too little contrast, and pages wider than the screen, on every page, the folders too, without admin. Every other address is answered locally.
const {chromium}=require('playwright');const fs=require('fs');const [S,port,dir,out,width='1280']=process.argv.slice(2);
const axe=fs.readFileSync(S+'/axe/node_modules/axe-core/axe.min.js','utf8');
const pages=fs.readdirSync(dir,{recursive:true}).filter(f=>f.endsWith('.html')&&!f.startsWith('admin'));
(async()=>{if(!(await fetch('http://localhost:'+port+'/').catch(()=>0)).ok){console.log('NO SERVER');process.exit(1)}const b=await chromium.launch();const pairs={},per={},wide=[];const q=[...pages];
await Promise.all([...Array(6)].map(async()=>{const c=await b.newContext({viewport:{width:+width,height:900},reducedMotion:'reduce',bypassCSP:true});
 await c.route(u=>u.hostname!=='localhost',r=>r.fulfill({status:204,body:''}));const p=await c.newPage();
 while(q.length){const n=q.shift();try{await p.goto(`http://localhost:${port}/${n}`,{waitUntil:'load',timeout:15000});await p.waitForTimeout(250);await p.evaluate(axe);
  const v=await p.evaluate(()=>axe.run({runOnly:['color-contrast']}).then(r=>r.violations.flatMap(x=>x.nodes.map(k=>{const d=k.any[0].data;const e=document.querySelector(k.target[0]);return [d.fgColor,d.bgColor,d.contrastRatio,d.expectedContrastRatio,(e?.className&&typeof e.className=='string'?e.tagName.toLowerCase()+'.'+e.className.trim().split(/\s+/).join('.'):e?.tagName.toLowerCase()||'?')]}))));
  per[n]=v.length;if(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth))wide.push(n);for(const [f,g,r,x,t] of v){const k=`${f} on ${g} ${r} (needs ${x})`;(pairs[k]??={n:0,p:new Set(),t:{}});pairs[k].n++;pairs[k].p.add(n);pairs[k].t[t]=(pairs[k].t[t]||0)+1}}catch(e){per[n]='ERR '+e.message.slice(0,60)}}
 await c.close()}));
 console.log('pages',pages.length,'with failures',Object.values(per).filter(x=>x>0).length,'nodes',Object.values(per).reduce((a,x)=>a+(+x||0),0),'errors',Object.values(per).filter(x=>typeof x=='string').length);
 for(const [k,v] of Object.entries(pairs).sort((a,b)=>b[1].n-a[1].n).slice(0,45))console.log(v.n,v.p.size+'p',k,Object.entries(v.t).sort((a,b)=>b[1]-a[1]).slice(0,5).map(x=>x.join('×')).join(' '));
 console.log('wide',wide.length,wide.sort().join(' '));fs.writeFileSync(out,JSON.stringify(per));await b.close()})()

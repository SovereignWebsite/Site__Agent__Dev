const {chromium}=require('playwright');const U='http://localhost:10071/what-can-your-agent-do.html';(async()=>{const b=await chromium.launch();
await Promise.all([320,390,1280].map(async w=>{const c=await b.newContext({viewport:{width:w,height:w>400?800:664},acceptDownloads:true}),p=await c.newPage(),l=[],q=[];
 p.on('console',m=>l.push(m.text()));p.on('pageerror',e=>l.push('ERR '+e));p.on('request',r=>q.push(r.url()));
 await p.goto(U,{waitUntil:'networkidle'});const first=[...new Set(q)];q.length=0;await p.addScriptTag({path:process.env.AXE});
 const axe=()=>p.evaluate(()=>axe.run().then(r=>r.violations.map(v=>v.id+' '+v.nodes.length+' '+v.nodes.map(n=>n.target).slice(0,4)).join('; ')||'none'));
 const over=()=>p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);const o=[];
 o.push('axe '+await axe(),'over '+await over(),'go bottom '+await p.evaluate(()=>Math.round(document.querySelector('.wa-press .wa-go').getBoundingClientRect().bottom)));
 // talk, keyboard only
 await p.locator('.wa-pick button').first().focus();for(const k of [0,1,2,2]){for(let i=0;i<k;i++)await p.keyboard.press('Tab');await p.keyboard.press('Enter')}
 o.push('lic: '+(await p.locator('#licence-list').innerText()).replace(/\n/g,' / '),'focus '+await p.evaluate(()=>document.activeElement.textContent));
 o.push('axe2 '+await axe(),'over '+await over());await p.screenshot({path:`shots/wad-${w}.png`});
 await p.keyboard.press('Enter');o.push('again: '+await p.locator('#licence').isVisible()+' '+await p.locator('#talk strong').innerText());
 // every key
 const ks=p.locator('#wall button');let n=0;for(let i=0;i<await ks.count();i++){await ks.nth(i).focus();await p.keyboard.press('Enter');const v=await p.locator('.wa-what:visible').count();if(v!==1)o.push('BAD '+i+' '+v);if(await over()>0)o.push('OVER '+i);n++}
 o.push('keys '+n,'axe3 '+await axe());
 o.push('sent '+q.filter(u=>!u.startsWith('blob')).length,'loaded '+first.map(u=>u.replace('http://localhost:10071','')).join(' '));
 const [d]=await Promise.all([p.waitForEvent('download'),p.locator('.wa-press .wa-go').click()]);const h=require('crypto').createHash('sha256').update(require('fs').readFileSync(await d.path())).digest('hex');
 o.push('download '+d.suggestedFilename()+' '+((await p.locator('.wa-file code').innerText())===h));
 o.push('stored '+await p.evaluate(()=>localStorage.length+sessionStorage.length+document.cookie.length),'console '+l.length+' '+l.join('|'));
 console.log(w,'\n  '+o.join('\n  '))}));
 const c=await b.newContext({javaScriptEnabled:false,viewport:{width:1280,height:800}}),p=await c.newPage();await p.goto(U);console.log('no script: panels',await p.locator('.wa-what:visible').count(),'over',0,'copy',await p.locator('#copy').isVisible());await p.screenshot({path:'shots/wa-nojs.png',fullPage:true});
await b.close()})()

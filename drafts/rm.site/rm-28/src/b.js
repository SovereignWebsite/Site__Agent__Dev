// The rows are the ones of the starter picture (templates/tool-sets.json). The person and the agent are made up.
const Q=["mail.read","mail.send","files.share","later.schedule"],R={},ans={},by=id=>document.getElementById(id)
for(const s of SETS)for(const r of s.rows)R[r.id]=r
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e}
const NAMES=[["yes","Yes"],["ask","Ask me first"],["never","Never"]]
const draw=()=>{const d=by("lic"),box=by("licence");d.replaceChildren();if(box)box.hidden=!Object.keys(ans).length
 for(const [k,n] of [...NAMES,["","Not answered yet"]]){const ids=Q.filter(q=>(ans[q]||"")===k);if(!ids.length)continue
  d.append(el("dt",k,n));for(const q of ids){const dd=el("dd","",R[q].can);if(k==="never")dd.append(el("small","","To stop it: "+R[q].to_stop_it));d.append(dd)}}}
const ask=n=>{const c=by("chat"),one=c.dataset.one
 if(one)while(c.children.length>1)c.lastChild.remove()
 if(n===Q.length){const b=el("div","it");b.append(el("strong","","That is your licence so far. Is it right?"),el("p","","A real one goes through all that your agent can reach, and says what it does not know."));const a=el("button","b2","Start again");a.type="button";a.onclick=()=>{for(const q of Q)delete ans[q];while(c.children.length>1)c.lastChild.remove();draw();ask(0);c.querySelector(".pick button").focus()};if(one){const l=el("a","go","Now with your own: take the picture");l.href=one;l.dataset.event="policy.taken";l.dataset.value="starter";b.append(l)}b.append(a);c.append(b);a.focus({preventScroll:true});return}
 const r=R[Q[n]],b=el("div","it");b.append(el("p","",(n?"I can also:":"Here I can:")+(one?" ("+(n+1)+" of "+Q.length+")":"")),el("strong","",r.can),el("p","","What could happen: "+r.could_happen))
 const p=el("div","pick");p.setAttribute("role","group");p.setAttribute("aria-label",r.can)
 for(const [k,t] of NAMES){const x=el("button",k,t);x.type="button";x.onclick=()=>{ans[Q[n]]=k;const m=el("div","me");m.append(el("p","",t));p.remove();c.append(m);draw();ask(n+1);const f=c.querySelector(".pick button");if(f)f.focus({preventScroll:true})};p.append(x)}
 b.append(p);c.append(b)}
draw();ask(0)

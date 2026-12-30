// The twelve sets are the ones of the starter picture (templates/tool-sets.json).
const wall=document.getElementById("wall"),panel=document.createElement("section");panel.id="panel";panel.setAttribute("aria-live","polite")
const el=(t,x)=>{const e=document.createElement(t);if(x)e.textContent=x;return e},NS="http://www.w3.org/2000/svg"
const open=(b,s)=>{for(const o of wall.querySelectorAll("button"))o.setAttribute("aria-expanded",o===b)
 const d=el("dl");for(const r of s.rows){const h=el("dd"),k=el("dd");h.append(el("b","What could happen: "),r.could_happen);k.append(el("b","To stop it: "),r.to_stop_it);d.append(el("dt",r.can),h,k)}
 panel.replaceChildren(el("h3",s.name),d);b.after(panel)}
for(const s of SETS){const b=el("button"),v=document.createElementNS(NS,"svg"),p=document.createElementNS(NS,"path");b.type="button";b.setAttribute("aria-controls","panel")
 v.setAttribute("viewBox","0 0 20 38");v.setAttribute("aria-hidden","true");p.setAttribute("d","M10 2a7 7 0 1 0 .01 0M10 16v20M10 28h6M10 34h6");v.append(p);b.append(v,el("span",s.name));b.onclick=()=>open(b,s);wall.append(b);if(s.id==="mail")b.dataset.first=1}
open(wall.querySelector("[data-first]"),SETS.find(s=>s.id==="mail"))

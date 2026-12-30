// B. The layers: one screen. The line stays where it is, and each press lifts off what is around it.
let at=0
const c=t=>el("p",{class:"c"},t),h=t=>el("h2",{tabindex:-1},t)
const L=[
 {n:"the switch in your app",cls:"",next:"Lift it: what does the switch give?",f:()=>[[h("In your app, a switch"),bar("m"),bar("s")],K(),[toggle(),bar("m"),bar("s")]]},
 {n:"a key",cls:"s-key",next:"What could happen with that key?",f:()=>[[h("Under the switch, a key"),el("div",{class:"keyart"},icon())],K(),[c(st.on?"While the switch is on, your agent can do this. It may not ask you first.":"The switch is off, so your agent does not have this key.")]]},
 {n:"what it means for you",cls:"",next:"So, what do I say?",f:()=>[[h("Under the key, your name"),c("From: you. To: somebody that you know."),el("p",{},el("b",{},"“Yes, that is fine for us. Please go on.”"))],K(),[c("“"+KEY.risk+"”")]]},
 {n:"your answer",cls:"",next:"And what is the difference?",f:()=>[[h("Your answer"),c("What do you want it to do with this key?")],K(),[seg(),c("Change it, and open the next layers again.")]]},
 {n:"the gap",cls:"",next:"What does the picture say?",f:()=>[[h("Between the two, a gap"),el("p",{},el("b",{},gap()[0]))],K(),[el("div",{class:"kv"},"What it can do",el("b",{},st.on?"It can":"It can not")),el("div",{class:"kv"},"What you said",el("b",{},SAY[st.say])),c(gap()[1])]]},
 {n:"the line on the picture",cls:"s-lic",next:"Lift the picture: what is behind it?",f:()=>[[h("LICENCE TO OPERATE"),bar("m"),el("b",{},lane())],K(),[st.on&&st.say==="never"?el("p",{},KEY.stop.split(". ")[0]+"."):bar("m"),c("The front of your picture. A person can read it.")]]},
 {n:"the line in the file",cls:"s-file",next:"Who reads that file?",f:()=>[[h("Behind the picture, a file"),el("pre",{},'{\n "id": "'+KEY.id+'",\n "can":')],K('"'+KEY.can+'"'),[el("pre",{},' "has": "'+has()+'",\n "wanted": "'+st.say+'"\n}'),c("Your agent can read it. Nothing is hidden: you can open it too.")]]},
 {n:"the next chat",cls:"s-chat",next:"Start again from the switch",f:()=>{const[a,d]=talk();return[[h("Your agent, in the next chat"),el("p",{class:"bub me"},"Tell my brother that I can not come on Friday."),c("It looks in the file:")],K(),[el("p",{class:"bub it"},a),el("p",{},el("b",{},d)," What this does not stop stands below.")]]}}]
const main=document.getElementById("app"),pile=el("div",{class:"pile"}),nx=el("div",{class:"nx"}),dots=el("div",{class:"dots",role:"group","aria-label":"The eight layers"}),side=el("div",{class:"side"})
const sheet=i=>{const[u,m,d]=L[i].f(),s=el("div",{class:"sheet "+L[i].cls},el("div",{class:"up"},u),el("p",{class:"mid"},m),el("div",{class:"dn"},d));return s}
const draw=()=>{const f=document.activeElement,k=f&&f.dataset&&f.dataset.say,w=f&&f.closest&&f.closest(".sheet")&&f.getAttribute("role")==="switch"
 pile.replaceChildren(...L.slice(0,at).map((x,i)=>{const e=el("div",{class:"edge "+x.cls});e.style.top=36-(at-i)*5+"px";return e}),sheet(at))
 nx.replaceChildren(el("button",{type:"button",class:"go",click:()=>go((at+1)%8)},L[at].next))
 dots.replaceChildren(...L.map((x,i)=>el("button",{type:"button",class:i<at?"done":null,"aria-current":i===at?"step":null,"aria-label":"Layer "+(i+1)+": "+x.n,click:()=>go(i)},String(i+1))))
 side.replaceChildren(...(at===7?[el("p",{class:"g"},"What the picture does not stop"),el("p",{},talk()[2]),el("p",{},el("button",{type:"button",class:"b2",click:()=>go(3)},"Change my answer")," ",el("button",{type:"button",class:"b2",click:()=>go(0)},"Change the switch"))]:[]))
 const r=k?pile.querySelector('[data-say="'+k+'"]'):w?pile.querySelector("button.sw"):null;if(r)r.focus({preventScroll:true})}
const change=draw
const go=i=>{const was=at,old=pile.querySelector(".sheet");at=i;draw();if(i>was){const o=old.cloneNode(true);o.inert=true;o.classList.add("off");o.setAttribute("aria-hidden","true");o.addEventListener("animationend",()=>o.remove());if(!matchMedia("(prefers-reduced-motion:reduce)").matches)pile.append(o)}else if(i<was)pile.querySelector(".sheet").classList.add("drop")
 pile.querySelector(".sheet h2").focus({preventScroll:true})}
main.append(el("div",{class:"lay"},el("div",{},el("div",{class:"stage"},pile),nx,dots),side));draw()

// A. The thread: you scroll, the line goes with you, and what comes after your answer changes with it.
const T=[
 ["In your app, it is a switch",()=>[],()=>[ART.app()]],
 ["For your agent, it is a key",()=>[P(st.on?"While the switch is on, your agent can do this. It may not ask you first.":"The switch is off, so your agent does not have this key.")],()=>[ART.key()]],
 ["For you, it can mean this",()=>[P("“"+KEY.risk+"”")],()=>[ART.risk()]],
 ["So, what do you want?",()=>[P("Say it here. Then change it, or press the switch, and see what happens to the line below.")],()=>[el("p",{class:"q"},K())]],
 [()=>gap()[0],()=>[P(gap()[1])],()=>[ART.gap()]],
 ["On your picture, it is one line",()=>[P("A person can read it.")],()=>[ART.lic()]],
 ["Inside the picture, the same line is in a file",()=>[P("Your agent can read it. The file is behind the picture, and nothing in it is hidden: you can open it too.")],()=>[ART.file()]],
 ["In the next chat, your agent reads it",()=>[P("You give the picture to a new chat, and ask for something.")],()=>[ART.chat(),el("p",{class:"but"},el("b",{},"What the picture does not stop. "),talk()[2])]]]
const P=t=>el("p",{class:"t"},t),main=document.getElementById("app"),items=T.map(([h,t,a],i)=>{const tx=el("div",{class:"tx"}),ar=el("div",{class:"ar"});return{li:el("li",{class:i?i===7?"in last":"in":"first"},el("span",{class:"n","aria-hidden":"true"},String(i+1)),el("div",{class:"b"},tx,ar)),fill(){tx.replaceChildren(el("h2",{},typeof h==="string"?h:h()),...t());ar.replaceChildren(...a())}}})
const ctl=el("div",{class:"ctl",role:"region","aria-label":"Your answer and the switch"}),say=el("p",{class:"sr",role:"status"})
const change=()=>{const f=document.activeElement,own=f&&f.closest(".ctl")?".ctl":f&&f.closest(".ar")?".ar":null,key=f&&f.dataset&&f.dataset.say,li=f&&f.closest("li")
 for(const x of items)x.fill();ctl.replaceChildren(seg(),el("span",{class:"sl"},"The switch ",toggle()));say.textContent=gap().join(" ")
 if(own){const r=own===".ctl"?ctl:li,b=r&&r.querySelector(key?'[data-say="'+key+'"]':"button.sw");if(b)b.focus({preventScroll:true})}}
main.append(el("ol",{class:"thread"},items.slice(0,4).map(x=>x.li)),el("div",{class:"rest"},ctl,say,el("ol",{class:"thread",start:5},items.slice(4).map(x=>x.li))),
 el("section",{class:"end"},el("h2",{},"One line, from the switch to the chat."),el("p",{},"An agent can have many keys. A behaviour policy is this, for all of them: what it can do, what you want, and what is in between.")))
change()

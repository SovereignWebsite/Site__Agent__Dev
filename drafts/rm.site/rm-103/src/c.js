// C. Before and after: the end comes first. The same request in three chats, and then the way back from the answer to the switch.
let show=1
const ME="Tell my brother that I can not come on Friday.",main=document.getElementById("app"),tabs=el("div",{class:"tabs",role:"group","aria-label":"Which chat?"})
const bub=(c,...t)=>el("p",{class:c},...t)
const C=[
 ["Before","Nobody told it anything",[bub("me",ME),bub("it","I wrote it, and I sent it.")],"The mail is sent.","It can, and you never said if you want that. You did not read the mail."],
 ["With your picture","You said never",[bub("pic","Your picture"),bub("me",ME),bub("it","I wrote it for you, and I did not send it. You said never to: ",K())],"Nothing was sent.","Because it read your words. It still can: if it gets this wrong, or if a text from a stranger tells it to send, the mail goes out."],
 ["And the switch off","You also pressed the switch",[bub("pic","Your picture"),bub("me",ME),bub("it","I wrote it for you. I have no tool to send it, so please send it yourself.")],"Nothing can be sent here.","Because the tool is gone. This does not depend on what it read. Another tool may still send, such as a browser where you are signed in."]]
const cards=C.map(([t,h,b,r,w],i)=>el("section",{class:"one","aria-labelledby":"c"+i},el("h2",{id:"c"+i},(i+1)+". "+t),el("div",{class:"art chat"},b),el("p",{class:"res"},r),el("p",{class:"why"},w)))
const W=[["It read this line in a file","file"],["The file is behind the picture, where the same line stands","lic"],["The line is there because it can, and you do not want it","gap"],["You said never, because of this","risk"],["That comes from one key","key"],["And the key comes from one switch in your app","app"]]
const last=el("div"),change=()=>{const x=ART.app(1);last.replaceChildren(x);show=st.on?1:2;draw();main.firstChild.scrollIntoView({block:"start",behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"});last.querySelector("button").focus({preventScroll:true})},pick=i=>{show=i;draw();tabs.children[i].focus({preventScroll:true})}
const plain=n=>{const a=n==="gap"?el("div",{class:"art app"},el("div",{class:"r"},"What it can do",el("b",{},"It can")),el("div",{class:"r"},"What you said",el("b",{},"Never"))):ART[n]();return a}
const draw=()=>{tabs.replaceChildren(...C.map((x,i)=>el("button",{type:"button","aria-pressed":String(i===show),click:()=>pick(i)},x[0])));cards.forEach((c,i)=>c.dataset.show=i===show)}
main.append(el("div",{class:"three"},tabs,cards),el("section",{class:"back"},el("h2",{},"How did it know? Follow the line back."),el("p",{},"The gold line in chat 2 is the same line all the way to a switch in your app. Press that switch, and you have chat 3."),el("ol",{},W.map(([t,a])=>el("li",{},el("h3",{},t),a==="risk"?el("p",{class:"rk"},"“"+KEY.risk+"”"):null,a==="app"?last:plain(a))))))
last.replaceChildren(ART.app(1));draw()

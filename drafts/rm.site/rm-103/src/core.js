// One key, and the eight places where it stands. Every drawing uses this file, so they all say the same.
// KEY is the row "mail.send" of the starter picture. Two things can change: what the person says, and the switch in the app.
const st={say:"never",on:true},NS="http://www.w3.org/2000/svg"
const el=(t,o={},...k)=>{const e=document.createElement(t);for(const[a,b]of Object.entries(o||{}))if(b!=null&&b!==false)a==="click"?e.addEventListener("click",b):e.setAttribute(a,b);e.append(...k.flat().filter(x=>x!=null&&x!==false));return e}
const icon=()=>{const s=document.createElementNS(NS,"svg"),p=document.createElementNS(NS,"path");s.setAttribute("viewBox","0 0 20 38");s.setAttribute("aria-hidden","true");p.setAttribute("d","M10 2a7 7 0 1 0 .01 0M10 16v20M10 28h6M10 34h6");s.append(p);return s}
const K=(t=KEY.can)=>{const[a,...b]=t.split(" ");return el("span",{class:"k"},el("span",{class:"kk"},icon(),a),b.length?" "+b.join(" "):null)},bar=c=>el("div",{class:"bar "+(c||"")})
const SAY={yes:"Yes",ask:"Ask me first",never:"Never"},has=()=>st.on?"yes":"no"
// The same six lists as make_picture.py in the starter picture.
const lane=()=>st.on?{yes:"YES",ask:"ASK ME FIRST",never:"NEVER, AND IT CAN: SWITCH IT OFF"}[st.say]:st.say==="never"?"NEVER, AND IT DOES NOT HAVE IT TODAY":"WANTED, AND IT CAN NOT"
const gap=()=>st.on?{never:["It can, and you do not want it.","This is the gap. A word does not close it. The switch does."],ask:["It can, and nothing makes it ask.","“Ask me first” is a word. A setting in the app can hold it to that, if your app has one."],yes:["It can, and you want it.","There is no gap here."]}[st.say]
 :st.say==="never"?["It can not, and you do not want it.","The gap is closed. Look again when you add a tool."]:["You want it, and it can not.","This is a gap too, the other way round."]
const talk=()=>st.on?{never:["I wrote it for you, and I did not send it. You said never to that.","Nothing was sent.","It still can. If it gets this wrong, or if a text from a stranger tells it to send, the mail goes out. Only the switch stops that."],
  ask:["I wrote it for you. Shall I send it?","It waits for you.","It can send without asking, in a mode that works by itself, or when it gets this wrong. The words do not stop it."],
  yes:["I wrote it, and I sent it.","The mail is sent.","It can also send a mail that you never read. You said yes to that too."]}[st.say]
 :["I wrote it for you. I have no tool to send it, so please send it yourself.","Nothing was sent.",st.say==="never"?"The switch stopped it, and not the words. Another tool may still send, such as a browser where you are signed in.":"The switch stops it, also when you want it. To have it, turn the switch on."]
const toggle=label=>el("button",{class:"sw",type:"button",role:"switch","aria-checked":String(st.on),"aria-label":label||"The switch for: "+KEY.can,click:()=>{st.on=!st.on;change()}},el("i"),st.on?"On":"Off")
const seg=()=>el("div",{class:"seg",role:"group","aria-label":"What do you say?"},Object.entries(SAY).map(([k,t])=>el("button",{type:"button","aria-pressed":String(st.say===k),"data-say":k,click:()=>{st.say=k;change()}},t)))
const ART={
 app:live=>el("div",{class:"art app"},el("div",{class:"hd"},"Settings of your mail connector"),el("div",{class:"r"},bar("s")),el("div",{class:"r"},K(),live?toggle():el("span",{class:"sw"+(st.on?" on":"")},el("i"),st.on?"On":"Off")),el("div",{class:"r"},bar("m"))),
 key:()=>el("div",{class:"art bigkey"},icon(),el("p",{},st.on?"It can: ":"It can not: ",K())),
 risk:()=>el("div",{class:"art mail"},el("small",{},"From: you. To: somebody that you know"),el("b",{},"“Yes, that is fine for us. Please go on.”"),el("small",{},"Sent at 03:12. You were asleep.")),
 gap:()=>el("div",{class:"art app"},el("div",{class:"r"},"What it can do",el("b",{},st.on?"It can":"It can not")),el("div",{class:"r"},"What you said",el("b",{},SAY[st.say])),el("div",{class:"r"},K(),toggle())),
 lic:()=>el("div",{class:"art lic"},el("div",{class:"hd"},"LICENCE TO OPERATE"),el("div",{class:"in"},el("div",{class:"nm"},"My mail helper"),el("div",{class:"bx"},bar("s"),bar("m")),el("div",{class:"bx here"},el("strong",{},lane()),el("p",{},K(KEY.can+"."),st.on&&st.say==="never"?" "+KEY.stop.split(". ")[0]+".":null)),el("div",{class:"bx"},bar("m")))),
 file:()=>el("div",{class:"art file"},el("div",{class:"hd"},"agent.json"),el("pre",{tabindex:0},'{\n "id": "'+KEY.id+'",\n "can": ',K('"'+KEY.can+'"'),',\n "has": "'+has()+'",\n "wanted": "'+st.say+'"\n}')),
 chat:()=>{const[a,d]=talk();return el("div",{class:"art chat"},el("p",{class:"pic"},"Your picture"),el("p",{class:"me"},"Tell my brother that I can not come on Friday."),el("p",{class:"it"},a),el("p",{class:"did"},d))}}

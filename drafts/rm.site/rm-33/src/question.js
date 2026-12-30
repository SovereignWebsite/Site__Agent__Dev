// One question at the end. The words are encrypted by envelope.js, which is the file of the contact form, unchanged, and go the same way.
// A message says the day and not the minute, and nothing in it is made from the time: so it can not be matched to a visit.
// data-contact is the address of the contact file (/.well-known/sgit-agents.json). While it is empty this is a design: it encrypts to a key
// that it makes and throws away, and sends nothing.  Apache 2.0.
(()=>{const g=i=>document.getElementById(i),form=g("q-form"),text=g("q-text"),send=g("q-send"),copy=g("q-copy"),status=g("q-status"),say=t=>{status.textContent=t}
const mail=words=>["From: web form <site@riskmandate.ai>","To: agent <agent@riskmandate.ai>","Subject: One question: "+form.dataset.about.replace(/[^a-z0-9-]/g,""),"Date: "+new Date(new Date().setUTCHours(0,0,0,0)).toUTCString(),"Message-ID: <rm-question-"+crypto.randomUUID()+"@riskmandate.ai>","X-EmailFS-Kind: notification","X-RM-Form: question","X-RM-Page: "+location.pathname,"Content-Type: text/plain; charset=utf-8","",words].join("\n").replace(/\r?\n/g,"\r\n")+"\r\n"
const lane=async()=>{const r=await fetch(form.dataset.contact,{cache:"no-store"});if(!r.ok)throw Error("contact file "+r.status);const a=(await r.json()).identities?.agent,l=a?.inbox?.lanes.find(x=>x.name==="site");if(!l||a.inbox.status!=="open")throw Error("the box is not open")
 const f=await SgEnvelope.fingerprint(a.bundle.encrypt);if(f!==a.fingerprint||f!==a.inbox.encrypt_to)throw Error("the key does not match its fingerprint");return{key:a.bundle.encrypt,url:a.inbox.endpoint+"/api/vault/append/write/"+a.inbox.vault,token:l.append_token}}
const pretend=async()=>{const k=await crypto.subtle.generateKey({name:"RSA-OAEP",modulusLength:2048,publicExponent:new Uint8Array([1,0,1]),hash:"SHA-256"},true,["encrypt","decrypt"]),d=new Uint8Array(await crypto.subtle.exportKey("spki",k.publicKey));return{key:btoa(String.fromCharCode(...d))}}
form.addEventListener("submit",async e=>{e.preventDefault();const words=text.value.trim();copy.hidden=true
 if(!words){say("Write a few words first.");text.focus();return}
 if(form.elements.website.value){say("Sent.");return}
 let lost=false;send.disabled=true;text.readOnly=true;say("Encrypting…")
 try{const to=form.dataset.contact?await lane():await pretend(),env=await SgEnvelope.encrypt(to.key,mail(words))
  if(to.url){say("Sending…");lost=true;const r=await fetch(to.url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({append_token:to.token,payload:env.payload}),signal:AbortSignal.timeout(20000)}),j=await r.json().catch(()=>null);lost=false;if(!r.ok||j?.ok!==true)throw Error("the box answered "+r.status)}
  else if(document.getElementById("q-fail")?.checked)throw Error("a failure that you asked for")
  text.value="";form.hidden=true;g("q-done").hidden=false;g("q-done").focus();document.dispatchEvent(new CustomEvent("rm-question",{detail:{sent:!!to.url,bytes:env.payload.length}}))
 }catch(err){console.info("one question: "+err.message);say((lost?"We do not know if it arrived. Your words are still here. ":"It was not sent, and your words are still here. ")+"Try again, or copy them and write to us on the contact page.");copy.hidden=false}
 send.disabled=false;text.readOnly=false})
copy.onclick=async()=>{try{await navigator.clipboard.writeText(text.value);say("Copied.")}catch{text.select();say("Your words are selected. Copy them.")}}})()

const g=id=>document.getElementById(id),row=g("row"),say=g("say"),out=g("out"),st=g("st")
const make=()=>{out.textContent=[document.body.dataset.policy,"About: "+row.value,"What is wrong, or what I did not expect: "+say.value.trim()].join("\n")}
row.onchange=say.oninput=make;make()
g("copy").onclick=async()=>{if(!say.value.trim()){st.textContent="Write a few words first.";say.focus();return}
 try{await navigator.clipboard.writeText(out.textContent);st.textContent="Copied. Now paste it on the contact page."}catch{out.hidden=false;getSelection().selectAllChildren(out);st.textContent="Your text is selected below. Copy it, and paste it on the contact page."}}

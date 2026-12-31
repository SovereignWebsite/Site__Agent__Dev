import * as L from './lib.mjs';import fs from 'node:fs';
const J=JSON.parse(fs.readFileSync('../pages/drawings.json'));
const mix=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t],dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
function edge(e){const p=[[e[0],e[1]]];for(let i=2;i<e.length;i+=6){const a=[e[i-2],e[i-1]],b=[e[i],e[i+1]],c=[e[i+2],e[i+3]],d=[e[i+4],e[i+5]];
  for(let k=1;k<=16;k++){const t=k/16,u=1-t,w=[u*u*u,3*u*u*t,3*u*t*t,t*t*t];p.push([0,1].map(q=>w[0]*a[q]+w[1]*b[q]+w[2]*c[q]+w[3]*d[q]))}}return p}
export function marks(d,z){const out=[],g=z<12?.025:.055;let rows=0;
  for(const [ea,eb] of d.patches){const A=edge(ea),B=edge(eb),M=A.length,R=Math.max(1,Math.floor(A.reduce((s,a,i)=>s+dist(a,B[i]),0)/M/z+.5));rows+=R;
    for(let r=0;r<R;r++){const P=A.map((a,i)=>mix(a,B[i],(r+.5)/R)),S=[0];for(let i=1;i<M;i++)S.push(S[i-1]+dist(P[i-1],P[i]));
      const l=S[M-1],n=Math.max(1,Math.floor(l/z+.5));
      const at=(s,v)=>{let i=1;while(i<M-1&&S[i]<s)i++;const t=(s-S[i-1])/(S[i]-S[i-1]||1);return mix(mix(A[i-1],A[i],t),mix(B[i-1],B[i],t),(r+v)/R)};
      for(let j=0;j<n;j++){const s=[g,.5,1-g].map(q=>l*(j+q)/n);out.push({c:at(s[1],.5),poly:[...s.map(x=>at(x,g)),...s.reverse().map(x=>at(x,1-g))]})}}}
  return{m:out,rows}}
const ck=J.check.find(c=>c.id==='saturn'),sat=J.drawings.find(d=>d.id==='saturn'),k=marks(sat,20.5);
console.log('check',k.rows===ck.rows,k.m.length===ck.marks,k.m[0].c,k.m.at(-1).c,ck.first,ck.last);
const inside=(p,x,y)=>{let r=false;for(let i=0,j=p.length-1;i<p.length;j=i++)if((p[i][1]>y)!==(p[j][1]>y)&&x<(p[j][0]-p[i][0])*(y-p[i][1])/(p[j][1]-p[i][1])+p[i][0])r=!r;return r};
function draw(data,file){
  const f=J.sizes.find(z=>L.holds(Math.floor(marks(sat,z).m.length/4),data.length)),{m}=marks(sat,f);
  const co=L.two(L.coded(data,Math.floor(m.length/4)));while(co.length<m.length)co.push(co.length%4);
  const p=new L.Pic(1200,1500,[0xdd,0xe6,0xea]),q=.75;
  const fill=(x0,y0,x1,y1,c,hit)=>{for(let y=Math.max(0,Math.floor(y0*q));y<Math.min(1500,Math.ceil(y1*q));y++)for(let x=Math.max(0,Math.floor(x0*q));x<Math.min(1200,Math.ceil(x1*q));x++){
    let n=0;for(let a=0;a<4;a++)for(let b=0;b<4;b++)if(hit((x+(a+.5)/4)/q,(y+(b+.5)/4)/q))n++;if(n){const i=(y*1200+x)*3;for(let w=0;w<3;w++)p.d[i+w]=Math.round(p.d[i+w]+(c[w]-p.d[i+w])*n/16)}}};
  const poly=(P,c)=>{const X=P.map(v=>v[0]),Y=P.map(v=>v[1]);fill(Math.min(...X),Math.min(...Y),Math.max(...X),Math.max(...Y),c,(x,y)=>inside(P,x,y))};
  for(const [a,b] of sat.patches)poly([...edge(a),...edge(b).reverse()],L.COL[0]);
  m.forEach((k,i)=>{if(co[i])poly(k.poly,L.COL[co[i]])});
  for(const [x,y] of [[100,410],[1500,410],[1500,1600],[100,1600]])for(const [r,c] of [[51.7,0],[38.5,3],[27.5,0],[16.5,2]])fill(x-r,y-r,x+r,y+r,L.COL[c],(u,v)=>Math.hypot(u-x,v-y)<=r);
  [140,306,472,638].forEach((x,i)=>fill(x-32,1710,x+32,1774,L.COL[i],(u,v)=>Math.abs(u-x)<=32&&Math.abs(v-1742)<=32));
  fs.writeFileSync(file,p.png());console.log(file,data.length,'size',f,'marks',m.length)}
draw(L.secret('A ring of marks, made up. é🙂'),'7-saturn.png');
draw(L.secret('long '.repeat(300)),'7-saturn-long.png');
const pem=n=>fs.readFileSync(n);import crypto from 'node:crypto';
const A=L.persona('Made-up Cleo'),bs=crypto.createPublicKey(pem('B.rsa.pem')).export({format:'der',type:'spki'}),be=crypto.createPublicKey(pem('B.ec.pem')).export({format:'der',type:'spki'});
draw(L.letter('A letter in a ring.',A,bs,L.sha(L.cat('send.sgit.ai compare v2\n',bs,be)).subarray(0,16)),'7-saturn-letter.png');

import * as L from './lib.mjs';import fs from 'node:fs';
const pem=k=>k.export({format:'pem',type:'pkcs8'});
const w='river  candle mosaïque tiger plum anchor ';fs.writeFileSync('words.txt',w+'\n');
const T='Made up: the blue kite lands at noon. é🙂';fs.writeFileSync('want.txt',T);
const c=(n,d)=>console.log(n,d.length,JSON.stringify(L.card1080(d,n+'.png')));
const t0=Date.now();
const A=L.persona('Made-up Alba'),B=L.persona('Made-up Bruno');
for(const [n,p] of [['A',A],['B',B]]){fs.writeFileSync(n+'.rsa.pem',pem(p.rsa));fs.writeFileSync(n+'.ec.pem',pem(p.ec));console.log(n,'id',p.id.toString('hex').match(/..../g).join(' '))}
c('1-random',L.secret(T));c('1-end',L.secret(T,{end:L.now()+86400}));c('1-ended',L.secret(T,{end:L.now()-86400}));c('1-long',L.secret('long '.repeat(300)));
c('2-words',L.secret(T,{words:w}));c('2-person',L.secret(T,{spki:B.spki}));
const h=L.halves(T);c('3-part',h.part);c('3-key',h.key);
const h2=L.halves(T,{mark:'loil'});c('3x-part',h2.part);c('3x-key',h2.key);
c('4-cardA',A.card.length?L.cat('card.',A.card):0);c('4-cardB',L.cat('card.',B.card));
const le=L.letter('Dear Bruno, all of this is made up. é🙂',A,B.spki,B.id);
{const b=100,d=136;console.log('letter',le.length,'100x136 holds',L.holds(Math.floor((b*d-40)/4),le.length))}
c('5-letter',le);
const file=Buffer.from('x,y\n'+Array.from({length:3000},(_,i)=>i+','+i*i).join('\n'));fs.writeFileSync('want.csv',file);
const f=(n,o)=>{const p=L.filePic('table made up.csv',file,{W:320,card:40,...o});fs.writeFileSync(n+'.png',p.pic.png());console.log(n,p.pic.w,p.pic.h)};
f('6-open',{d:2});f('6-open-d0',{d:0,card:0});f('6-open-d1',{d:1});f('6-person',{d:2,spki:B.spki});f('6-words',{d:2,words:w});
console.log('ms',Date.now()-t0);

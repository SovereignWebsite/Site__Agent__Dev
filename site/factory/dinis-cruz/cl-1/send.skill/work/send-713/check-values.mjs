import * as L from './lib.mjs';import fs from 'node:fs';import crypto from 'node:crypto';
const v=JSON.parse(fs.readFileSync('test-values.json')),H=x=>Buffer.from(x,'hex'),K=H(v.key),N=H(v.nonce),ok=(n,a)=>console.log(n,a);
const p=v.with_a_passphrase;ok('words',L.secret(p.text,{words:p.words,salt:H(p.salt),nonce:N}).toString('hex')===p.secret);
const card={};for(const n of['alba','bruno']){const c=v.cards[n],b=H(c.card),l=b.readUInt16BE(2),spki=b.subarray(4,4+l),pt=b.subarray(5+l,70+l),es=L.ecSpki(pt),pub=crypto.createPublicKey({key:es,format:'der',type:'spki'});
 const id=L.sha(L.cat('send.sgit.ai compare v2\n',spki,es)).subarray(0,16);card[n]={spki,id,pub,b};
 ok(n,[id.toString('hex')===c.id,'sha256:'+L.sha(spki).toString('hex').slice(0,16)===c.short,crypto.verify('sha256',L.cat('send.sgit.ai card v2\n',b.subarray(0,-64)),{key:pub,dsaEncoding:'ieee-p1363'},b.subarray(-64)),b.length].join())}
const f=v.for_one_key,B=card.bruno,A=card.alba,h=L.cat([0x13,0,0,0,0],L.spkiName(B.spki),H(f.rsa_block)),a=L.cat(h,N,L.gcm(K,N,L.cat([0],f.text),h)),s=L.cat(a,L.u16(L.crc16(a)));ok('one key',s.length===f.secret_length&&L.sha(s).toString('hex')===f.secret_sha256);
const l=v.letter,t=Buffer.from(l.text),r=L.cat([1,3],L.u32(l.when),A.id,B.id,L.sha(L.cat('send.sgit.ai letter v1\n',L.u16(A.b.length),A.b,t)),H(l.first_number),H(l.second_number),[0,0]);
ok('record',r.toString('hex')===l.record_without_signature);ok('record sig',crypto.verify('sha256',L.cat('send.sgit.ai signed v1\n',r),{key:A.pub,dsaEncoding:'ieee-p1363'},H(l.record_signature)));
const rec=L.cat(r,H(l.record_signature));let i=L.cat(L.u16(A.b.length),A.b,L.u16(rec.length),rec,L.u16(t.length),t);i=L.cat(i,Buffer.alloc(1920-i.length));ok('inside',L.sha(i).toString('hex')===l.inside_sha256);
const hd=L.cat([1],L.spkiName(B.spki)),le=L.cat('letter.',hd,H(f.rsa_block),N,L.gcm(K,N,i,L.cat('send.sgit.ai letter v1\n',hd)));ok('letter',le.length===l.letter_length&&L.sha(le).toString('hex')===l.letter_sha256);
L.card1080(L.cat('card.',card.alba.b),'alba.png');

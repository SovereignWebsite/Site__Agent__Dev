#!/usr/bin/env bash
# The rehearsal: a made-up vault, two made-up runs, a stand-in server, and no network at all. Every key in it is made up. Apache 2.0.
# From this folder:  env -i PATH="$PATH" LANG=C.UTF-8 unshare -rn bash try.sh <a new scratch folder> ../tools .
set -u; T=$(realpath -m "$1"); TOOLS=$(realpath "$2"); HERE=$(realpath "$3"); rm -rf "$T"; mkdir -p "$T/clones/made-up" "$T/home"; export HOME=$T/home; umask 077
python3 -c "
import fcntl,socket,struct
s=socket.socket(); fcntl.ioctl(s,0x8914,struct.pack('16sH14s',b'lo',0x1|0x40,b''))"
echo "routes out: $(($(wc -l < /proc/net/route) - 1))"; curl -sm 3 https://dev.send.sgraph.ai >/dev/null 2>&1 && { echo "THERE IS A NETWORK"; exit 1; } || echo "no network: yes"
python3 "$HERE/server.py" 8099 "$T/server.log" & SRV=$!; sleep 1; export SGIT_DEFAULT_BASE_URL=http://127.0.0.1:8099
ok(){ if [ "$2" = "$3" ]; then echo "ok    $1"; else echo "FAIL  $1 (wanted $3, got $2)"; fi; }
git config --global user.name x; git config --global user.email x@example.org; git config --global init.defaultBranch dev
cd "$T/clones/made-up"; git init -q; mkdir -p runs/a runs/b; printf '# Ada, made up\n' > runs/a/README.md; printf 'one\n' > runs/a/chat.md; printf '# Bo, made up. It failed\n' > runs/b/README.md; printf '# The first README\n' > first.md; mkdir runs/leak; printf 'Ada wrote to jane.roe@some-shop.co and called 020 7946 0999\nPicture of Jane\nclaude.ai/code/session_0123456789abc\n' > runs/leak/chat.md; git add .; git commit -qm x; C=$(git rev-parse HEAD)
HA=$(python3 -I "$TOOLS/runs.py" hash runs/a); HB=$(python3 -I "$TOOLS/runs.py" hash runs/b); HL=$(python3 -I "$TOOLS/runs.py" hash runs/leak)
echo '{"people":["Ada","Bo"],"words":["The","First","README","It","End","A","Date","Who","Tried","Hash","Picture"],"looked_at":[]}' > "$T/known.json"
mk(){ python3 - "$1" "$C" "$HA" "$HB" <<'P'
import json,sys
o,c,a,b=sys.argv[1:]; y={"who":"made up","when":"2026-12-31T00:00:00Z","where":"nowhere"}
r=lambda n,w,h,l:{"path":f"{w.lower()}/2026-12-31__{n}","hash":h,"who":w,"tried":n,"line":l,"source":{"repo":"x/made-up","commit":c,"path":f"runs/{n}"},"read_by":y}
json.dump({"top":"# A made-up vault","bottom":"End.","runs":[r("a","Ada",a,"It worked"),r("b","Bo",b,"It failed")]},open(o,"w"),indent=1)
P
}
mk "$T/runs.json"; python3 - "$T" <<'P'
import json,sys; t=sys.argv[1]; d=json.load(open(t+"/runs.json")); d["runs"][1]["hash"]="0"*64; json.dump(d,open(t+"/wrong.json","w"))
P
python3 - "$T" "$HL" <<'P'
import json,sys; t,h=sys.argv[1:]; d=json.load(open(t+"/runs.json")); d["runs"][1].update(path="bo/2026-12-31__leak",hash=h); d["runs"][1]["source"]["path"]="runs/leak"; json.dump(d,open(t+"/leak.json","w"))
P
V=$T/vault; W=$(git show "$C:first.md" | sha256sum | cut -d' ' -f1)
bash "$TOOLS/make-vault.sh" "$V" "$PWD" "$C" first.md "$HA" >"$T/m0"; ok "a README with another hash: no vault is made" "$? $(ls "$V" 2>/dev/null | wc -l)" "1 0"
bash "$TOOLS/make-vault.sh" "$V" "$PWD" "$C" first.md "$W" >"$T/m1" 2>&1; ok "vault made, first version without a run" $? 0
KF=$V/.sg_vault/local/vault_key; ok "the key file is mode 600" "$(stat -c %a "$KF")" 600; ok "the command never showed the key that writes" "$(grep -cF "$(cat "$KF")" "$T/m1")" 0
bash "$TOOLS/make-vault.sh" "$V-2" "$PWD" "$C" first.md "$W" >"$T/m2" 2>&1; ok "a second vault: refused" $? 1
python3 -I "$TOOLS/runs.py" in "$T/wrong.json" "$V" "$T/clones" "$T/known.json" "$T/record.json"; ok "one wrong hash of two: refused" $? 1; ok "and nothing was copied" "$(ls "$V" | wc -l)" 1
python3 -I "$TOOLS/runs.py" in "$T/leak.json" "$V" "$T/clones" "$T/known.json" "$T/record.json" >"$T/l" 2>&1; ok "one run of two fails the scan: the whole group is refused" $? 1; ok "and nothing was copied" "$(ls "$V" | wc -l)" 1
mkdir runs/odd runs/caps runs/link; for d in odd caps link; do printf '# Bo, made up\n' > runs/$d/README.md; done; printf 'one\n' > 'runs/odd/a#b.md'; printf 'one\n' > runs/caps/a.md; printf 'one\n' > runs/caps/A.md; ln -s README.md runs/link/l.md; git add .; git commit -qm names; CN=$(git rev-parse HEAD)
for d in odd caps link; do python3 - "$T" "$CN" $d <<'P'
import hashlib,json,os,sys; t,c,d=sys.argv[1:]; f=lambda b: hashlib.sha256(b).hexdigest(); p="runs/"+d
h=f("".join(f"{f(open(p+'/'+n,'rb').read())}  {n}\n" for n in sorted(os.listdir(p),key=str.encode)).encode())
j=json.load(open(t+"/runs.json")); j["runs"][1].update(path="bo/2026-12-31__"+d,hash=h); j["runs"][1]["source"].update(path=p,commit=c); json.dump(j,open(t+"/"+d+".json","w"))
P
python3 -I "$TOOLS/runs.py" in "$T/$d.json" "$V" "$T/clones" "$T/known.json" "$T/names.json" >/dev/null 2>&1; ok "a run with an odd name, two names alike or a link ($d), its hash right: refused, and nothing was copied" "$? $(ls "$V" | wc -l)" "1 1"; done
ok "it finds the mail address, the phone number, the session and the name" "$(grep -cE 'chat.md:(1 a mail|1 a phone|2 a name|3 a session)' "$T/l")" 4; ok "and shows none of the words" "$(cat "$T/l" "$T/record.json" | grep -ciE 'jane|7946|0123456789abc')" 0
echo changed >> runs/a/chat.md; python3 -I "$TOOLS/runs.py" in "$T/runs.json" "$V" "$T/clones" "$T/known.json" "$T/record.json"; ok "both in, from the commit and not from the changed working copy" $? 0
python3 -I "$TOOLS/runs.py" index "$T/runs.json" "$V" "$T/known.json" "$T/record.json"; python3 -I "$TOOLS/runs.py" check "$V"; ok "check before the push" $? 0; ok "the record has every scan, good and bad" "$(python3 -c "import json,sys;print(*[('ok' if x['result']=='nothing found' else 'stop') for x in json.load(open(sys.argv[1]))])" "$T/record.json")" "ok stop ok stop ok ok ok"
cd "$V"; sgit commit "two made-up runs" >"$T/o" 2>&1; ok commit $? 0; sgit push >"$T/o" 2>&1; ok push $? 0
RK=$(python3 - "$KF" <<'P'
import sys
from sgit_ai.crypto.Vault__Crypto import Vault__Crypto
c=Vault__Crypto(); k=open(sys.argv[1]).read().strip(); d=c.derive_keys_from_vault_key(k)
print("sgit_public_read_"+d["read_key"]+":"+c.parse_vault_key(k)[1])
P
); echo "read key form: ${RK:0:17}... (made up)"
cd "$T"; sgit clone "$RK" stranger >"$T/o" 2>&1; ok "a stranger clones with the reading key" $? 0;
python3 -I "$TOOLS/runs.py" check stranger; ok "and every run has its hash" $? 0
grep -rqF "$(cat "$KF")" stranger; ok "the writing key is not in the stranger's clone" $? 1
cd stranger; echo x > x.md; sgit commit x >"$T/o" 2>&1; echo "  commit in the read-only clone: $?"; sgit push >"$T/o" 2>&1; R=$?; ok "a stranger cannot write" $([ $R = 0 ] && echo wrote || echo refused) refused; cd ..
# the sealed spare, for a made-up holder
echo holderpass > hp; cat hp hp | HOME=$T/holder sh -c 'mkdir -p $HOME; sgit pki keygen --label holder' >"$T/kg" 2>&1; FP=$(sed -n 's/^ *Fingerprint: *\(sha256:[0-9a-f]*\).*/\1/p' "$T/kg" | head -1)
HOME=$T/holder sgit pki export "$FP" > holder.json; sgit pki import holder.json >"$T/o" 2>&1; ok "public key of the holder taken in" $? 0
sgit pki encrypt --recipient "$FP" -o spare.enc "$KF" >"$T/o" 2>&1; ok "spare sealed" $? 0; grep -qF "$(cat "$KF")" spare.enc; ok "the key is not readable in it" $? 1
cat hp | HOME=$T/holder sgit pki decrypt --fingerprint "$FP" -o opened spare.enc >"$T/o" 2>&1; cmp -s opened "$KF"; ok "the holder opens it: the same key" $? 0; [ -f opened ] || tail -2 "$T/o"
# key lost: from the spare
[ -f opened ] && { sgit clone - again < opened >"$T/o" 2>&1; ok "a clone that writes, from the spare" $? 0; python3 -I "$TOOLS/runs.py" check again | tail -1; }
# a run has to go
cd "$V"; rm -r bo; python3 - runs.json "$T/less.json" <<'P'
import json,sys; d=json.load(open(sys.argv[1])); d["runs"]=d["runs"][:1]; json.dump(d,open(sys.argv[2],"w"),indent=1)
P
python3 -I "$TOOLS/runs.py" index "$T/less.json" . "$T/known.json" "$T/record.json"; sgit commit "one run is gone" >"$T/o" 2>&1; sgit push >"$T/o" 2>&1; ok "a run taken out" $? 0
cd "$T"; sgit clone "$RK" later >"$T/o" 2>&1; ok "it is not in a new clone" "$(ls later/bo 2>/dev/null | wc -l)" 0
cd later; ok "every commit has a good signature (sgit check verify)" "$(sgit check verify 2>&1 | grep -c " 0 bad, 0 unsigned, 0 without a known key")" 1
python3 - "$T/later" "${RK#sgit_public_read_}" <<'P'
import sys,glob
from sgit_ai.crypto.Vault__Crypto import Vault__Crypto
c=Vault__Crypto(); k=bytes.fromhex(sys.argv[2].split(":")[0]); n=0
for f in glob.glob(sys.argv[1]+"/.sg_vault/bare/data/*"):
    try: n+=b"Bo, made up. It failed" in c.decrypt(k,open(f,"rb").read())
    except Exception: pass
print("ok   " if n else "FAIL ","the history that a stranger gets still holds the run that is gone:",n)
P
cd "$V"; sgit vault delete-on-remote --yes >"$T/o" 2>&1; ok "the whole vault deleted on the server" $? 0
cd "$T"; sgit clone "$RK" after >"$T/o" 2>&1; ok "nobody can clone it any more" $([ $? = 0 ] && echo cloned || echo refused) refused
python3 - "$TOOLS" <<'P'
import sys, struct, zlib; sys.path.insert(0, sys.argv[1]); import runs
c = lambda t, d=b"": struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d)); png = lambda *x: b"\x89PNG\r\n\x1a\n" + c(b"IHDR", b"0" * 13) + b"".join(x) + c(b"IDAT", b"0") + c(b"IEND")
w = lambda *t: (lambda b: b"RIFF" + struct.pack("<I", len(b) + 4) + b"WEBP" + b)(b"".join(x + struct.pack("<I", 2) + b"00" for x in t))
k = {"people": [], "words": [], "looked_at": []}; n = lambda name, b: len(runs.scan([(name, b)], k))
t = [("a plain PNG passes", n("a.png", png()), 0)] + [(f"PNG part {x.decode()} refused", n("a.png", png(c(x, b"1"))), 1) for x in (b"tEXt", b"iTXt", b"eXIf", b"caBX", b"tIME", b"iCCP", b"prVt")]
t += [("bytes after a PNG refused", n("a.png", png() + b"x"), 1), ("a plain WebP passes", n("a.webp", w(b"VP8 ")), 0)] + [(f"WebP part {x.decode().strip()} refused", n("a.webp", w(b"VP8 ", x)), 1) for x in (b"EXIF", b"XMP ", b"ICCP")]
t += [(f"phone number {i + 1} found", n("a.md", b"call " + x), 1) for i, x in enumerate((b"912 345 678", b"912345678", b"212 345 678", b"(555) 123-4567", b"+351 912 345 678", b"020 7946 0999"))]
t += [("a date, a time and a version are no phone number", n("a.md", b"2026-12-31, 12:09 to 12:13, 1.41.34, 901 by 2000"), 0)]
for a, g, e in t: print("ok   " if g == e else "FAIL ", a, "" if g == e else f"(wanted {e}, got {g})")
P
echo "server log: $(sort "$T/server.log" | uniq -c | tr '\n' ';')"; kill $SRV

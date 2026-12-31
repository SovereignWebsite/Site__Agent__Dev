#!/usr/bin/env bash
# Makes the ONE public vault, once, and pushes its first version: a README, and no run. Apache 2.0.
#   bash make-vault.sh <new folder> <clone of Site__Agent__Dev> <full commit id> <path of the README> <SHA-256 that security read>
# This is the one use of the access that the environment adds to requests to the vault server. Only with a signed licence.
# What sgit prints goes to a file that only I can read, and that is deleted at once. This script prints only its own lines:
# the id of the vault and the key that only reads. Never the key that writes.
set -euo pipefail; set +x; umask 077
V=${1:?}; CLONE=${2:?}; COMMIT=${3:?}; P=${4:?}; WANT=${5:?}
ONCE="$HOME/.sw-secret/public-vault-made"; mkdir -p "$(dirname "$ONCE")"; OUT=$(mktemp); trap 'rm -f "$OUT"' EXIT
[ ! -e "$ONCE" ] || { echo "stopped: a vault was made already. A second one needs Dinis's word"; exit 1; }
[ ! -e "$V" ] || { echo "stopped: the folder is there already"; exit 1; }
[ "$(git -C "$CLONE" show "$COMMIT:$P" | sha256sum | cut -d' ' -f1)" = "$WANT" ] || { echo "stopped: this is not the README that security read"; exit 1; }
quiet() { "$@" >"$OUT" 2>&1 </dev/null && : >"$OUT" || { echo "stopped at: $1 $2 (what it printed is not shown, it can hold the key)"; exit 1; }; }
date -u +%Y-%m-%dT%H:%M:%SZ >"$ONCE"          # before the call: a call that fails half way is not tried again by itself
quiet sgit init "$V"
cd "$V"; git -C "$CLONE" show "$COMMIT:$P" > README.md
[ "$(sha256sum README.md | cut -d' ' -f1)" = "$WANT" ] || { echo "stopped: the README changed on the way"; exit 1; }
quiet sgit commit "The first version: what this vault is for"
quiet sgit push
python3 - "$V/.sg_vault/local/vault_key" <<'P'
import os, stat, sys
from sgit_ai.crypto.Vault__Crypto import Vault__Crypto
assert stat.S_IMODE(os.stat(sys.argv[1]).st_mode) == 0o600, "the key file is not mode 600"
c = Vault__Crypto(); k = open(sys.argv[1]).read().strip(); v = c.parse_vault_key(k)[1]
print("made: vault", v); print("reads only: sgit_public_read_" + c.derive_keys_from_vault_key(k)["read_key"] + ":" + v)
P
echo "at: $(cat "$ONCE")"

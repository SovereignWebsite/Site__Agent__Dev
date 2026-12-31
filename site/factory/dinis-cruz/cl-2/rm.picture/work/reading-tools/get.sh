# get.sh ID URL : save a page, its minute, status, size and hash
f="$1.html"; at=$(date -u +%Y-%m-%dT%H:%M:%SZ); c=$(curl -sSL --compressed --max-time 40 -A "Mozilla/5.0 (compatible; page reader)" -o "$f" -w '%{http_code} %{url_effective}' "$2" 2>"$1.err"); echo "$1 | $at | $c | $(stat -c %s "$f" 2>/dev/null) | $(sha256sum "$f" 2>/dev/null | cut -d' ' -f1) | $2" | tee -a log.txt

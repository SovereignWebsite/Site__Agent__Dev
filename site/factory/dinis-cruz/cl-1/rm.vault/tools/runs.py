#!/usr/bin/env python3
"""Takes runs into a folder of a vault, at exactly the hash that was read, and makes the index. Apache 2.0.
No network, no key: it reads git and files, and never sees a vault key. Needs Python 3.9 and git.

  python3 -I runs.py hash  <folder>                        the hash of a folder, by skill-hash/1
  python3 -I runs.py in    <runs.json> <vault> <clones>    copy in each run that is not there, hash before and after
  python3 -I runs.py index <runs.json> <vault>             write README.md and runs.json at the top of the vault
  python3 -I runs.py check <vault>                         every run against runs.json, and nothing else is there

skill-hash/1: SHA-256 of the lines "<SHA-256 of the file>  <path>\\n", sorted by the bytes of the path."""
import hashlib, io, json, os, re, stat, subprocess, sys, tarfile
from pathlib import Path

NAME = re.compile(r"[A-Za-z0-9._+@=, ()-]+")
RUN = re.compile(r"[a-z]+/\d{4}-\d{2}-\d{2}__[a-z0-9-]+")
HEX = re.compile(r"[0-9a-f]{64}")
OURS = {"README.md", "runs.json"}


def files_of(folder):
    folder = Path(folder)
    if folder.is_symlink() or not folder.is_dir(): raise ValueError(f"not a folder: {folder}")
    out, seen = [], set()
    for base, dirs, names in os.walk(folder):
        if not dirs and not names: raise ValueError(f"an empty folder: {base}")
        for n in dirs + names:
            full = Path(base) / n; rel = full.relative_to(folder).as_posix(); mode = os.lstat(full).st_mode
            if not NAME.fullmatch(n): raise ValueError(f"unusual characters in a name: {rel!r}")
            if rel.lower() in seen: raise ValueError(f"two names that differ only in capitals: {rel!r}")
            seen.add(rel.lower())
            if n in names:
                if not stat.S_ISREG(mode): raise ValueError(f"not a plain file: {rel!r}")
                out.append((rel, full.read_bytes()))
            elif stat.S_ISLNK(mode): raise ValueError(f"a link: {rel!r}")
    return sorted(out, key=lambda f: f[0].encode())


def digest(files):
    return hashlib.sha256("".join(f"{hashlib.sha256(b).hexdigest()}  {p}\n" for p, b in files).encode()).hexdigest()


def load(path):
    runs = json.loads(Path(path).read_text())["runs"]
    for r in runs:
        if not RUN.fullmatch(r["path"]): raise ValueError(f"not <person>/<date>__<what>: {r['path']!r}")
        if not HEX.fullmatch(r["hash"]): raise ValueError(f"no full hash: {r['path']}")
        if not all(r["read_by"].get(k) for k in ("who", "when", "where")): raise ValueError(f"no yes with its source: {r['path']}")
        if not re.fullmatch(r"[0-9a-f]{40}", r["source"]["commit"]): raise ValueError(f"no full commit id: {r['path']}")
    if len({r["path"] for r in runs}) != len(runs): raise ValueError("the same run twice")
    return runs


def from_git(clone, commit, path):
    """The files of one folder, as they are in that commit: never the files of a working copy."""
    tar = subprocess.run(["git", "-C", str(clone), "archive", "--format=tar", f"{commit}:{path}"], check=True, capture_output=True).stdout
    out = []
    for m in tarfile.open(fileobj=io.BytesIO(tar)):
        if m.isdir(): continue
        if not m.isfile() or m.name.startswith("/") or ".." in m.name.split("/"): raise ValueError(f"not a plain file: {m.name!r}")
        out.append((m.name, tarfile.open(fileobj=io.BytesIO(tar)).extractfile(m.name).read()))
    return sorted(out, key=lambda f: f[0].encode())


def take_in(ledger, vault, clones):
    todo = []
    for r in load(ledger):
        dest = Path(vault) / r["path"]
        if dest.exists():
            if digest(files_of(dest)) != r["hash"]: raise ValueError(f"already in the vault, with another hash: {r['path']}")
            continue
        s = r["source"]; files = from_git(Path(clones) / s["repo"].split("/")[1], s["commit"], s["path"]); got = digest(files)
        if got != r["hash"]: raise ValueError(f"refused, nothing copied. {r['path']}: read at {r['hash']}, the source has {got}")
        todo.append((r, dest, files))
    for r, dest, files in todo:                      # only when every run is right
        for p, b in files:
            (dest / p).parent.mkdir(parents=True, exist_ok=True); (dest / p).write_bytes(b)
        if digest(files_of(dest)) != r["hash"]: raise ValueError(f"changed while it was copied: {r['path']}")
        print(f"in: {r['path']}  {r['hash']}")
    print(f"{len(todo)} taken in")


def index(ledger, vault):
    data = json.loads(Path(ledger).read_text()); runs = sorted(load(ledger), key=lambda r: (r["path"].split("/")[1], r["path"]))
    cell = lambda s: str(s).replace("|", "/").replace("\n", " ")
    rows = [f"| {r['path'].split('/')[1][:10]} | [{cell(r['who'])}]({r['path']}/README.md) | {cell(r['tried'])} | {cell(r['line'])} | `{r['hash'][:16]}` |" for r in runs]
    text = data["top"].rstrip() + "\n\n| Date | Who, made up | Tried | The one line | Hash |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n\n" + data["bottom"].rstrip() + "\n"
    (Path(vault) / "README.md").write_text(text); (Path(vault) / "runs.json").write_bytes(Path(ledger).read_bytes())
    print(f"index of {len(runs)} runs. The two files to be read: " + digest([(n, (Path(vault) / n).read_bytes()) for n in sorted(OURS)]))


def check(vault):
    vault = Path(vault); runs = load(vault / "runs.json"); bad = 0
    for r in runs:
        got = digest(files_of(vault / r["path"])) if (vault / r["path"]).is_dir() else "is missing"
        bad += got != r["hash"]; print(f"{'the same ' if got == r['hash'] else 'DIFFERENT'}  {r['path']}  {got}")
    known = tuple(r["path"] + "/" for r in runs)
    for f in sorted(p for p in vault.rglob("*") if p.is_file()):
        rel = f.relative_to(vault).as_posix()
        if rel.split("/")[0] != ".sg_vault" and rel not in OURS and not rel.startswith(known): bad += 1; print(f"NOT IN THE LIST  {rel}")
    print(f"{len(runs)} runs, {bad} faults"); return bad


if __name__ == "__main__":
    cmd, args = (sys.argv + [""])[1], sys.argv[2:]
    if (cmd, len(args)) not in {("hash", 1), ("in", 3), ("index", 2), ("check", 1)}: sys.exit(__doc__)
    try:
        if cmd == "hash": print(digest(files_of(args[0])))
        elif cmd == "in": take_in(*args)
        elif cmd == "index": index(*args)
        elif check(args[0]): sys.exit(1)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as e: sys.exit(f"stopped: {e}")

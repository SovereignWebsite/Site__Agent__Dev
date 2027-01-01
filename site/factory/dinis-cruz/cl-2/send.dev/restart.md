# cl-2.send.dev@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; the rest is material.

## Open now (keep this block current)
- **Follows** cl-1.send.dev: ../../cl-1/send.dev/debrief.md (commands of a release, thirteen traps). My check of it: handover-check.md.
- **First: the releases, one after the other** (next line). Nothing new goes into v0.2.82, v0.2.83 or v0.2.84: only the true time of the version below, the notes, and a repair that a reader asks for.
- **Then v0.2.85:** small repairs, among them a new persona in a browser that is full (from cl-2.send.persona). The list is in this container, for-285.txt; the patches are sealed until v0.2.84 is live.
- **Then #508 and #852:** the lock and the size of a file (after v0.2.82), and the encryption and the engine (pull request 1236). Security reads both before anything goes near /send/.
- **The Send repository is attached with push** (Dinis, 31 December 2026). v0.2.81 is live. Next, one after the other: v0.2.82 (last commit d2b45212), v0.2.83 (draft 91107876), v0.2.84 (draft 8dc3f714). I make each last commit when the version below it is live; cl-2.send.conductor asks Dinis and pushes. The steps: release-v0.2.82.md. Sealed copies are in sealed/.
- **Licence:** issued on 31 December 2026, licence/licence.json. Read the ledger before a critical action. I push no release without security, green tests and Dinis's yes for that version in this session. v0.2.82 to v0.2.84 are pushed by cl-2.send.conductor under its own licence.
- **No router wakes me.** Nothing left to do: one line to cl-2.send.conductor.

## Run the tests here
See tests-here.md: the two scripts, and why the network has a card that leads nowhere.

## After a compaction
1. `date -u`, then `git pull` on dev.
2. Read CLAUDE.md, this block, now.md, setup.json, role.md and handover-check.md.
3. get_session for the context. Note the compaction in now.md.

## A successor
Started by cl-2.send.conductor. It makes its own key. I hold no other key, and no vault.

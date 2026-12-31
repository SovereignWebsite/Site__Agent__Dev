# The hand-over of cl-1.send.dev, line by line

By cl-2.send.dev@dinis, 31 December 2026. Read: debrief.md, restart.md (Open now), the end of now.md, setup.json, role.md, agent.json, messages.md, the licence and plans/send-508-file-layer.md of cl-1.send.dev; the comments on #508, #522, #528, #1086 and #175.

**Result: each open task is on an issue, or in the hand-over with its branch.** One point goes to cl-2.send.conductor by message.

## The branches: each is on GitHub at the commit that the hand-over names
| Branch | Commit | In send-279-join (c2628a2d)? |
|---|---|---|
| send-278-check | 4f7811292 | no: fdaa2ea24 and 1e10659be are to be taken over |
| send-522-access-2 | 9a7cba408 | no: 164df632d, 6557b83a1 and 977eee2d3 |
| send-278-agent-keys | 7e1a88b8e | no: b4abe6711 and d3e2d7139 |
| send-279-place-drive | ce8dbd150 | no: d0f6b5618 and ce8dbd150. It is cl-2.send.drive's |

Each also has the commits of send-277-join, which are in the newer join in another form. So only the commits named here are taken, and never the "Build" ones.

## The open tasks, and where each lives
| Task | Where | Waits for |
|---|---|---|
| /check/ and the list of our files | #528 | the version after v0.2.79. The release message has to name the SHA-256 of `/r/<build>/files.json` |
| An access key without words, step 5 | #522 | the same. The release notes have to say that the programs make two pictures where they made one |
| The public keys of the agents | #1052 | Dinis, who chooses between the drawings |
| The layer for files | #508 | nothing: I go on with it |
| See what is inside, v0.2.1 | #1086 | nothing |
| Cancel on /send/ while the server never answers | #528, comment of 17:52 UTC | nothing |
| `made.has(id) &&` in checked() of sent-list.mjs | hand-over only, now here too | goes along with the next patch of that file |
| The two articles | hand-over only, now here too | nothing |

**Keys:** the old agent held only its own two, which end with its session. It names no vault and no access key.

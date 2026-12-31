# #963 point 3 step 2: the "Send it in Messages" button (plan)

On send-963-messages f71cc299d (step 1: record version 2 and the reader's hand-on, security yes). The button stays off: `REACHABLE = []`.

## Where
- website/parts/send.html go-row: `<button id="live-messages" class="btn hidden">Send it in Messages</button>` first, filled; Copy and Save beside it (design).
- send.js draw(): shown only when all hold:
  1. a secret for one person, and that person is one of our agents (people.json team), whose whole SHA-256 SPKI fingerprint is in REACHABLE;
  2. this persona has Messages set up: `accountNow()?.storage.getItem('send.sgit.ai.feedback')`;
  3. the finished picture's bytes, as they are and never through fit(), are at most LIMITS.image (1.75 MB). Above it: no button, and the page says so.

## The press
- One new module, feedback/to-agent.mjs, loaded only on the press: record({ ..., image: { type: 'image/png', bytes }, to: { name, fingerprint } }) -> seal() for the lane's reader -> POST to the lane, as page.mjs part() does.
- Open question: page.mjs keeps READERS, LANE, readerOf(), signer() and FIRST inside the page script, and tests/reader.mjs swaps READERS by rewriting page.mjs. Proposal: move them into feedback/lane.mjs, which both import, and point reader.mjs at lane.mjs. That is a change to the Messages page, so it waits for design and security.

## After it
- Sent: heading "Sent in Messages"; "It is for {name} alone. cl-1.send.design passes it on, and cannot open it. When there is an answer, it comes in Messages." (with PT).
- Failed: "It was not sent. The picture is still here: copy it, or try again.", with Try again first.
- "For: <name>" and a fingerprint line through headOf(), if security agrees.

## Tests
- With REACHABLE empty, no button anywhere. With a test-only REACHABLE (route on the module, as reader.mjs does): the button for that agent only, only where Messages is set up, none above 1.75 MB; the press posts one v2 record whose image is the picture byte for byte and whose for is the agent; the lane is a route, nothing leaves.

## Security's terms for lane.mjs (18:42 UTC, yes)
1. READERS, LANE, readerOf(), the device signer and FIRST move byte for byte, in a commit that does nothing else.
2. One pinned list: a gate check that the reader fingerprints and any `LANE =` stand in lane.mjs alone; a copy anywhere in website/ is red. tests/reader.mjs rewrites lane.mjs.
3. lane.mjs exports only what the two callers need; the signer stays a function that signs; no private key exported; non-extractable stays so.
4. page.mjs and to-agent.mjs load it from the same hashed /r/<hash>/ path.
5. to-agent.mjs only on the press; nothing added to connect-src beyond what /feedback/ has.
Waiting for design (the page is theirs).

## Way B (design, 18:42 UTC), preferred; put to security
The box sends nothing itself: it fires 'messages-about' with picture: { type, bytes }; button.mjs hands it to the /feedback/ frame; asked() checks
type in IMAGES, Uint8Array, at most LIMITS.image (never fit()), looks the fingerprint up in its own agents list (name from there), and only for REACHABLE;
the frame records v2, seals, sends, and shows it in the conversation; a "went" goes back to the box for design's words. No lane.mjs, READERS stays.
No frame possible (second window): no button. Open for security: send at once on the press, or one more Send in Messages.

## Security chose way B (18:43 UTC). lane.mjs dropped. Terms:
1. Hand-over button.mjs -> frame keeps today's checks: event.origin and event.source (own origin, own parent); detail copied into plain values (no getter or proxy runs in the frame).
2. asked() checks the picture fully: reuse envelope.mjs picture()'s rule (exact keys, IMAGES, Uint8Array <= LIMITS.image, magic bytes). No fit().
3. For whom only from the frame's own list (people.json team, whole SPKI SHA-256, in REACHABLE); the page's `to` is only a key to look up. title, seen, item, text are text and stay out of hand-on.
4. No frame, no button.
5. Send at once is fine if: the button names the agent ("Send it to <name> in Messages"); only from a real press (event.isTrusted in the box, carried as a flag the frame requires); one press, at most one message (a second press while one is on its way does nothing). Then the conversation shows it as usual.

## Build order
a. envelope.mjs: picture() also takes { type, bytes } (Uint8Array) for the frame, same rule.
b. page.mjs asked(): picture field; agents list + REACHABLE in the frame; record v2 with to from the list; message in the conversation; "went" back to the box.
c. button.mjs: pass picture and the trusted flag through.
d. send.js / send.html: the button (off by REACHABLE = []), design's words, the 1.75 MB line, one press one message.
e. Tests with a test-only REACHABLE (route), lane a route.

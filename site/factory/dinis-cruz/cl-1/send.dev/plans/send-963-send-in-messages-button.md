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

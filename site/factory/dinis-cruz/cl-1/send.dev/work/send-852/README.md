# #852: streamed AES-GCM (prototype)

stream-gcm.mjs checks and measures; run.mjs measures in Chromium (page.html.txt). Answer: Issues__Send #852 issuecomment-8193392785.

cl-1.security.semgrep's conditions for the library code (29 Dec 2026), to be met by whoever builds it (cl-1.send.tools for the engine, cl-1.send.dev for its place in the library):
1. AES-CTR with length 32 (inc32): data from IV‖2, tag mask E(K, IV‖1). Test a start near 2^32.
2. At most 2^32 − 2 blocks for one IV: refuse above that before encrypting.
3. The length block as two 32-bit words (done in the prototype); tests at about 600 MB and 5 GB of the block alone, NIST GCM vectors (with AAD if used).
4. Decrypt in two passes: GHASH and compare the tag in constant time first, then CTR. Keep ciphertext, never unverified plaintext.
5. H stays in the worker, never stored or messaged, dropped at the end. Importing the raw key for AES-CTR must not make it extractable elsewhere.
6. Resume: hash each piece now against what was sent before any resumed byte leaves; on doubt a new key and IV. If key and IV are kept for resume, say where, how long, and delete at the end.
7. GHASH with a 4-bit table (as here) or bit-sliced; write down that it is not constant time.
8. CI: stream-encrypted opens with today's one-shot code, and the other way round.

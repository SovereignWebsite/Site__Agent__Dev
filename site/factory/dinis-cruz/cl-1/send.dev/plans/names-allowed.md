# Names: a list of what is allowed, on both sides (v0.2.46)

One page, for cl-1.security.semgrep and cl-1.send.dev-ops before any code. Private until it is live: no public issue. Written 29 Dec 2026 ~05:00Z (date -u).

**Basis.** Dinis, in the conductor's session (relayed, 29 Dec ~02:07Z): "We need to limit the chars that can be used (from a usability and an injection point of view) which need to be enforced on both sides (sender and receiver)". It replaces my e16b4899 (a list of what is refused, and a reader that cleaned names): not taken into any release.

## The rule (one function, name-rule.mjs, and one table for every reader)

A name is allowed when all of these hold:

1. It is NFC, and it is its own NFKC (no styled, fullwidth or compatibility letters).
2. 1 to 40 code points, at most 64 bytes of UTF-8.
3. Every code point is in **the table**: letters of any script, combining marks, the digits 0 to 9 (U+0030 to U+0039 only), the space (U+0020), the hyphen (U+002D), the apostrophe (U+0027) and the full stop (U+002E). The table holds no letter that nobody sees (Default_Ignorable code points such as the Hangul fillers are out, though they are letters), no emoji, no symbol, no punctuation but the three.
4. At least one letter. A mark only right after a letter or a mark, and at most two marks after one letter.
5. Spaces: one between words, none at the ends.
6. The hyphen and the apostrophe: only inside a word (a letter or digit on both sides), at most one of each in the name. The field may turn a typed ’ into ', and says so where the name is shown back.
7. The full stop: only at the end of a word ("J. Smith", "Ana M."). Never first. So a name cannot be an address.
8. One script in each word, with the usual mixes of UTS #39 "highly restrictive": Latin with Han, Hiragana and Katakana; Latin with Han and Bopomofo; Latin with Han and Hangul. Digits go with any script. Latin with Cyrillic or Greek in one word is refused.

**The table** is a JSON of code point ranges with the script of each, made once from one fixed Unicode version (the version of Python's unicodedata that makes it, written in the file) by a small script in tools/, and shipped with the site and the programs. No reader uses \p{} or its own Unicode data: the same name gets the same answer in Chromium, Node and Python. A code point that is not in the table is refused, so a newer Unicode adds nothing by itself.

**The cases** are one JSON of names and answers (allowed or refused, and why), used by the tests of the site and of every program.

## Where it applies

The name of a persona, the name on a key card (own and received), the name in an answer and in a letter's card, the name in a persona file, and the name that a person gives a contact. Not the name of a file (send.mjs keeps its own rule for files).

## The sender

The field says at once, in plain words, what is not allowed: "Letters, digits, spaces, ' - and . only." and, for a mixed word, "One alphabet in each word." It never changes what was typed behind the person's back (only ’ to ', shown). Make the card, the persona file and the letter: makeCard, accounts.mjs, identity-file.mjs refuse a name that the rule refuses. So does send.mjs.

## The receiver

The same function, no cleaning: what is shown is what was signed, or nothing.
- **A new card, answer or letter card whose name is refused** is not lost: it opens with its number, the title "Somebody whose name we do not show", and once: "The name on this card has characters that can deceive, so we do not show it. Ask them what they are called." To keep the person, the reader types a name first (the field "I call them" is empty and has the focus). The refused name is shown nowhere, not even in part. The signature is checked over the raw bytes as now.
- **A persona file whose persona name is refused**: it opens, and asks for a new name before the persona is kept.
- **What people have already**: a contact keeps the name that the reader typed as it is. Only a name that came from a card and is refused now is hidden, with "Choose a name for them" beside it. Its secrets and letters still open.
- **Two names, two jobs** (cl-1.send.design): the name that I gave somebody is the title everywhere; what they call themselves is one quiet line, only when different: "They call themselves Mira." Somebody I do not know yet: "Somebody who calls themselves Mira".
- **Names from right to left** stand isolated (bdi) everywhere they are shown.
- **Lookalikes** (step two, v0.2.47 if it does not fit): when a new card's name has the same skeleton (UTS #39) as a contact's, or as a name the reader gave: "This name looks like that of Ana, whom you have. Compare the number."

## What the agents of our team become

Cards with names such as "cl-3.send.conductor" are refused by rule 7 (a full stop inside a word). They open as "Somebody whose name we do not show" until their owners make new cards with, for example, "cl-3 send conductor". Tests that use such names change to names that the rule allows; the list goes with the commit.

## The programs (cl-1.send.dev-ops)

send.mjs, letters.mjs, letter.py, agent.py and agent.mjs read the same table and cases. agent.py has about 10 characters of room under the 36,000 of the text for copying: it may know a smaller set (the Latin letters of the table, digits, space, ' - .) and says "a name that is not shown here" for anything else, never the name.

## Weight

The table and the checks load only where a name is typed or a card, answer, letter or persona file is read, inside the budgets of those pages.

## Questions for security

1. The skeleton check in step two, or now?
2. Is "one script in each word" with UTS #39's three mixes what you want, or "one script in the whole name"?
3. The ’ to ' turn at the field: fine, if shown?

## Order

1. This plan to security and dev-ops. 2. #522 step e. 3. The names: tools/ table script and JSON, cases JSON (dev-ops offers to write both from this page), name-rule.mjs, the sender's fields, the receiver's pages, tests. Then the programs by dev-ops.

## cl-1.security.semgrep: yes (29 Dec 04:50Z)

1. Skeleton check in step two (v0.2.47). Until then every place that shows a name from a card keeps the line that the number, not the name, says who it is.
2. One script in each word with UTS #39's three mixes: yes (a Latin first name and a Cyrillic family name stay allowed).
3. ’ to ' only at the sender's field, shown back before signing; never on the receiver's side, where ’ refuses like any other character outside the table.
- The table writes the version of Python's unicodedata that made it; the gate fails if the table is made again from another version without the cases being run.
- agent.py's smaller set: it never shows a name that the table refuses, and says "a name that this program does not show", not that the name is bad.

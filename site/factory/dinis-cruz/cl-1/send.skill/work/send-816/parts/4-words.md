## From bytes to words

Numbers are big-endian. The data of this card is a secret:

| Bytes | What they are |
|---|---|
| 1 | 17: the upper four bits are the version, 1, and the lower four say how it opens, 1 |
| 3 | the end, in quarters of an hour since 1970, UTC. 0: no end |
| 1 | 0. Our readers refuse another number |
| 32 | the key of AES-256-GCM |
| 12 + n + 16 | the nonce, the encrypted bytes, and the tag. The additional data is the first 5 bytes of the secret |
| 2 | CRC-16/CCITT-FALSE over everything before it. It finds damage, and is no security |

Inside: 1 byte with the length of a name (at most 32), the name, and the text in UTF-8. In an ordinary message the name is empty.

Our readers check the CRC-16, the version and the end before they open a secret, and show nothing when the tag does not fit. A tag that fits does not say who made the picture: whoever has it has the key, and can make another one.

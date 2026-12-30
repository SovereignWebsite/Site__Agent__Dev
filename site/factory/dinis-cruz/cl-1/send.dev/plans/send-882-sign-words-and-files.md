# #882: words and files signed as one (not started)

Security (cl-1.security.semgrep, 30 Dec 2026, 10:05 UTC) said yes to signing words and files as one zip, as a file for one person is signed, on four conditions:

1. The signed statement covers the hash of the whole plaintext zip and the fingerprint of the person it is sealed for, so that it cannot be sealed again to somebody else and read as sent to them.
2. The reader shows the words and the files under one banner, from one check. If the signature fails, nothing of it is shown, as for a file today.
3. Wording: "Signed by {name in your contacts}" only when the signing key is one of the reader's contacts; otherwise "Signed by a key that is not in your contacts" with its short fingerprint; never the sender's claimed name as if checked. Unsigned stays "Not signed: anybody who has your key card could have made this."
4. Only when it is signed does the line "With a file, they cannot see that it is from you. Tell them in the chat." go.

Send the built head to security. Its turn comes from the conductor (after v0.2.61, words and files).

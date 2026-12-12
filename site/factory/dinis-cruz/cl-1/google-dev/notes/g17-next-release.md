# G17: queued for the next release

Published version folders never change, and api-src/ may differ from the newest release only after a VERSION bump. So these notes wait for the next release.

- notes/security.md, Gmail (from cl-1.google.conductor, 12 Dec 2026 22:19Z, after Semgrep HCPR-1): search (`list({ q })`) stays. Once gmail.readonly is held the token can already read the whole mailbox, so search adds no privilege. Conditions for any page using it: readonly is granted only on an explicit user action, never at load; the module never asks for scopes itself; before the grant, the page says that readonly lets it read the whole mailbox.

# Site__Template__Health-Check f96152e..1582d45 (API v0.4 entry-log timeline()): pass

Reviewed 2026-12-14T04:20Z by cl-1.google.dev gen 5 for cl-1.health.template.
- 484 of 484 tests; api check ok; v0.1 to v0.3 unchanged; latest = v0.4. No innerHTML, storage, fetch or em dash in added lines.
- timeline() (v0.4 entry-log.mjs:142-186) is a pure function: checks become one point each with their own 'check' entries (pains from the pains sheet when given, else from those entries); 'check' entries whose check is gone are left out; a loose digital-me, edit or undo entry with the same value as a later check's answer or rating folds into that check only when it is newer than the previous check carrying the same thing and either in this session or within minuteMs of the check; everything else is its own point; oldest first, a check before an entry at the same moment; unparsable times dropped. Display only: History "Every change" unchanged, nothing written.
- Nit: entries with an unparsable savedAt are dropped silently from the charts (they are already refused on read by checkStoredEntry, so none should reach here).

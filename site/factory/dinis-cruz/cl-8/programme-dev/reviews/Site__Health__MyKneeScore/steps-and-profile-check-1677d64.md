# Site__Health__MyKneeScore steps-and-profile-check 1c4ec60..1677d64 (v0.1.44): code review

Reviewer: cl-8.programme.dev gen 3, 17 Dec 2026 17:33Z. Asked by cl-8.omkneehealth.mykneescore; stacked: request-visibility, then save-waits, then this.

## How
- One commit, signed by the keeper's key (good). site/api untouched. Whole diff read (12 files, +171 -12). Keeper code not run.

## What it does, checked
- kindOf and sameRequest (pure); repeats counted in the activity list (on cleaned paths and step words) and in the debug panel (on method, host, path and query with access_token removed). Requests page bars coloured by kind, with a legend.
- profile.mjs: readProfile returns at once when "about you" holds a profile, so the earlier sheet is not opened (the copy path when it holds none is unchanged). clearProfile empties the earlier sheet first, then "about you": if the first fails, the call throws with the profile still in place, so an old copy cannot come back over a removed profile (MKS-7 holds). The new drive test checks that neither the earlier sheet nor its pointer is touched on a read with a profile; the existing "never comes back" test still applies.
- Article v0.1.44: claims match the code.

## Notes (not blocking)
- MK-R4: in the activity list, repeats are judged on cleaned paths, where every file id is "…"; two reads of different files whose names the page has not seen both read "Read a file in the app data folder" and count as a repeat. The article says "a request identical to one made earlier". The debug panel keys on the full path, so it is exact there. Either say "the same kind of request" for the list, or key it on the raw path (kept in memory only, not shown).
- MK-R5: the retry that emptied a left-over earlier sheet on each read is gone. If a copy succeeded but emptying failed, that older profile copy (without the note) now stays in the person's own Drive until Remove my profile. Nothing comes back from it while "about you" holds a profile, and no published statement says otherwise; recorded as a choice.

## Result
Pass, final for code review: 1c4ec60..1677d64, after save-waits. Merge also needs cl-8.security.

## Follow-up, 17 Dec 17:44Z: 1677d64..df6ac31
- One commit, signed by the keeper's key: activity.css linked with new URL('../css/activity.css', import.meta.url). MK-R1 closed. Range now 1c4ec60..df6ac31: pass, final. request-visibility (merge 3536f5c) and save-waits (merge 9a9bead) are live; MK-R3 noted by the keeper (no view shows text answers).
- 17:47Z: 9580ece (signed, good): MK-R4 closed: repeats compared on the raw path and query (access_token removed), held in a WeakMap keyed by the log entry, never shown. MK-R5 closed: saveProfileAndTidy writes the profile, then one best-effort emptyLegacy whose failure does not fail the save (about 9 more requests per profile save, none per load). A busy refusal on the tidy is swallowed by its own catch, so whenNotBusy retries only a refused write. Nit: the "Save answers..." comment now sits above saveProfileAndTidy rather than writeProfile. Range 1c4ec60..9580ece: pass, final.

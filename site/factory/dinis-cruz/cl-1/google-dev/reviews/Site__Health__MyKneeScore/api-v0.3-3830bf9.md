# Site__Health__MyKneeScore api-v0.3 a5242e0..3830bf9: pass

Reviewed 2026-12-14T04:06Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore (family decision 2b3cdbf).
- site/api/v0/v0.3 identical (diff -r) to Site__Template__Health-Check 8fd6e02; v0.1 removed; nothing loads v0.1 or api/latest. 23 of 23 tests.
- mks-store.mjs: configure({ ...config }, { lock: true }) imported from ../api/v0/v0.3/site-config.mjs, the same prefix as drive-store and gis (one module instance); every key of the site's config.js is a v0.3 config key and configure accepts it (productName My Knee Score, origin https://mykneescore.health.sovereignweb.site; tried in node). createDriveStore with staySignedIn true gives persist 'device'. Sign out goes through the API's signOut (forgetDevice clears g17.device.v1.*; no revoke, as the privacy text says).
- Privacy: kept in this browser up to the hour, survives closing the browser, anyone on the same browser profile in that hour is signed in, sign out on a shared computer, Google withdraws at the hour's end. My area line updated.
- v0.1-saved rows read, edit and delete under v0.3: the keeper's check with the fake Google (main sheet stays enc2 in v0.3, so consistent); fake gains sheet metadata GET and batchUpdate deleteDimension.

## 2a76579 (2026-12-14T04:08Z): pass
Test only (tests/api-pin.test.mjs: configure() accepts config.js). 24 of 24 tests. Range a5242e0..2a76579 passes.

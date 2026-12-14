# Site__Health__MyKneeScore seed-menu-phone f335b1a: pass

Reviewed 2026-12-14T00:42Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore. Branch cl-1-health-mykneescore/seed-menu-phone, dev..f335b1a, one commit, signed by the keeper's key in the repository (verified).

One value in site/css/family.css: on phones the seed's corner menu offset (--family-top) goes from 4rem to 5.6rem (89.6px), below the two-line family bar whose bottom the commit gives as 76px, so about 13.6px clear; desktop (min-width 900px) unchanged at 2.4rem. CSS only: no script, no new selector, no external resource. Phone and dark-mode passes are the keeper's (not re-run here).

# Stepdown

A 16-bed cardiac surgery ICU board. Admit a patient, record each day what is keeping them in ICU, send them to the ward, and see a predicted length of stay. Includes a EuroSCORE II calculator.

Works offline. By default everything typed is kept in that browser on that device. Syncing is optional: it is off until someone taps Start syncing. Stays are then encrypted in the browser with a key made from the sync code (AES-GCM, HKDF) and stored on a Cloudflare Worker with a D1 database in the EU (`sync-server/`). The server never receives the code or the key. Anyone with the code can read and change the board. It does not share data with the copy inside Claude. Move everything between copies, including patients in ICU now, with Export all data and Import all data in the Log. Clearing the browser's website data deletes the stays, so export regularly.

Predictions start from published UK figures and estimates, then learn from the stays entered. They are not validated and do not replace clinical judgement. Not a medical device.

Never commit patient data to this repository. In the app, use initials or a code, not names or NHS numbers.

When `index.html` changes, change the version in both `sw.js` and the `PV` line near the end of `index.html` so phones pick up the update.

# UK surgical finder

Patient postcode in, local hospital and the right inpatient service out. For clinicians referring or repatriating adult NHS patients across the UK.

**Unofficial.** Not an NHS or network product, and not a substitute for local pathways. Compiled 30 December 2026 from public pages. What you type stays in the browser.

## Updating
Edit `hospitals.json`, one hospital per line:

- `s`: cardiac, thoracic, vascular, neurosurgery, major trauma, stroke unit, thrombectomy, ECMO, heart or lung transplant, heart attack centre, adult congenital heart surgery, kidney unit, liver transplant, burns, spinal injuries. 1 yes, 0 no, 2 confirm, 3 weekdays only.
- `net`: named centre for a service, as `{service number: [hospital id, 1 confirmed or 0 likely]}`, counting services from 0.
- `ph`: phone. `ok`: 1 if checked on a public page. `ed`: 1 if it has an emergency department. `eh`: its hours, only if not open all night.
- `nat`: L London, E England, S Scotland, W Wales, N Northern Ireland, I Channel Islands and Isle of Man.

## Data credits
Sources are listed at the foot of the page. Stroke teams in England, Wales and Northern Ireland come from [stroke-maps](https://pypi.org/project/stroke-maps/), MIT licence, copyright 2023 stroke-modelling (see `LICENSE-stroke-maps.txt`). Postcode positions come from the ONS Postcode Directory, February 2026 (Open Government Licence v3.0), with 2016 open data for Northern Ireland and retired postcodes. Contains OS data © Crown copyright and database right 2026. Contains Royal Mail data © Royal Mail copyright and database right 2026. Source: Office for National Statistics licensed under the Open Government Licence v3.0.

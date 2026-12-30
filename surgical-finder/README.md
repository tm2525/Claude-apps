# UK surgical finder

Patient postcode in, local hospital and the right inpatient service out. For clinicians referring or repatriating adult NHS patients across the UK.

**Unofficial.** Not an NHS or network product, and not a substitute for local pathways. Compiled 30 December 2026 from public pages. What you type stays in the browser.

## Updating
Edit `hospitals.json`, one hospital per line:

- `s`: cardiac, thoracic, vascular, neurosurgery, major trauma, stroke unit, thrombectomy, ECMO, transplant. 1 yes, 0 no, 2 confirm.
- `net`: named centre for a service, as `{service number: [hospital id, 1 confirmed or 0 likely]}`, counting services from 0.
- `ph`: phone. `ok`: 1 if checked on a public page. `ed`: 1 if it has an emergency department.
- `nat`: L London, E England, S Scotland, W Wales, N Northern Ireland.

## Data credits
Sources are listed at the foot of the page. Stroke teams in England, Wales and Northern Ireland come from [stroke-maps](https://pypi.org/project/stroke-maps/), MIT licence, copyright 2023 stroke-modelling (see `LICENSE-stroke-maps.txt`). Postcode positions come from open data (2016): contains OS data and Royal Mail data, Crown copyright and database right.

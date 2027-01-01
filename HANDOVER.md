# Handover: combining the revision apps

Read this first if you are a new chat working on this repository.

| App | Live | Built from | Rebuild |
|---|---|---|---|
| Notes (ST4/FRCS) | /st4/ (same build also at /frcs/) | `st4-src/` (text in `md/` and `content/`, drawings in `figs*.py`, positions in `placements/`, calculators in `calcs/`) | `cd st4-src && python3 build.py` |
| Flashcards | /st4cards/ | `st4cards-src/` (cards in `cards/*.json`) | `cd st4cards-src && python3 build.py`, after the notes |
| Angiogram Reading System | /angio/ | `angio/index.html` (one file) | none |
| Angiogram and ECG cards | /angiocards/ | `angiocards-src/` | `cd angiocards-src && python3 build.py` |
| Stepdown (ICU board) | /stepdown/ | `stepdown/index.html` (one file) | none; change the version in `stepdown/sw.js` |

Live site: https://tm2525.github.io/Claude-apps/

- Do not hand-edit `st4/index.html`, `frcs/index.html` or `st4cards/cards.json`: the build overwrites them.
- The notes page is about 42 MB and the notes folder about 51 MB. Load other apps on demand; do not paste everything into one page.
- Each app works offline through its own `sw.js`, and saves progress in the browser. Keep the saved keys, or progress is lost.
- More than one chat commits here. Pull before you start and again before you push.
- Existing links look like `/st4/#k2/k2--section-name`. Keep them working.
- Drawings must be original. Every statement keeps its source.

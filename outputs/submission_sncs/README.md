# SN Computer Science submission package

A copy of the Artificial Intelligence Review package (`outputs/submission/`, left untouched), switched to *SN Computer Science* (Springer Nature, journal 42979) on 26 November 2026.

| # | Deliverable | File |
|---|---|---|
| 1 | Flat LaTeX source (tex, cls, `sn-vancouver-num.bst`, bib, bbl, Fig1–3 .eps with .pdf twins, orcid.png) and the compiled PDF | `Opol_et_al_SNCS_source.zip`, `Opol_et_al_SNCS_manuscript.pdf` (unzipped copy in `source/`) |
| 2 | Supplementary Information | `ESM/ESM_1.pdf` (Online Resource 1: Tables S1–S4), `ESM/ESM_2.xlsx` (Online Resource 2: audit files) |
| 3 | Requirements checklist against the SNCS guidelines | `03_requirements_checklist.md` |
| 4 | Change log (SNCS changes at the top, AIR history below) | `04_change_log.md` |
| 5 | Draft cover letter (retargeted to SNCS) | `06_cover_letter_draft.md` |
| 6 | Text for the submission system | `07_submission_interface_text.md` |
| – | Carried over from AIR, still valid as background | `05_open_questions.md`, `08`–`11` |

What changed for SNCS: numbered citations in square brackets (Vancouver style of the same template), a structured abstract (Purpose / Methods / Results / Conclusion), colour figures, the "online version" sentence removed from the Supplementary information, and plural wording for the six authors in the declarations. Details in `04_change_log.md`.

Rebuild everything (the SNCS-specific edits are the last block of `_build/edits.py`):

```
cd outputs/submission_sncs/_build
python -I make_figures.py     ../../../research/slr ..
python -I build_manuscript.py ../../../research/slr ..
python -I make_esm.py         ../../../research/slr ..
cd ../source && ../../../tools/tectonic.exe manuscript.tex
cd ../_build/esm_src && cp ../../ESM/ESM_1.tex . && ../../../../tools/tectonic.exe ESM_1.tex && cp ESM_1.pdf ../../ESM/
cd ../.. && python -I _build/check_order.py . ; python -I _build/check_numbers.py ../../research/slr .
```

Note: `source/references.bib` differs from the AIR copy in three entries (the arXiv preprints are `@techreport` so the Vancouver style prints their year). The ESM keeps its author-year list in `_build/esm_src/`.

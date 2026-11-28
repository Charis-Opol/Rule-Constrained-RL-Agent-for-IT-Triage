# IEEE Access submission package

This is the systematic literature review retargeted to *IEEE Access* on 27 November 2026. IEEE Access offers a reduced article processing charge to authors in low-income countries (see Q3 in `05_open_questions.md`). The input is the SN Computer Science package (`outputs/submission_sncs/`), because it holds the latest approved text: six authors, the revised title, and Appendices A–D moved to supplementary files. That package and the AIR package (`outputs/submission/`) are left untouched.

| # | Deliverable | File |
|---|---|---|
| 1 | Manuscript PDF (IEEE Access template, 19 pages) | `Opol_et_al_IEEE_Access_manuscript.pdf` |
| 2 | Flat LaTeX source: `manuscript.tex`, `references.bib`, `manuscript.bbl`, the template files (`ieeeaccess.cls`, `IEEEtran.bst`, `spotcolor.sty`, fonts, logos), figures `opol1`–`opol3` (.pdf and .eps) | `Opol_et_al_IEEE_Access_source.zip` (unzipped copy in `source/`) |
| 3 | Supplementary File 1 (Tables S1–S4) and Supplementary File 2 (audit workbook) | `supplementary/opol_supplementary_1.pdf`, `supplementary/opol_supplementary_2.xlsx` |
| 4 | Requirements checklist against the IEEE Access guidelines | `03_requirements_checklist.md` |
| 5 | Change log | `04_change_log.md` |
| 6 | Open questions for the authors (must be answered before submitting) | `05_open_questions.md` |
| 7 | Draft cover letter | `06_cover_letter_draft.md` |
| 8 | Text for the IEEE Author Portal | `07_submission_interface_text.md` |

## Rebuild

The manuscript is generated. Make text changes in `outputs/submission_sncs/_build/edits.py` and rebuild that package, or add IEEE-only changes to `_build/convert_access.py`. Do not edit `source/manuscript.tex` by hand.

```
cd outputs/submission_ieee_access/_build
unzip -o ACCESS_latex_template_20240429.zip -d template
python -I convert_access.py ../../submission_sncs template/ACCESS_latex_template_20240429 ..
cd ../source
pdflatex manuscript && bibtex manuscript && pdflatex manuscript && pdflatex manuscript
cp manuscript.pdf ../Opol_et_al_IEEE_Access_manuscript.pdf
cd ../_build/esm_src
pdflatex opol_supplementary_1 && bibtex opol_supplementary_1 && pdflatex opol_supplementary_1 && pdflatex opol_supplementary_1
cp opol_supplementary_1.pdf ../../supplementary/
cd .. && python -I check_numbers_access.py ../../submission_sncs ..
```

Then rebuild the source ZIP from `source/`, leaving out `manuscript.pdf` and the `.aux`, `.log` and `.blg` files.

**Compiler.** The IEEE Access class needs pdfLaTeX: it loads its fonts with `\pdfmapfile` and its colour with `\pdfobj`, so Tectonic (XeTeX) fails on it. The package was built with MiKTeX 25.12 (pdfTeX 4.23), which is now installed. The SN Computer Science and AIR packages still build with Tectonic.

**Checks run on 27 November 2026:**
- `check_numbers_access.py`: the body has 466 numbers in both versions, with none added or lost. The abstract numbers match too (the IEEE abstract writes "seven", "five", "four" and "three" as words).
- BibTeX reports 0 warnings, and LaTeX reports no undefined references or citations.
- All remaining overfull-box warnings are ones that IEEE's own sample `access.tex` also produces (the header rule and `\maketitle`), apart from one line in the Data Availability section that is 2.4 pt too wide.

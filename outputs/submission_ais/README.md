# Autonomous Intelligent Systems submission package

The systematic literature review, prepared on 1 December 2026 for *Autonomous Intelligent Systems* (Springer, journal 43684). The text is the full article from `outputs/submission_sncs/`, with the author names, ORCID iDs, biographies and abstract from the IEEE Access package. Both are left untouched.

| File | Upload as |
|---|---|
| `Opol_et_al_AIS_source.zip` (unzipped in `source/`) | Manuscript source, LaTeX, article type Review |
| `Opol_et_al_AIS_manuscript.pdf` | Compiled manuscript, 37 pages |
| `ESM/ESM_1.pdf`, `ESM_2.xlsx`, `ESM_3.zip` | Supplementary Information (Online Resources 1–3) |
| `source/Fig1.eps`–`Fig3.eps` | Separate figure files, if asked (also in the ZIP) |
| `word/` | Earlier Word version with the same text; not needed |
| `Cover_letter.docx` | Cover letter (add the date) |

## Guideline check

| Requirement | Status |
|---|---|
| Word, or LaTeX with the Springer Nature template | LaTeX, template of December 2024 (the general rule accepts .docx or LaTeX; the Text Formatting section says LaTeX for manuscripts with mathematical content) |
| Title, authors, affiliation, corresponding e-mail, ORCID iDs | Met, all six iDs |
| Abstract 150–250 words, no undefined abbreviations or references | 243 words; names of databases and publishers kept |
| 4–6 keywords | 6 |
| Decimal headings, at most three levels | Met |
| Citations [1-3, 7], numbered in order of first use | 55 references, checked by script |
| Reference style, abbreviated journal names, full DOI links | Template style `sn-aps`, which matches the journal's examples and its 2025 reviews |
| Tables with table function, captions, letter footnotes | 15 tables, met |
| Figures in text, bold "Fig. 1", no final punctuation, RGB, 8-pt Arial, alt text | Met; vector PDF and EPS with embedded fonts (alt text in the Word version only; captions describe each figure) |
| LLM use documented in Methods | Section 2.11 |
| Statements and Declarations (funding, interests, ethics, consent, data, code, contributions) | Met |
| Author biographies under 100 words | Met |
| Supplementary files named ESM_n, cited as Online Resource n, with captions | Met |

## Before you submit

1. **Invited reviews.** The journal's aims page says it publishes "peer-reviewed original, invited survey and review papers". The guidelines list Review as an ordinary type. Ask the editorial office first; the cover letter also states that the paper was not invited.
2. **Fee.** A search result quoting the journal's home page says the article charge is "currently covered by Tongji University". Confirm this on the Springer page; it could not be opened from here.
3. **AI and the text.** The declaration is unchanged, as the authors asked. It covers the conduct of the review. Springer also expects a declaration if AI generated text beyond copy editing. If that applies, add a sentence to Section 2.11.
4. **Co-authors.** Each must approve this version, the order of names and the competing-interests statement.
5. **Framing.** "The project" and "Chapter Two" are kept as the authors chose. A reviewer may object; `submission_sncs/11_framing_proposals.md` has ready edits.
6. **Similarity check.** None was run. The overlap with the project report is declared.
7. **References.** [2], [7] and [18] are arXiv preprints, for which the guidelines ask for published or accepted work. The journal's own 2025 papers cite preprints. No published version of [2] was found in a web search; [7] and [18] were looked up in Crossref only. Pages for [6] and [15] were not found. Crossref gives 2024 for the proceedings of [54]; the review counts it as 2025.

## What changed

- Springer Nature LaTeX template, numbered citations in the journal's style, affiliation Mukono, biographies without gendered pronouns.
- Online Resource 3 added. The earlier text said the scripts were in Online Resource 2, but that workbook holds none. One clause in Section 2.10 and the availability statements were corrected.
- References completed from Crossref (author lists, pages, two DOIs). CEUR paper link added to [33]. Conference name of [54] corrected.
- No result, count or rating changed: `_build/check_numbers_latex.py` finds all 482 source numbers and one more (the "3" of Online Resource 3).

## Rebuild

In `_build`: `bash build_latex.sh <unzipped sn-article-template folder>`, `python -X utf8 check_numbers_latex.py`, `python make_zip.py`. Text edits go in `common.py`, so a rebuild does not lose them. `make_extras.py` rebuilds the supplementary files and cover letter, and `build_word.py` the Word version. pdfLaTeX (MiKTeX) is needed, with the `sttools` package, installed on 1 December 2026.

The template class asks for `sn-APS.bst` while the template ships `sn-aps.bst`; the copy in `source/` uses the capital name so that it also compiles on Linux.

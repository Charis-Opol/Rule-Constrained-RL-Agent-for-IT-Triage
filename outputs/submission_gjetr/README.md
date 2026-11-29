# GJETR submission package

The systematic literature review, retargeted on 29 November 2026 to the *Global Journal of Engineering and Technology Review* (GJETR; the site also calls it "Research"). The source is the IEEE Access manuscript in `outputs/submission_ieee_access/`, which is left untouched. The text was condensed to fit the journal's limit.

| File | Use |
|---|---|
| `Opol_et_al_GJETR_manuscript.docx` (+ PDF) | Full manuscript in the journal template, with authors |
| `blinded/GJETR_manuscript_blinded.docx` (+ PDF) | Same text without names, university, ORCID iDs or acknowledgments, for double-blind review |
| `supplementary/`, `blinded/Supplementary_*` | Supplementary File 1 (Tables S1–S8) and File 2 (audit workbook), named and blinded |
| `Cover_letter.docx` | Draft cover letter |

## Requirements check

Rules are from the Word template and the journal's Author Guidelines, Submission Checklist, Publication Fees, Plagiarism Policy, Authorship and Peer Review pages, read on 29 November 2026.

| Requirement | Status |
|---|---|
| Title at most 12 words | 12 (subtitle "of Investigation, Action and Escalation" dropped) |
| Structured abstract, at most 250 words | 236 |
| Keywords: 3–6 (site), 4–8 (template) | 6 |
| Length 4,000–10,000 words with references, tables and figures | About 9,650 (Word count) |
| Template sections, Times New Roman, 14/10/9 pt, italic captions, hanging references | Met; references are left-aligned, because justified DOIs leave wide gaps |
| Consistent citation style (APA, Harvard or MLA) | APA 7, author–date, in the template's numbered list |
| At least 25 references, recent | 55, of which 47 are from 2021 or later; 3 are arXiv preprints |
| Word file | Yes |
| Plagiarism, conflict, funding, ethics and contributorship statements | Present; see AQ4 and AQ5 |
| Emails for all authors; postal address and phone for the corresponding author | **Missing: AQ1, AQ2** |
| Cover letter; copyright form | Letter drafted; the form comes from the journal |
| Fee | US$30 for up to 20 pages; the manuscript has 13 |

## Author queries (highlighted yellow in the manuscript)

- **AQ1** Emails of the five co-authors.
- **AQ2** Your postal address and phone number.
- **AQ3** The AI-use sentence now says that the assistant condensed and formatted this version. Confirm the wording once you have revised the text yourselves. The journal's pages that were read state no AI policy.
- **AQ4** Run a similarity check. The journal screens above 15%, and the project report shares wording with this paper. Remove the marker once done.
- **AQ5** Each co-author must read and approve this shorter version before the contributorship sentence is true.

Not in the manuscript, but needed before submission:

- **Simultaneous submission.** The journal's checklist asks you to confirm that the work is not under consideration elsewhere. If it is at IEEE Access, *SN Computer Science* or *Artificial Intelligence Review*, withdraw it first and wait for confirmation.
- **The journal itself.** It is indexed, by its own account, in CrossRef, OpenAIRE and Zenodo. Its home page still holds an unedited placeholder for indexing, uses two names for the journal, lists different contact addresses, and states review times of "1–2 weeks" and "within three months". Check with your supervisor that the university accepts it.
- **References still incomplete** (not found, so not invented): pages for Alshiekh et al. (2018) and Madras et al. (2018), and a URL for Kovtun et al. (2026) and Kitchenham and Charters (2007). Joshi et al. (2023) could not be checked, because OpenReview blocked automated access.
- **Khozam et al. (2025).** Crossref gives December 2024 for the proceedings and July 2025 for online publication. The review counts it as 2025, so 2025 is kept.

## What changed from the IEEE Access version

- **Moved to Supplementary File 1:** keywords (S5), IEEE Xplore string (S6), extraction form (S7) and traceability matrix (S8). Tables S1–S4 are unchanged.
- **Removed from the article** (still in S1 or the audit workbook): abbreviations table, objectives table, PRISMA reconciliation table, and the lists of reports not retrieved and excluded. Biographies are not used by this journal.
- **New structure:** background and gaps form a Literature Review; interpretation moved from Results to Discussion; limitations moved into the Discussion; future research moved into the Conclusion.
- **Shortened:** every section, including the eligibility table and checklist wording. The text no longer lists the retrieval priority groups, the 630 proceedings volumes in Methods (now in Limitations), or the abstract-less records removed (four).
- **References:** author lists that ended in "others" were completed from Crossref (Chen 2020, Ding 2023, Wang 2023, Page 2021) and arXiv (Levy 2026). Missing pages and two DOIs came from Crossref. Journal names are in full. Şahin is spelled with its cedilla.
- **Figures** redrawn in Times New Roman with the same data; Figure 1 now points to Table 4.

## Checks run

`_build/check_numbers.py`: no number in the article is absent from the IEEE Access source; Tables 4, 6 and 7 match row by row and Table 5 matches in order; every source citation is kept and none is added. The blinded files were searched for names and the university. No similarity check was run.

## Rebuild

In `_build`: edit `content.txt` (text) or `build.py` (tables, front and back matter), close Word, then run `bash run.sh` and `python -X utf8 check_numbers.py`. `make_supplement.py` and `make_figures.py` rebuild the other files. Edits made directly in Word are lost on rebuild.

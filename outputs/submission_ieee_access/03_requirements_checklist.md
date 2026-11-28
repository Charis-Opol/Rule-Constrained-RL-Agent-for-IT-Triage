# IEEE Access requirements checklist

Sources (read on 27 November 2026): the IEEE Access pages *Preparing Your Article* (https://ieeeaccess.ieee.org/authors/preparing-your-article/), *Submission Guidelines* with its checklist (https://ieeeaccess.ieee.org/authors/submission-guidelines/) and *Article Processing Charges* (https://ieeeaccess.ieee.org/about/article-processing-charges/); the IEEE Author Center page on submission and peer-review policies; and the instructions inside the template `access.tex` (29 April 2024). Rules that are not on those pages are marked "template".

| Requirement | Source | Status |
|---|---|---|
| Double-column, single-spaced, IEEE Access template (Word or LaTeX) | Submission guidelines | Done: `ieeeaccess.cls` from the April 2024 template |
| Both a LaTeX file and a PDF at upload, with the same content | Submission guidelines | Done: the source ZIP and the PDF are built from the same `manuscript.tex` |
| File size under 40 MB | Submission guidelines | Done: source ZIP 1.7 MB, PDF 0.5 MB |
| All authors in both the source and the PDF | Checklist item 5 | Done: six authors |
| Article type | Submission guidelines | **Choose "Survey"**: the guidelines name a systematic literature review as their example of this type |
| Survey content: need and novelty, scope, research questions, inclusion and exclusion criteria, search and screening, structured comparison, trends and gaps, conclusions, future directions | Submission guidelines (Survey) | Covered by Sections I–VII and Tables 2–5. "Need and novelty relative to recent surveys" rests on the Introduction's account of the earlier thematic review; see Q8 |
| Abstract: one paragraph, 150–250 words, no abbreviations, references, equations or tables | Template | Done: 243 words in one paragraph. "IT" and "PRISMA" are written out; IEEE Xplore and ACM are names |
| Keywords: 3 to 10, in alphabetical order | Checklist item 12; template | Done: 6 keywords, alphabetical. They are also selected in the portal |
| Abbreviations defined again at first use in the body | Checklist item 11 | Done (unchanged from the SNCS text, which defines them in the body and lists them in Table 1) |
| Under 20 pages recommended (no hard limit, no overlength charge) | Checklist item 17; APC page | Done: 19 pages including references and biographies |
| Biographies for all authors, below the references | Checklist item 6 | **All six written.** Only Raymond Ian Osolo's degrees are still an `[AQ2]` placeholder (Q2) |
| ORCID for the submitting author, public and populated | Checklist item 4 | Charis has ORCID 0009-0003-7417-7984; check that the profile is public and populated (Q5) |
| Funding in the first-page footnote | Template (`\tfootnote`) | Done: "No funding was received for conducting this study." |
| Corresponding author line | Template (`\corresp`) | Done: Charis Opol, both e-mail addresses |
| AI use disclosed in the Acknowledgment: the tool, the sections it was used in, and the level of use | Submission guidelines; Author Center | Done for the conduct of the review. The `[AQ1]` placeholder was removed on 28 November 2026 at the authors' decision; the statement does not cover AI use in writing the text (Q1) |
| Prior dissemination disclosed | Author Center | Done: the paragraph on the project report is in the Acknowledgment |
| Not under review at another journal | Author Center | **Check before submitting (Q4)** |
| Similarity under 35% | Submission guidelines | Not measurable here. The overlap with the project report is declared; see `../submission_sncs/10_reuse_statement_and_overlap.md` |
| References in IEEE style, numbered in order of citation | Template | Done: `IEEEtran.bst` with `cite`. DOIs are printed as "doi: …" |
| References checked for retractions | Checklist item 8 | **Not done here (Q6)** |
| Table titles above the tables, figure captions below; figures cited as "Fig." | Template | Done by the class (the IEEE Access class numbers tables 1, 2, 3); the text already uses "Fig." |
| Figures as vector files, fonts embedded, RGB | Template (graphics guidelines) | Done: `opol1`–`opol3` as PDF and EPS (matplotlib, embedded Arial, RGB colour) |
| Figure file names: first five letters of the surname plus a number | Template (file naming) | Done: `opol1`, `opol2`, `opol3` |
| Supplementary material is optional and goes under the Xplore "media" tab | Submission guidelines | Done: two supplementary files, cited in the text and listed in a Supplementary Material section |
| Human-subjects or IRB statement | Author Center | Not applicable: the review synthesises published studies |
| Grammar | Submission guidelines ("poor grammar will be immediately rejected") | The text is unchanged from the SNCS version; British spelling is kept (Q7) |

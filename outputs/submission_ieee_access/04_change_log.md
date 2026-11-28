# Change log: SN Computer Science → IEEE Access (27 November 2026)

The body text, every count, rating and result, the tables and the figures are those of the SN Computer Science (SNCS) version. `_build/check_numbers_access.py` confirms that the body carries the same 466 numbers. Each mechanical change is listed with its count in `_build/convert_log.md`. The changes are:

## Format
- The class changed from `sn-jnl` to `ieeeaccess` (two columns), and the article is compiled with pdfLaTeX.
- Citations changed from Vancouver-style `\citet`/`\citep` to IEEE `\cite`. An in-text author citation is now written out as "Chen *et al.* [1]" (19 possessive forms, 73 author citations and 97 bracketed citations). The citing sentences are unchanged.
- Five wide tables span both columns: objectives, search strings, eligibility criteria, reports not retrieved, and full-text exclusions. The other nine fit one column. The traceability matrix was a `longtable`, which cannot be used in two-column mode, so it became a full-page-width table (Table 15) with the same rows.
- The three figures span both columns at their drawn size, so their 8 pt labels keep their size. Their files are renamed `opol1`–`opol3` under IEEE's naming rule. The images themselves are unchanged.
- `\botrule` became `\bottomrule` in 15 places, and the first paragraph opens with IEEE's drop cap.
- In the references, each DOI is repeated as `note = {doi: …}`, because `IEEEtran.bst` does not print the doi field. Nothing else in `references.bib` changed.

## Front matter
- The structured abstract (Purpose/Methods/Results/Conclusion) is now one paragraph without headings, as IEEE requires. Its sentences and numbers are the SNCS ones. Two kinds of change were made. Abbreviations are written out ("information technology"; the PRISMA name without the acronym). Four numbers below ten are written as words (seven, five, three, four). It has 243 words, against a limit of 150–250.
- The keywords are the same six, now in alphabetical order and in sentence case.
- Funding moved to the first-page footnote, and the corresponding author moved to the `\corresp` line. The ORCID logo was removed from the author line, because IEEE takes the ORCID from the portal account. On 28 November 2026, at the authors' request, a linked ORCID logo was put back after every author's name (hyperref is now loaded for this).

## Back matter
- "Online Resource 1/2" became "Supplementary File 1/2" (11 places in the text, plus the supplementary files themselves). The files are `opol_supplementary_1.pdf` (same 13 pages and rows) and `opol_supplementary_2.xlsx` (only the README sheet's title and journal cells changed).
- Springer's "Statements and Declarations" block was replaced with IEEE's sections:
  - **Supplementary Material**: the same descriptions as before.
  - **Data Availability**: the SNCS data-availability and code-availability texts merged into one.
  - **Acknowledgment**: the AI-use disclosure. IEEE wants it here, so it now names the tasks itself instead of only pointing to Section II-K. It is followed by the prior-dissemination paragraph, now worded "the first author's" project.
- Removed from the paper, because IEEE collects them in the portal: competing interests, ethics approval, consent for publication, and author contributions. Their text is kept in `07_submission_interface_text.md`.
- Biographies of all six authors were added after the references, as placeholders (Q2). On 28 November 2026 all six were filled in from the authors' replies; Raymond Ian Osolo's degrees are still a placeholder. His name order now follows his ORCID record (it was "Ian Raymond Osolo"); the paper grew to 19 pages.

## Not changed
- The title (Q9), the British spelling (Q7), the reference content and the journal abbreviations (Q6).

# Requirements checklist: SN Computer Science submission

Authority: the *SN Computer Science* submission guidelines (https://link.springer.com/journal/42979/submission-guidelines), as pasted by the author on 26 November 2026, and the Springer Nature LaTeX template package (December 2024) the author downloaded. The package's `sn-jnl.cls` and `sn-basic.bst` are byte-identical to the files already used for the AIR package, so the template itself did not change; only the reference-style option did.

Status key: **PASS** = met and checked. **ACTION** = needs something only you (or the co-authors) can do. **FLAG** = needs your decision. **N/S** = the guidelines don't specify this.

## A. Title page and front matter

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| A1 | Not published or under consideration elsewhere; approved by all co-authors | ACTION | Withdraw or confirm non-submission at AIR before uploading here. All six authors must approve this version. |
| A2 | Editable source files at every submission (.docx or LaTeX) | PASS | `Opol_et_al_SNCS_source.zip` (flat) plus `Opol_et_al_SNCS_manuscript.pdf` |
| A3 | "Manuscripts should be submitted in Word"; LaTeX allowed for mathematical content, template recommended | PASS (note) | LaTeX with the recommended template. The review has formal content (MDP/POMDP, O(N²)), and the guidelines explicitly accept LaTeX. If the editorial office asks for Word, the PDF can be converted, but expect layout clean-up. |
| A4 | Concise, informative title | PASS | Unchanged |
| A5 | Author names, affiliation (institution, department, city, state, country) | PASS | Six authors, one shared affiliation: Kampala, Mukono District, Uganda |
| A6 | Corresponding author marked, with an active e-mail | PASS | Charis Opol (*), two addresses |
| A7 | 16-digit ORCID if available | PASS / ACTION | Charis's ORCID is shown. Add co-authors' ORCIDs if they have them. |
| A8 | LLM not an author; LLM use documented in the Methods | PASS | Sect. 2.11 "Use of an AI Assistant"; accountability sentence now plural (all six authors) |
| A9 | **Structured** abstract, 150–250 words: Purpose, Methods, Results, Conclusion | PASS | 247 words including the four labels. Same sentences and numbers as the AIR abstract (see `04_change_log.md` N3). |
| A10 | 4–6 keywords | PASS | Six |
| A11 | "Statements and Declarations" section; incomplete submissions are returned | PASS | Heading matches the SNCS wording exactly; placed before the references |
| A12 | Acknowledgements in a separate section on the title page; funders in full | FLAG | None in the manuscript. The acknowledgement of Dr Innocent Ndibatya and the peer-reviewing colleagues was removed in the 23 Nov co-author commit. Not required; restore it on the title page if you still want it. |

## B. Text

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| B1 | Plain font, italics for emphasis, page numbers | PASS | Template defaults |
| B2 | At most three heading levels | PASS | 1 / 1.1 / 1.1.1 |
| B3 | Abbreviations defined at first mention, used consistently | PASS | Same as AIR (script-checked); Table 1 lists them |
| B4 | Footnotes not citation-only, never endnotes; table footnotes as superscript lower-case letters | PASS | One table footnote "a" (Table 12) |

## C. References

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| C1 | Citations as **numbers in square brackets**, e.g. "Becker and Seligman [5]" | PASS | `sn-vancouver-num`; "Koupaei and Demirkol [34]", "[28, 35, 36]", ranges compressed "[39–50]" |
| C2 | Only cited works; published or accepted only | FLAG | 55 cited works. Three arXiv preprints (Remil et al. 2024; Turan 2026; Hamel-De le Court et al. 2026) are not "published or accepted". Kept, per your rule of not removing references. Check whether any has since been published. |
| C3 | List numbered consecutively | PASS | Numbered in order of first citation |
| C4 | Full DOI links where available | PASS | https://doi.org/… |
| C5 | Journal abbreviations per ISSN LTWA, else full title | PASS | Same choices as AIR |
| C6 | Format like the Vancouver examples | PASS (one cosmetic) | Joshi et al. (TMLR, no volume) prints "2023;." because the bst expects a volume. Harmless; production will tidy it. |

## D. Tables

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| D1–D4 | Arabic numerals, cited in order, captions explain components, table footnotes beneath the body | PASS | Tables 1–15, order script-checked (identical to AIR) |

## E. Artwork

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| E1 | EPS vector, named Fig1.eps…, fonts embedded | PASS | Fig1–3.eps with Arial embedded (Type 42) |
| E2 | Graphics program stated | PASS | matplotlib 3.11.2 (cover letter) |
| E3 | Lines at least 0.3 pt; Helvetica/Arial 8–12 pt, consistent | PASS | 0.6 pt lines; 8 pt Arial throughout |
| E4 | No titles or captions inside the artwork | PASS | |
| E5 | Caption in the text, **Fig.** + number in bold, no punctuation at the end | PASS | |
| E6 | Colour as RGB, 8 bits per channel; colour is free | PASS | Now in colour at your lecturer's suggestion (`04_change_log.md` N8) |
| E7 | Accessibility: patterns or labels as well as colour; lettering contrast at least 4.5:1 | PASS | Every box and bar is labelled in text, the Fig. 3 conclusion box is hatched, black text on every tint (contrast above 14:1) |
| E8 | Generative-AI images policy | PASS | Figures drawn from data by script |

## F. Supplementary Information

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| F1 | Standard formats: PDF for text, .xlsx/.csv for spreadsheets | PASS | ESM_1.pdf, ESM_2.xlsx |
| F2 | Each file carries article title, journal name, author names, corresponding author's affiliation and e-mail | PASS | Journal now "SN Computer Science"; all six authors listed |
| F3 | Cited in the text as "Online Resource N" | PASS | |
| F4 | Files named ESM_1, ESM_2… | PASS | |
| F5 | Concise caption for each file | PASS | Back-matter "Supplementary information". The template sentence "The online version contains supplementary material." was removed: there is no online version at submission. |

## G. Declarations and ethics

| # | Requirement | Status | Evidence / note |
|---|---|---|---|
| G1 | Competing interests (required for review articles) | ACTION | Now "The authors have no relevant…". Each co-author must confirm this. |
| G2 | Funding in the Declarations and in the submission system | PASS / ACTION | "No funding was received…"; enter it again in the system |
| G3 | Ethics approval, consent to participate, consent to publish | PASS | Not applicable, with the reason |
| G4 | Data, materials and code availability | PASS | Online Resource 2 |
| G5 | Author contributions | PASS | Free-text statement naming all six authors |
| G6 | Re-use of material declared (text recycling) | PASS | "Prior dissemination and re-use of material" |
| G7 | Suggested reviewers: independent, institutional e-mails | ACTION (optional) | Placeholders in the cover letter |
| G8 | Single-blind review | PASS | Author names stay on the manuscript |

## H. Build checks

| # | Check | Status | Note |
|---|---|---|---|
| H1 | Compiles with no errors or undefined citations | PASS (Tectonic) | 36 pages, 55 references, no "?" markers. One 0.73 pt overfull line (Fig. 1 caption area), cosmetic, as in AIR. |
| H2 | No number changed | PASS | `check_numbers.py` output identical to the AIR package |
| H3 | Tables and figures cited in order | PASS | `check_order.py` output identical to the AIR package |

## Not specified by the SNCS guidelines

Length limit, maximum number of references or figures, and a required structure for review articles. Open access is optional (hybrid journal): you can publish without paying an APC.

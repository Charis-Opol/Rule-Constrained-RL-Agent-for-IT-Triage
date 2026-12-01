"""Supplementary files and cover letter for Autonomous Intelligent Systems. Run: python -X utf8 make_extras.py"""
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

import openpyxl
from docx import Document
from docx.shared import Pt

S, R = Path('../../submission_sncs'), Path('../../../research')
ESM, W = Path('../ESM'), Path('esm_src')
ESM.mkdir(exist_ok=True)
W.mkdir(exist_ok=True)
JOURNAL = 'Autonomous Intelligent Systems'
TITLE = ('Reinforcement Learning for IT Incident Triage and Response: A Systematic Literature '
         'Review of Investigation, Action and Escalation')
AUTH = 'Charis Opol, Lisa Lusinga Namugenyi, Nathaniel Mugenyi Anzo, Daniel Magero Mugulo, Cole Rodney Migisha, Raymond Ian Osolo'
AFF = ('Department of Computing and Technology, Faculty of Engineering, Design and Technology, '
       'Uganda Christian University, Mukono, Uganda')
MAIL = 'B29654@students.ucu.ac.ug; charisopol@gmail.com'
OLD_AFF = AFF.replace('Mukono, Uganda', 'Kampala, Mukono District, Uganda')

# ESM_1: Tables S1-S4, rows unchanged
t = (S / 'ESM/ESM_1.tex').read_text(encoding='utf-8')
for a, b in (('SN Computer Science', JOURNAL), ('Nathaniel Mugenyi,', 'Nathaniel Mugenyi Anzo,'),
             ('Ian Raymond Osolo', 'Raymond Ian Osolo'), (OLD_AFF, AFF),
             (' These tables were Appendices A to D of the manuscript; their rows are unchanged.', '')):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(W / 'ESM_1.tex').write_text(t, encoding='utf-8')
for f in ('references.bib', 'sn-basic.bst'):
    shutil.copy(S / '_build/esm_src' / f, W / f)
for _ in range(2):  # tectonic reruns bibtex itself; twice is harmless
    subprocess.run([str(Path('../../../tools/tectonic.exe').resolve()), 'ESM_1.tex'], cwd=W, check=True, capture_output=True)
shutil.copy(W / 'ESM_1.pdf', ESM / 'ESM_1.pdf')

# ESM_2: audit workbook, README sheet only
wb = openpyxl.load_workbook(S / 'ESM/ESM_2.xlsx')
ws = wb['README']
vals = {'Journal': JOURNAL, 'Authors': AUTH, 'Corresponding author': 'Charis Opol, ' + AFF, 'E-mail': MAIL}
for r in range(1, 12):
    k = ws.cell(r, 1).value
    if k in vals:
        ws.cell(r, 2).value = vals[k]
wb.save(ESM / 'ESM_2.xlsx')

# ESM_3: the scripts the article says are available
readme = f"""Online Resource 3 (ESM_3.zip)
Article: {TITLE}
Journal: {JOURNAL}
Authors: {AUTH}
Corresponding author: Charis Opol, {AFF}
E-mail: {MAIL}

Contents
prisma_pipeline.py      Combines the database exports, removes duplicates and applies the automated filters
screening_decisions.py  Records the title and abstract decisions and writes the screening file
review_data.py          Full-text decisions, data extraction, quality ratings and themes
generate.py             Writes the audit files, tables and counts from the files above

The scripts are provided as they were run. The raw database exports they read are not included (licence terms).
"""
src = [R / 'new-slr-exports/screening/prisma_pipeline.py', R / 'new-slr-exports/screening/screening_decisions.py',
       R / 'slr/audit/review_data.py', R / 'slr/audit/generate.py']
with zipfile.ZipFile(ESM / 'ESM_3.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('README.txt', readme)
    for f in src:
        z.write(f, f.name)

# cover letter
L = f"""[Date]

To the Editor-in-Chief, {JOURNAL}

Submission of a Review: “{TITLE}”

Dear Editor,

Please consider the enclosed manuscript for publication in {JOURNAL} as a Review. The manuscript was not invited. The journal's scope mentions invited survey and review papers, so please let us know if you would prefer another article type.

IT support and security teams often have to decide how to handle an incident before its cause is known: investigate further, apply a fix, or escalate it to a person. This review examines autonomous agents that learn to make these decisions. It relates to the journal's topics of autonomous agent systems, optimal control and decision making, and machine learning and applications, and it covers how such agents reason under partial observability, respect operational rules and hand decisions to people.

The review followed PRISMA 2020 and searched Scopus, IEEE Xplore and the ACM Digital Library. Of 4,399 records, 34 studies were included and their reporting quality was appraised. Explicit belief over a hidden incident state is rare (4 studies). Escalation to a person is included in 7 studies, and only one combines information gathering, a response action and escalation. Five studies use a hard filter or shield, and 3 report what happens to a blocked or uncertain decision. No study reports a single policy that learns to investigate, act or escalate for IT service incidents under explicit rules. The review sets out the evaluation that such work needs.

Originality. This manuscript has not been published, in whole or in part, in any form or language, and it is not under consideration by any other journal. All authors have read the manuscript and approve its submission.

Re-use of material. Parts of the Introduction and the gap statements in Table 2 draw on, and in places repeat wording from, the first author's unpublished undergraduate project report (Uganda Christian University, 2026), which this review was prepared to inform. The report in turn summarises some of this review's findings. The overlap is declared in the manuscript. The report has not been published or submitted to a journal.

Use of AI tools. An AI assistant (Claude Opus 5.5, Anthropic) was used in conducting the review: in developing the search strings, eligibility criteria and data-processing scripts, in title and abstract screening, in full-text assessment, in data extraction and in quality appraisal. Its use is documented in Section 2.11, together with the limitation that these decisions were not independently duplicated. The authors take full responsibility for all decisions and for the content of the manuscript.

Data and files. Online Resource 1 contains Tables S1–S4, Online Resource 2 the audit files and Online Resource 3 the scripts. Figs. 1–3 were drawn with Matplotlib (Python); they are in the manuscript and are also supplied as EPS files with embedded fonts. No generative-AI images were used. No material requires permission from another copyright owner.

Thank you for considering this submission.

Yours sincerely,

Charis Opol (corresponding author), on behalf of all authors: {AUTH.split(', ', 1)[1]}
{AFF}
{MAIL}
ORCID: https://orcid.org/0009-0003-7417-7984"""
D = Document()
D.styles['Normal'].font.name, D.styles['Normal'].font.size = 'Times New Roman', Pt(11)
for p in re.split(r'\n\n', L):
    D.add_paragraph(p)
D.core_properties.author, D.core_properties.comments = 'Charis Opol', ''
D.save('../Cover_letter.docx')
print('done')

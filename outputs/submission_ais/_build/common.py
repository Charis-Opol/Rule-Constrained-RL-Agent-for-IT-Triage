"""Text, declarations and bibliography shared by build_latex.py and build_word.py."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pymupdf
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

S = Path('../../submission_sncs')
OUT = Path('..')
tex = (S / 'source/manuscript.tex').read_text(encoding='utf-8')
bib = (S / 'source/references.bib').read_text(encoding='utf-8')
cr = json.loads(Path('crossref.json').read_text(encoding='utf-8'))

TITLE = ('Reinforcement Learning for IT Incident Triage and Response: A Systematic Literature '
         'Review of Investigation, Action and Escalation')
AUTHORS = [('Charis Opol', '0009-0003-7417-7984'), ('Lisa Lusinga Namugenyi', '0009-0008-1724-2168'),
           ('Nathaniel Mugenyi Anzo', '0009-0000-5597-5567'), ('Daniel Magero Mugulo', '0009-0005-1907-0927'),
           ('Cole Rodney Migisha', '0009-0000-5311-2485'), ('Raymond Ian Osolo', '0000-0001-9891-6161')]
AFFIL = ('Department of Computing and Technology, Faculty of Engineering, Design and Technology, '
         'Uganda Christian University, Mukono, Uganda')
MAIL = 'B29654@students.ucu.ac.ug; charisopol@gmail.com'
KEYWORDS = ('Reinforcement learning; IT incident management; Incident triage; Escalation; '
            'Safe reinforcement learning; Systematic literature review')
# The approved one-paragraph abstract (243 words) written for IEEE Access.
conv = Path('../../submission_ieee_access/_build/convert_access.py').read_text(encoding='utf-8')
ABSTRACT = eval(re.search(r'ABSTRACT = (\(.*?\n\))', conv, re.S).group(1))

body = tex[tex.index(r'\section{Introduction}'):tex.index(r'\backmatter')]
EDITS = [  # the scripts were said to be in Online Resource 2, which holds none; they are now Online Resource 3
    ('The tables and counts in this paper are generated from these files.',
     'The tables and counts in this paper are generated from these files by the scripts in Online Resource~3.'),
]
for old, new in EDITS:
    assert body.count(old) == 1, (body.count(old), old)
    body = body.replace(old, new)

BACK = r"""
\sub{Supplementary information}
\textbf{Online Resource 1} (ESM\_1.pdf): Tables S1--S4, which give the outcome of every report sought for retrieval (S1), the task, formulation, environment and main result of each included study (S2), the coding of the review-question elements for each included study (S3), and the quality rating of each included study on items Q1--Q8 (S4).

\textbf{Online Resource 2} (ESM\_2.xlsx): the audit files of the review, one worksheet each: the decision and reason for each of the 131 screened records, the outcome for each of the 47 reports sought, the data extraction form and the quality ratings of the 34 included studies, the study and thematic traceability matrices, and the reconciliation of every PRISMA count.

\textbf{Online Resource 3} (ESM\_3.zip): the scripts that combined the database exports, applied the automated filters, recorded the screening decisions and generated the tables and counts.

\top{Statements and Declarations}
\sub{Funding}
No funding was received for conducting this study.

\sub{Competing interests}
The authors have no relevant financial or non-financial interests to disclose.

\sub{Compliance with Ethical Standards}
\emph{Disclosure of potential conflicts of interest:} The authors have no conflicts of interest to disclose.

\emph{Research involving human participants and/or animals (ethics approval):} Not applicable. This review synthesises published studies; it involved no human participants, personal data or animals.

\emph{Informed consent (consent to participate and consent to publish):} Not applicable.

\sub{Data availability}
The audit files that support the findings of this review are provided as worksheets of Online Resource~2: the decision and reason for every screened record (\texttt{exclusion\_traceability}), the outcome of every report sought (\texttt{fulltext\_decisions}), the extraction form (\texttt{data\_extraction}), the quality ratings (\texttt{quality\_appraisal}), the study and thematic traceability matrices, and the reconciliation of every PRISMA count (\texttt{prisma\_reconciliation}). The raw database exports and the full texts of the included studies are not shared, because the database licence terms and the publishers' copyright restrict their redistribution; the exports can be recreated by running the search strings in Table~\ref{tab:strings}.

\sub{Materials and code availability}
The scripts that combined the exports, applied the automated filters and generated the tables and counts are provided as Online Resource~3. No other materials were produced.

\sub{Author contributions}
Charis Opol conceived and designed the review, ran the database searches, retrieved the full texts, conducted the screening, data extraction and quality appraisal with the AI assistance described in Section~\ref{sec:ai}, and synthesised the evidence and wrote the manuscript. Lisa Lusinga Namugenyi, Nathaniel Mugenyi Anzo, Daniel Magero Mugulo, Cole Rodney Migisha and Raymond Ian Osolo reviewed the work, critically reviewed the manuscript for important intellectual content and suggested revisions. All authors read and approved the final manuscript.

\sub{Use of artificial intelligence tools}
The use of an AI assistant in conducting this review is described in Section~\ref{sec:ai}.

\sub{Prior dissemination and re-use of material}
This review was prepared during the first author's undergraduate research project at Uganda Christian University. Parts of the Introduction (the description of incident management and triage, the framing of triage as a sequence of decisions, and the requirements for rule enforcement and escalation) and the gap statements in Table~\ref{tab:objectives} draw on, and in places repeat wording from, Chapters One and Two of the project report, \emph{Investigate, Recommend or Escalate: A Rule-Constrained Reinforcement Learning Agent for IT Incident Triage under Ambiguous Evidence} (Uganda Christian University, 2026), which also summarises some findings of this review. The report is an unpublished university assessment document and has not been published or submitted to any journal.
"""
FEDT = 'Faculty of Engineering, Design and Technology, Uganda Christian University, Uganda'
DEG = ' with the ' + FEDT + ', which is expected in April 2027. '
BIOS = {
    'Charis Opol': 'is a final-year student pursuing the B.Sc. degree in computer science' + DEG + "Opol's research interests include safe AI, applied machine learning, deep learning, explainable and interpretable deep learning, and computer vision.",
    'Lisa Lusinga Namugenyi': 'is a final-year student pursuing the B.Sc. degree in data science and analytics' + DEG + "Namugenyi's research interests include data science and machine learning.",
    'Nathaniel Mugenyi Anzo': 'is a final-year student pursuing the B.Sc. degree in computer science (Robotics and Artificial Intelligence track)' + DEG + "Anzo's research interests include multi-agent systems and multi-agent path planning for robot swarms.",
    'Daniel Magero Mugulo': 'is a final-year student pursuing the B.Sc. degree in data science and analytics' + DEG + "Mugulo's research interests include bioinformatics and machine learning.",
    'Cole Rodney Migisha': 'is a final-year student pursuing the B.Sc. degree in computer science' + DEG + "Migisha's research interests include computer vision, machine learning, automation, agentic AI systems and the philosophy of choice, with an interest in DevOps and machine learning operations (MLOps) engineering.",
    'Raymond Ian Osolo': 'is a Senior Lecturer with the Department of Computing and Technology, ' + FEDT + r". Osolo's research interests include deep learning for computer vision, in particular transformer-based image captioning, deep hashing for image retrieval and similarity search, and human activity recognition. Osolo has published in \emph{IEEE Access}, \emph{Neurocomputing}, \emph{Applied Sciences} and \emph{Information}.",
}
assert all(len(BIOS[a].split()) < 100 for a, _ in AUTHORS)

# ------------------------------------------------------------------------------- bibliography
ACC = {r"\'i": 'í', r'\v{s}': 'š', r"\'y": 'ý', r"\'a": 'á', r'\"o': 'ö', r'\"u': 'ü', r"\'e": 'é', r'\c{S}': 'Ş'}


def detex(s):
    for k, v in ACC.items():
        s = s.replace(k, v)
    return s.replace('{', '').replace('}', '').replace('--', '–').replace(r'\&', '&')


B = {}
for typ, k, b in re.findall(r'@(\w+)\{(\w+),(.*?)\n\}', bib, re.S):
    f = {x: y for x, y in re.findall(r'\n\s*(\w+)\s*=\s*\{(.*)\},?(?=\n|$)', b)}
    auth = [tuple(p.strip() for p in detex(a).split(',', 1)) if ',' in a else (detex(a), '')
            for a in f.pop('author').split(' and ')]
    B[k] = {x: (y if x in ('doi', 'url') else detex(y)) for x, y in f.items()}
    B[k].update(type=typ, auth=auth)
ARX = {'levy2026': [('Levy', 'Ido'), ('Wiesel', 'B.'), ('Marreed', 'S.'), ('Oved', 'A.'), ('Yaeli', 'A.'),
                    ('Mashkif', 'N.'), ('Shlomov', 'S.')]}  # arXiv author list, as used for GJETR
for k, b in B.items():
    if any(a[0] == 'others' for a in b['auth']):
        b['auth'] = ARX[k] if k in ARX else [tuple(a) for a in cr[k]['authors']]
B['page2021']['doi'] = '10.1136/bmj.n71'
B['tong2020'].update(doi='10.1609/aaai.v34i01.5442', booktitle='Proceedings of the AAAI Conference on Artificial Intelligence',
                     volume='34', number='1')
B['khozam2025']['booktitle'] = 'Proceedings of the 8th International Conference on Future Networks & Distributed Systems'
for k in ('noorulhassan2026', 'jaber2025', 'bhosale2026', 'ravi2025', 'bompally2026', 'reddyavula2026'):
    B[k]['pages'] = cr[k]['page'].replace('-', '–')
B['kovtun2026']['url'] = 'https://ceur-ws.org/Vol-4242/paper6.pdf'
LTWA = {'Artif Intell': 'Artif. Intell.', 'Commun ACM': 'Commun. ACM',
        'IEEE Trans Dependable Secure Comput': 'IEEE Trans. Dependable Secure Comput.',
        'Transactions on Machine Learning Research': 'Trans. Mach. Learn. Res.', 'Appl Sci': 'Appl. Sci.',
        'Algorithms': 'Algorithms', 'BMJ': 'BMJ', 'High-Confidence Computing': 'High-Confid. Comput.',
        'IEEE Trans Inf Forensics Secur': 'IEEE Trans. Inf. Forensics Secur.', 'Mathematics': 'Mathematics',
        'Mach Learn Appl': 'Mach. Learn. Appl.', 'IEEE Access': 'IEEE Access',
        'ACM Trans Cyber-Phys Syst': 'ACM Trans. Cyber-Phys. Syst.',
        'Journal of Intelligent Decision Making and Information Science': 'J. Intell. Decis. Mak. Inf. Sci.',
        'Future Gener Comput Syst': 'Future Gener. Comput. Syst.', 'Electronics': 'Electronics', 'Sci Rep': 'Sci. Rep.',
        'Int J Electr Comput Eng': 'Int. J. Electr. Comput. Eng.'}


def initials(g):
    return ''.join('-'.join(p[0].upper() + '.' for p in w.split('-') if p) for w in g.replace('.', '. ').split())


def ref(k):
    b = B[k]
    au = ', '.join((initials(g) + ' ' + s).strip() for s, g in b['auth'])
    t, y, pg = b['title'], b['year'], b.get('pages', '')
    doi = ' https://doi.org/' + b['doi'] if 'doi' in b else ''
    url = ' ' + b['url'] if 'url' in b else ''
    n = f"({b['number']})" if b.get('number') else ''
    if b['type'] == 'article':
        vol = f" {b['volume']}{n}" + (', ' + pg if pg else '') if b.get('volume') else ''
        return f'{au}, {t}. {LTWA[b["journal"]]}{vol} ({y}).{doi or url}'
    if b['type'] == 'book':
        return f'{au}, {t}, {b["edition"]} edn. ({b["publisher"]}, Cambridge, {y})'
    if b['type'] == 'techreport' and 'arXiv' in b['number']:
        a = b['number'].split(':')[1]
        return f'{au}, {t} ({y}). arXiv preprint arXiv:{a}. https://doi.org/10.48550/arXiv.{a}'
    if b['type'] == 'techreport':
        return f'{au}, {t}. Technical Report {b["number"]} ({b["institution"]}, {y})'
    pub = {'10.1145': 'ACM, ', '10.1109': 'IEEE, '}.get(b.get('doi', '').split('/')[0], '')
    vol = f', vol. {b["volume"]}{n}' if b.get('volume') else ''
    return f'{au}, {t}, in {b["booktitle"]}{vol} ({pub}{y})' + (f', pp. {pg}' if pg else '') + '.' + (doi or url)


def name(k):
    s = [a[0] for a in B[k]['auth']]
    return s[0] + ' et al.' if len(s) > 2 else ' and '.join(s)


ORDER = []


def num(k):
    if k not in ORDER:
        ORDER.append(k)
    return ORDER.index(k) + 1


def cite(keys):
    n = sorted([num(k.strip()) for k in keys.split(',')])
    out, i = [], 0
    while i < len(n):
        j = i
        while j + 1 < len(n) and n[j + 1] == n[j] + 1:
            j += 1
        out.append(str(n[i]) if i == j else f'{n[i]}, {n[j]}' if j == i + 1 else f'{n[i]}–{n[j]}')
        i = j + 1
    return '[' + ', '.join(out) + ']'

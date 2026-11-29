"""Build the GJETR Word manuscript (named and blinded) from content.txt and the journal template.

Run from _build:  python build.py <template.docx>
Writes ../Opol_et_al_GJETR_manuscript.docx and ../blinded/GJETR_manuscript_blinded.docx
Citations in content.txt: [[k1,k2]] parenthetical, <<k>> narrative, {k} name only (APA 7).
"""
import copy
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
SRC = OUT.parent / 'submission_ieee_access' / 'source'
TEMPLATE = Path(sys.argv[1])
FONT = 'Times New Roman'

# ------------------------------------------------------------------ references (APA 7)
LATEX = {r'{\"o}': 'ö', r'{\"u}': 'ü', r"{\'i}": 'í', r"{\'y}": 'ý', r'{\v{s}}': 'š',
         r"{\'a}": 'á', r"{\'e}": 'é', r'{\c{S}}': 'Ş'}


def tex(s):
    for k, v in LATEX.items():
        s = s.replace(k, v)
    return s.replace('--', '–').strip()


def parse_bib():
    t = (SRC / 'references.bib').read_text(encoding='utf-8')
    out = {}
    for typ, key, body in re.findall(r'@(\w+)\{(\w+),(.*?)\n\}', t, re.S):
        out[key] = dict(kind=typ, **{m[0]: tex(m[1]) for m in
                                     re.findall(r'\n\s*(\w+)\s*=\s*\{(.*)\},?(?=\n|$)', body)})
    return out


BIB = parse_bib()
BIB['sutton2018']['title'] = 'Reinforcement learning: an introduction'  # sentence case
XREF = json.loads((HERE / 'crossref.json').read_text(encoding='utf-8'))
JOURNAL = {  # ISO abbreviations in the .bib written in full (Crossref container titles)
    'Artif Intell': 'Artificial Intelligence', 'Commun ACM': 'Communications of the ACM',
    'IEEE Trans Dependable Secure Comput': 'IEEE Transactions on Dependable and Secure Computing',
    'Appl Sci': 'Applied Sciences', 'Mach Learn Appl': 'Machine Learning with Applications',
    'IEEE Trans Inf Forensics Secur': 'IEEE Transactions on Information Forensics and Security',
    'ACM Trans Cyber-Phys Syst': 'ACM Transactions on Cyber-Physical Systems',
    'Future Gener Comput Syst': 'Future Generation Computer Systems', 'Sci Rep': 'Scientific Reports',
    'Int J Electr Comput Eng': 'International Journal of Electrical and Computer Engineering'}
# Author lists that the .bib abbreviates with "others": from Crossref, and arXiv for levy2026.
FULL = {'chen2020', 'ding2023', 'wang2023hrlhf', 'page2021'}
LEVY = [('Levy', 'Ido'), ('Wiesel', 'Ben'), ('Marreed', 'Sami'), ('Oved', 'Alon'), ('Yaeli', 'Avi'),
        ('Mashkif', 'Nir'), ('Shlomov', 'Segev')]
# Page ranges missing in the .bib, filled from Crossref.
PAGES = {'noorulhassan2026', 'jaber2025', 'bhosale2026', 'ravi2025', 'bompally2026', 'reddyavula2026'}
DOI = {'page2021': '10.1136/bmj.n71', 'tong2020': '10.1609/aaai.v34i01.5442'}  # confirmed at Crossref


def authors(key):
    if key in FULL:
        return [tuple(a) for a in XREF[key]['authors']]
    if key == 'levy2026':
        return LEVY
    out = []
    for a in re.split(r'\s+and\s+', BIB[key]['author']):
        fam, _, giv = a.partition(',')
        out.append((fam.replace('{', '').replace('}', '').strip(), giv.replace('{', '').replace('}', '').strip()))
    return out


def initials(given):
    parts = []
    for w in given.split():
        if '-' in w:
            parts.append('-'.join(p[0] + '.' for p in w.split('-') if p))
        else:
            parts.append(w[0] + '.')
    return ' '.join(parts)


def sentence(s):
    s = re.sub(r'[{}]', '', s)
    return re.sub(r'([:?] )([a-z])', lambda m: m[1] + m[2].upper(), s)


def apa(key):
    """Return runs [(text, italic)] for the reference list."""
    b, au = BIB[key], authors(key)
    names = [f'{f}, {initials(g)}' if g else f for f, g in au]
    if len(names) > 20:
        lead = ', '.join(names[:19]) + ', … ' + names[-1]
    elif len(names) == 1:
        lead = names[0]
    else:
        lead = ', '.join(names[:-1]) + ', & ' + names[-1]
    r = [(f'{lead} ({b["year"]}). ', False)]
    title = sentence(b['title'])
    doi = DOI.get(key) or b.get('doi')
    link = f'https://doi.org/{doi}' if doi else b.get('url', '')
    pages = b.get('pages') or (XREF[key]['page'].replace('-', '–') if key in PAGES else None)
    journal = b.get('journal')
    if b['kind'] == 'inproceedings' and ('AAAI' in b['booktitle']):
        journal = 'Proceedings of the AAAI Conference on Artificial Intelligence'
        if key == 'tong2020':
            b = dict(b, volume='34', number='1')
    if b['kind'] == 'inproceedings' and b['booktitle'].startswith('CEUR'):
        journal = 'CEUR Workshop Proceedings'
    if journal:
        r += [(title + '. ', False), (JOURNAL.get(journal, journal), True)]
        if b.get('volume'):
            r += [(', ', False), (b['volume'], True)]
            if b.get('number'):
                r += [(f'({b["number"]})', False)]
        if pages:
            art = '–' not in pages
            r += [(', ' + ('Article ' if art else '') + pages, False)]
        r += [('. ', False)]
    elif b['kind'] == 'inproceedings':
        book = re.sub(r'[{}]', '', b['booktitle'])
        if key == 'khozam2025':
            book = html.unescape(XREF[key]['cont'][0])
        r += [(title + '. In ', False), (book, True)]
        r += [(f' (pp. {pages}). ' if pages else '. ', False)]
        pub = 'ACM. ' if (doi or '').startswith('10.1145') else 'IEEE. ' if (doi or '').startswith('10.1109') else ''
        r += [(pub, False)]
    elif b['kind'] == 'book':
        r += [(title, True), (f' ({b["edition"]} ed.). {b["publisher"]}. ', False)]
    elif b.get('institution') == 'arXiv':
        r += [(title, True), (f' ({b["number"]}). arXiv. ', False)]
    else:
        r += [(title, True), (f' ({b["type"]} {b["number"]}). {b["institution"]}. ', False)]
    r += [(link, False)]
    return [(t, i) for t, i in r if t]




def fold(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def sortkey(key):
    return (fold(', '.join(f'{f} {initials(g)}' for f, g in authors(key))), BIB[key]['year'])


SURNAMES = {}


def label(key, amp):
    au = authors(key)
    f = au[0][0]
    if f == 'Wang':  # two different first authors named Wang (APA 8.20)
        f = f'{initials(au[0][1])} Wang'
    if len(au) == 1:
        return f
    if len(au) == 2:
        return f'{f} {"&" if amp else "and"} {au[1][0]}'
    return f'{f} et al.'


CITED = set()


def cite(text):
    def par(m):
        ks = sorted(m[1].split(','), key=sortkey)
        CITED.update(ks)
        return '(' + '; '.join(f'{label(k, True)}, {BIB[k]["year"]}' for k in ks) + ')'

    def nar(m):
        CITED.add(m[1])
        return f'{label(m[1], False)} ({BIB[m[1]]["year"]})'

    text = re.sub(r'\[\[([\w,]+)\]\]', par, text)
    text = re.sub(r'<<(\w+)>>', nar, text)
    return re.sub(r'\{(\w+)\}', lambda m: label(m[1], False) if m[1] in BIB else m[0], text)


# ------------------------------------------------------------------ tables
STRING = ('( "reinforcement learning" OR "deep Q-network*" OR "Q-learning" OR "policy gradient" OR "actor-critic" OR "proximal policy optimi*" OR "Markov decision process*" OR "partially observable Markov" OR POMDP OR "contextual bandit*" OR "multi-armed bandit*" ) AND ( "incident management" OR "incident response" OR "incident triage" OR "incident handling" OR "incident resolution" OR "incident mitigation" OR AIOps OR "IT operations" OR "IT service management" OR ITSM OR "site reliability" OR "service desk" OR "help desk" OR "trouble ticket*" OR "ticket routing" OR "ticket assignment" OR "alert triage" OR "alert prioriti*" OR "security operations cent*" OR "automated remediation" OR ( "root cause" AND ( microservice* OR cloud OR "online service*" OR "IT system*" ) ) ) AND ( triage OR escalat* OR defer* OR "human-in-the-loop" OR "human in the loop" OR "human oversight" OR investigat* OR diagnos* OR "information gathering" OR "information acquisition" OR remediat* OR mitigat* OR constrain* OR shield* OR "safe reinforcement learning" OR "action mask*" OR "partial* observ*" OR uncertain* OR ambigu* ) AND ( "2015" OR "2016" OR "2017" OR "2018" OR "2019" OR "2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026" )')
assert ''.join(STRING.split()) in ''.join((SRC / 'manuscript.tex').read_text(encoding='utf-8').split())

# name: (caption, column widths in cm, header, rows, right-aligned columns)
TABLES = {
    'string': ('Table 1. Search string as run in Scopus and the ACM Digital Library (all fields) on 23 October 2026',
               [18.4], None, [[STRING]], []),
    'criteria': ('Table 2. Inclusion (IC) and exclusion (EC) criteria, in the order applied', [2.6, 7.9, 7.9],
                 ['Aspect', 'Inclusion', 'Exclusion'], [
        ['Method', 'IC1: Primary study that proposes or evaluates an RL or sequential decision-making method (MDP, POMDP or bandit)', 'RL as one unspecified component of a framework, or used only to train a model (IC1)'],
        ['Setting', 'IC2: Incidents in computing systems, including security incident response', 'EC1: Not a computing incident (for example medical triage or traffic)'],
        ['Decision', 'IC3: At least one triage-relevant decision: gathering information, choosing a response, escalating or deferring, or assigning or prioritising', 'EC2: Resource management only; EC3: detection or classification only; EC4: offensive security'],
        ['Agent type', 'Not applicable', 'EC5: Language-model agent without an RL-trained policy or an MDP or POMDP formulation'],
        ['Evidence', 'IC4: Quantitative evaluation in simulation, on a benchmark or on real data', 'No reported results (IC4)'],
        ['Publication', 'IC5: Peer-reviewed, 2015–2026, in English, full text obtainable', 'EC6: Reviews, position papers, theses, book chapters, posters and extended abstracts'],
        ['Duplication', 'Not applicable', 'EC7: Duplicate or earlier version of an included study'],
    ], []),
    'checklist': ('Table 3. Quality checklist: condition for a rating of met (partly met); otherwise not met', [1.2, 4.4, 12.8],
                  ['Item', 'Question', 'Met (partly met)'], [
        ['Q1', 'Formulation stated', 'States, actions and reward are defined (some of them)'],
        ['Q2', 'Environment described', 'Named or described well enough to rebuild (type only)'],
        ['Q3', 'Non-learning baseline', 'Static, rule-based or human policy in the same environment (learning methods only)'],
        ['Q4', 'Metrics defined', 'Every reported metric (some)'],
        ['Q5', 'Repeated runs', 'Several runs or seeds with variance (without variance)'],
        ['Q6', 'Test conditions', 'Conditions not used in training (held-out split of the same scenarios)'],
        ['Q7', 'Limitations stated', 'Own limitations stated (caveat in passing)'],
        ['Q8', 'Reproducible details', 'Hyperparameters and public code or environment (one of the two)'],
    ], []),
    'reasons': ('Table 4. Primary reasons for exclusion at title and abstract screening', [2, 13.4, 3],
                ['Code', 'Reason', 'Records'], [
        ['EC1', 'Not a computing incident', '22'], ['IC1', 'RL or sequential decision-making not the method under study', '19'],
        ['EC6', 'Review, position paper or workshop summary', '12'], ['EC2', 'Resource management only', '11'],
        ['EC3', 'Detection or classification only', '9'], ['IC4', 'No quantitative evaluation', '3'],
        ['EC7', 'Earlier version of an included study', '2'], ['EC5', 'Language-model agent without an RL policy', '2'],
        ['IC3', 'No triage-relevant decision', '2'], ['IC2', 'Not incident handling in a computing system', '1'],
        ['EC4', 'Offensive security', '1'], ['', 'Total', '84']], [2]),
    'summary': ('Table 5. Characteristics of the 34 included studies (number of studies)', [3, 15.4],
                ['Group', 'Categories'], [
        ['Setting', 'IT service and cloud operations 10; security operations and alert triage 6; network and enterprise incident response 11; industrial, cyber-physical and IoT systems 5; digital forensics 2'],
        ['Year', '2020: 1; 2022: 2; 2023: 2; 2024: 2; 2025: 10; 2026: 17'],
        ['Formulation (overlapping)', 'Explicit belief (POMDP) 4; other partially observable 5; constrained MDP 2; offline MDP 1; game 2; hierarchical 3; fully observed MDPs not listed'],
        ['Environment', 'Benchmark 6; custom simulator 13; emulated testbed 5; testbed and benchmark 1; public dataset 6; operational data 3'],
    ], []),
    'quality': ('Table 6. Quality of the 34 included studies: number rated met, partly met and not met on each item of Table 3', [2, 8, 2.8, 2.8, 2.8],
                ['Item', 'Question', 'Met', 'Partly', 'Not'], [
        ['Q1', 'Formulation', '25', '9', '0'], ['Q2', 'Environment', '19', '14', '1'],
        ['Q3', 'Non-learning baseline', '19', '8', '7'], ['Q4', 'Metrics defined', '21', '10', '3'],
        ['Q5', 'Repeated runs', '11', '7', '16'], ['Q6', 'Unseen conditions', '9', '10', '15'],
        ['Q7', 'Limitations', '19', '7', '8'], ['Q8', 'Reproducible details', '5', '17', '12']], [2, 3, 4]),
    'coverage': ('Table 7. Number of included studies (of 34) that contain each element of the review questions', [3, 12.4, 3],
                 ['Group', 'Element', 'Studies'], [
        ['Decision', 'Gathers information (explicit action)', '17'], ['', 'Response or remediation action', '22'],
        ['', 'Disposes of the alert', '5'], ['', 'Escalates, defers or hands off to a person', '7'],
        ['', 'Information gathering and response action', '7'], ['', 'All three', '1'],
        ['Constraint', 'Hard filter or shield', '5'], ['', 'Action masking', '6'], ['', 'Expected-cost or budget constraint', '4'],
        ['', 'Reward penalty only', '11'], ['', 'None stated', '8'], ['', 'Handling of a blocked action reported', '3'],
        ['Measures', 'Decision quality', '31'], ['', 'Investigation or time efficiency', '19'], ['', 'Escalation behaviour', '5'],
        ['', 'Constraint compliance', '4'], ['', 'Three or more groups', '5'], ['', 'All four groups', '1'],
        ['Evaluation', 'Non-learning baseline', '20'], ['', 'Robustness tested', '15']], [2]),
}

# ------------------------------------------------------------------ front and back matter
TITLE = 'Reinforcement Learning for IT Incident Triage and Response: A Systematic Literature Review'
AFF = 'Department of Computing and Technology, Uganda Christian University, Kampala, Mukono District, Uganda'
AUTHORS = [('Charis Opol*', 'B29654@students.ucu.ac.ug; charisopol@gmail.com', '0009-0003-7417-7984'),
           ('Lisa Lusinga Namugenyi', '[AQ1: email]', '0009-0008-1724-2168'),
           ('Nathaniel Mugenyi Anzo', '[AQ1: email]', '0009-0000-5597-5567'),
           ('Daniel Magero Mugulo', '[AQ1: email]', '0009-0005-1907-0927'),
           ('Cole Rodney Migisha', '[AQ1: email]', '0009-0000-5311-2485'),
           ('Raymond Ian Osolo', '[AQ1: email]', '0000-0001-9891-6161')]
CORR = '*Corresponding author: Charis Opol, Department of Computing and Technology, Faculty of Engineering, Design and Technology, Uganda Christian University, Kampala, Mukono District, Uganda [AQ2: postal address and phone number].'
ABSTRACT = [
    ('Objectives: ', 'Information technology support teams must decide how to handle an incident before its cause is known: investigate further, apply a fix, or pass it to a person. This review examines how reinforcement learning and related sequential methods are applied to incident handling, which of these decisions their agents make, how operational rules are enforced, and how the agents are evaluated.'),
    ('Methods: ', 'Following PRISMA 2020, searches of Scopus, IEEE Xplore and the ACM Digital Library on 23 October 2026 returned 4,399 records. After removing 73 duplicates and automatically filtering out 4,195 records, 131 were screened, 40 reports were assessed in full, and 34 studies (2020–2026) were included and appraised with an eight-item checklist.'),
    ('Results: ', 'Four studies represent the hidden incident state with an explicit belief. Seventeen give the agent an information-gathering action and seven include escalation to a person; only one combines all three decisions, and its escalation is fixed by design rather than learned. Five use a hard filter or shield, and three report what happens to a blocked or uncertain decision. Decision quality is measured in 31 studies, escalation behaviour in five, constraint compliance in four, and robustness in 15.'),
    ('Significance: ', 'The evidence is recent (27 studies from 2025 or 2026) and of uneven quality: 12 studies meet at most two checklist items. No study reports a single policy that learns to investigate, act or escalate for information technology service incidents under explicit rules.')]
KEYWORDS = 'escalation, incident triage, IT incident management, reinforcement learning, safe reinforcement learning, systematic literature review'
ACK = [
    'An AI assistant, Claude Opus 5.5 (Anthropic), was used in developing the search strings, the eligibility criteria and the data-processing scripts, in title and abstract screening, full-text assessment, data extraction and quality appraisal, as described in the Methods. It was also used to condense this manuscript from a longer version and to prepare it in the journal template [AQ3: authors to confirm this wording after their own revision]. The authors are accountable for every decision reported and for the content of the article.',
    'This review was prepared during the first author\'s undergraduate research project at Uganda Christian University. Parts of the Introduction and Literature Review draw on, and in places repeat wording from, the unpublished project report, Investigate, Recommend or Escalate: A Rule-Constrained Reinforcement Learning Agent for IT Incident Triage under Ambiguous Evidence (2026), which also summarises some findings of this review. The report has not been published or submitted to any journal.']
ETHICS = [
    ('Plagiarism statement. ', 'The authors declare that this manuscript is their own work, that all sources are cited, and that the overlap with the unpublished project report is disclosed above. [AQ4: run a similarity check and confirm that the index is at most 15%.]'),
    ('Conflict of interest. ', 'The authors have no relevant financial or non-financial interests to disclose.'),
    ('Funding. ', 'No funding was received for conducting this study.'),
    ('Ethics approval and consent. ', 'Not applicable: the review synthesises published studies and involved no human participants, personal data or animals.'),
    ('Contributorship. ', 'Charis Opol conceived and designed the review, ran the database searches, retrieved the full texts, conducted the screening, data extraction and quality appraisal with the AI assistance described, synthesised the evidence and wrote the manuscript. Lisa Lusinga Namugenyi, Nathaniel Mugenyi Anzo, Daniel Magero Mugulo, Cole Rodney Migisha and Raymond Ian Osolo reviewed the work, critically reviewed the manuscript for important intellectual content and suggested revisions. All authors read and approved the final manuscript. [AQ5: each author to confirm for this version]')]
BL_ACK = [ACK[0].replace(' [AQ3: authors to confirm this wording after their own revision]', ''), 'Other acknowledgments are withheld for double-blind review.']
BL_ETHICS = [('Plagiarism statement. ', 'The authors declare that this manuscript is their own work and that all sources are cited. Overlap with an unpublished student report is disclosed to the editor.'),
             ETHICS[1], ETHICS[2], ETHICS[3], ('Contributorship. ', 'Withheld for double-blind review.')]


# ------------------------------------------------------------------ Word helpers
def run(p, text, bold=False, italic=False, size=9, hl=False):
    if '"reinforcement' not in text:  # typographic apostrophes, except in the search string
        text = text.replace("'", '’')
    r = p.add_run(text)
    r.font.name = FONT
    r._r.get_or_add_rPr().rFonts.set(qn('w:cs'), FONT)
    r._r.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    r.font.size = Pt(size)
    r.bold, r.italic = bold or None, italic or None
    if hl:
        from docx.enum.text import WD_COLOR_INDEX
        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return r


def fill(p, text, **kw):
    for part in re.split(r'(\[AQ\d[^\]]*\])', text):
        if part:
            run(p, part, hl=part.startswith('[AQ'), **kw)


def build(blind, outfile):
    d = docx.Document(str(TEMPLATE))
    body = d.element.body
    kids = list(body)
    abs_tbl = next(k for k in kids if k.tag == qn('w:tbl'))
    ref_num = next(k for k in kids if k.tag == qn('w:p') and 'Smith, J. A.' in ''.join(k.itertext())).pPr
    bul_num = next(k for k in kids if k.tag == qn('w:p') and 'Paper title' in ''.join(k.itertext())).pPr
    ref_ppr, bul_ppr = copy.deepcopy(ref_num), copy.deepcopy(bul_num)
    sect = kids[-1]
    for k in kids[:-1]:
        if k is not abs_tbl:
            body.remove(k)

    def para(after=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before_tbl=False):
        el = OxmlElement('w:p')
        (abs_tbl if before_tbl else sect).addprevious(el)
        p = Paragraph(el, d._body)
        f = p.paragraph_format
        f.space_after, f.space_before, f.line_spacing, f.alignment = Pt(after), Pt(0), 1.15, align
        return p

    def outline(p, lvl):
        o = OxmlElement('w:outlineLvl')
        o.set(qn('w:val'), str(lvl))
        p._p.get_or_add_pPr().append(o)
        p.paragraph_format.keep_with_next = True

    # front matter
    p = para(before_tbl=True)
    run(p, TITLE, bold=True, size=14)
    para(before_tbl=True)
    if blind:
        run(para(before_tbl=True), 'Author names, affiliations and contact details withheld for double-blind review', size=10)
    else:
        for name, mail, orcid in AUTHORS:
            p = para(before_tbl=True)
            run(p, name, bold=True, size=10)
            p = para(before_tbl=True)
            fill(p, AFF)
            p = para(before_tbl=True)
            fill(p, f'Email: {mail}; ORCID: {orcid}')
        para(before_tbl=True)
        fill(para(before_tbl=True), CORR)
    para(before_tbl=True)

    cell = docx.table.Table(abs_tbl, d._body).rows[1].cells[0]
    for p in cell.paragraphs[1:]:
        p._p.getparent().remove(p._p)
    p0 = cell.paragraphs[0]
    for r in list(p0.runs):
        r._r.getparent().remove(r._r)
    run(p0, 'STRUCTURED ABSTRACT', bold=True)

    def cpara():
        p = cell.add_paragraph()
        p.paragraph_format.space_after, p.paragraph_format.line_spacing = Pt(0), 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        return p
    for lab, txt in ABSTRACT:
        p = cpara()
        run(p, lab, bold=True)
        run(p, txt)
    cpara()
    p = cpara()
    run(p, 'KEYWORDS: ', bold=True)
    run(p, KEYWORDS)

    # body
    def table(name):
        cap, widths, head, rows, right = TABLES[name]
        para()
        p = para(after=2)
        run(p, cap, italic=True)
        p.paragraph_format.keep_with_next = True
        allrows = ([head] if head else []) + rows
        t = d.add_table(rows=len(allrows), cols=len(widths))
        sect.addprevious(t._tbl)
        t.autofit = False
        t.alignment = 1
        for i, rw in enumerate(allrows):
            tr = t.rows[i]
            trpr = tr._tr.get_or_add_trPr()
            trpr.append(OxmlElement('w:cantSplit'))
            if head and i == 0:
                trpr.append(OxmlElement('w:tblHeader'))
            for j, txt in enumerate(rw):
                c = tr.cells[j]
                c.width = Cm(widths[j])
                cp = c.paragraphs[0]
                cp.paragraph_format.space_after, cp.paragraph_format.line_spacing = Pt(0), 1.0
                cp.alignment = WD_ALIGN_PARAGRAPH.RIGHT if j in right else WD_ALIGN_PARAGRAPH.LEFT
                if name != 'criteria' and i < len(allrows) - 1:
                    cp.paragraph_format.keep_with_next = True
                run(cp, txt or ' ', bold=bool(head and i == 0) or (txt == 'Total'))
                b = OxmlElement('w:tcBorders')
                for side in ('top', 'bottom'):
                    on = (i == 0) or (side == 'bottom' and i == len(allrows) - 1) or (side == 'top' and rw[0] != '' and name == 'coverage')
                    e = OxmlElement(f'w:{side}')
                    e.set(qn('w:val'), 'single' if on else 'nil')
                    if on:
                        e.set(qn('w:sz'), '6'); e.set(qn('w:color'), '000000')
                    b.append(e)
                tcpr = c._tc.get_or_add_tcPr()
                tcpr.append(b)
                if head and i == 0:
                    s = OxmlElement('w:shd')
                    s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), 'ECECEC')
                    tcpr.append(s)
        for j, w in enumerate(widths):
            t.columns[j].width = Cm(w)
        para()

    ALT = {'fig1': 'PRISMA flow: 4,399 records identified, 131 screened, 47 reports sought, 40 assessed, 34 studies included',
           'fig2': 'Bar chart of the main counts in Table 7', 'fig3': 'Four components of the planned agent and the evidence for each; none combines all four'}
    WID = {'fig1': 11, 'fig2': 11.5, 'fig3': 11.5}
    first_h1 = True
    for line in (HERE / 'content.txt').read_text(encoding='utf-8').split('\n'):
        line = line.strip()
        if not line:
            continue
        if line.startswith('#H1 '):
            if first_h1:
                para()
            else:
                if not prev_gap:
                    para()
            first_h1 = False
            p = para()
            run(p, line[4:], bold=True)
            outline(p, 0)
        elif line.startswith('#H2 '):
            p = para()
            p.paragraph_format.space_before = Pt(4)
            run(p, line[4:], bold=True, italic=True)
            outline(p, 1)
        elif line.startswith('#TABLE '):
            table(line[7:])
        elif line.startswith('#FIG '):
            _, name, cap = line.split(' ', 2)
            p = para(align=WD_ALIGN_PARAGRAPH.CENTER)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.keep_with_next = True
            pic = p.add_run().add_picture(str(OUT / 'figures' / f'Fig{name[-1]}.png'), width=Cm(WID[name]))
            pic._inline.docPr.set('descr', ALT[name])
            p = para(after=6, align=WD_ALIGN_PARAGRAPH.CENTER)
            run(p, cap, italic=True)
        elif line == '#ACK':
            for t in (BL_ACK if blind else ACK):
                fill(para(), t)
        elif line == '#ETHICS':
            for lab, t in (BL_ETHICS if blind else ETHICS):
                p = para()
                run(p, lab, bold=True)
                fill(p, t)
        elif line.startswith('- '):
            p = para()
            el = p._p
            el.remove(el.pPr)
            el.insert(0, copy.deepcopy(bul_ppr))
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            fill(p, cite(line[2:]))
        elif re.match(r'\d\. ', line):
            p = para()
            p.paragraph_format.left_indent, p.paragraph_format.first_line_indent = Cm(1.0), Cm(-0.5)
            p.paragraph_format.tab_stops.add_tab_stop(Cm(1.0))
            fill(p, line[:2] + '\t' + cite(line[3:]))
        else:
            fill(para(), cite(line))
        prev_gap = False

    # references
    para()
    p = para()
    run(p, 'REFERENCES', bold=True)
    outline(p, 0)
    for k in sorted(CITED, key=sortkey):
        p = para()
        el = p._p
        el.remove(el.pPr)
        el.insert(0, copy.deepcopy(ref_ppr))
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT  # template: single spaced, hanging indent
        p.paragraph_format.line_spacing = 1.0
        for t, i in apa(k):
            run(p, t, italic=i)
    # footer / properties
    for f in (d.sections[0].footer, d.sections[0].first_page_footer):
        for p in f.paragraphs:
            hit = [r for r in p.runs if 'Corresponding Author' in r.text]
            if len(hit) and not blind:
                txt = ''.join(r.text for r in p.runs)
                if txt.count('Corresponding Author') >= 2:
                    last = [r for r in p.runs if 'Corresponding Author' in r.text][-1]
                    i = last.text.rfind('Corresponding Author')
                    last.text = last.text[:i] + 'Charis Opol' + last.text[i + len('Corresponding Author'):]
                print('footer:', ''.join(r.text for r in p.runs)[:60])
    for f in (d.sections[0].footer, d.sections[0].first_page_footer):
        for p in f.paragraphs:  # the template types the page total as a literal 2; make it a field
            if p.text.rstrip().endswith('| 2'):
                r = p.runs[-1]._r
                for e in r.findall(qn('w:t')):
                    r.remove(e)
                for typ, txt in (('begin', None), (None, ' NUMPAGES '), ('separate', None), ('t', '13'), ('end', None)):
                    if typ is None:
                        e = OxmlElement('w:instrText'); e.text = txt
                    elif typ == 't':
                        e = OxmlElement('w:t'); e.text = txt
                    else:
                        e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), typ)
                    r.append(e)
    cp = d.core_properties
    cp.author = '' if blind else 'Charis Opol et al.'
    cp.last_modified_by = '' if blind else 'Charis Opol'
    cp.title = TITLE
    outfile.parent.mkdir(exist_ok=True)
    d.save(str(outfile))


build(False, OUT / 'Opol_et_al_GJETR_manuscript.docx')
build(True, OUT / 'blinded' / 'GJETR_manuscript_blinded.docx')
unused = sorted(set(BIB) - CITED)
print(len(CITED), 'cited; unused:', unused)
(HERE / 'references_apa.txt').write_text('\n'.join(''.join(t for t, _ in apa(k)) for k in sorted(CITED, key=sortkey)), encoding='utf-8')

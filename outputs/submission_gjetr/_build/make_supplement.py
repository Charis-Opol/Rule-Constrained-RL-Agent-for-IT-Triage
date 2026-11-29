r"""Build the GJETR supplementary files (named and blinded) from the IEEE Access package.

Supplementary File 1: Tables S1-S4 unchanged, plus S5-S8 (tables cut from the article, rows taken
verbatim from the IEEE Access manuscript). Supplementary File 2: only the README sheet changes.
Run from _build, then compile esm_src/*.tex with pdflatex, bibtex, pdflatex x2.
"""
import re
import shutil
from pathlib import Path

import openpyxl

A = Path('../../submission_ieee_access')
SRC = A / '_build/esm_src'
E = Path('esm_src')
E.mkdir(exist_ok=True)
for f in ('references.bib', 'sn-basic.bst'):
    shutil.copy(SRC / f, E / f)
s = (SRC / 'opol_supplementary_1.tex').read_text(encoding='utf-8')
m = (A / 'source/manuscript.tex').read_text(encoding='utf-8')
TITLE = 'Reinforcement Learning for IT Incident Triage and Response: A Systematic Literature Review'


def tab(label):
    for x in re.findall(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', m, re.S):
        if r'\label{%s}' % label in x:
            return x[x.index(r'\midrule') + 8:x.rindex(r'\bottomrule')].strip()


def P(w):
    return r'>{\raggedright\arraybackslash}p{%scm}' % w


def lt(no, cap, spec, head, rows):
    rows = rows.replace(r'\cite{', r'\citet{').replace(r'Table~\ref{tab:checklist}', 'Table 3 of the article')
    assert r'\ref' not in rows, rows
    return '\n'.join([r'\clearpage', r'\begin{longtable}{@{}' + spec + '@{}}',
                      r'\caption*{\textbf{Table S%d} %s}\\' % (no, cap), r'\toprule', head + r' \\', r'\midrule',
                      r'\endfirsthead', r'\toprule', head + r' \\', r'\midrule', r'\endhead',
                      r'\bottomrule', r'\endfoot', rows, r'\end{longtable}', ''])


st = tab('tab:strings')
ieee = st[st.index(r'\addlinespace') + len(r'\addlinespace'):st.index(r'\midrule')].strip()
extra = lt(5, 'Keywords used to build the search strings and the block in which each appears (A, method; B, setting; C, decision)', 'l' + P(8) + P(10), 'No. & Keyword & Block', tab('tab:keywords'))
extra += lt(6, 'IEEE Xplore search string as run on 23 October 2026 (the Scopus and ACM Digital Library string is Table 1 of the article)', P(3) + P(20.5), 'Database & String as run', ieee)
extra += lt(7, 'Data extraction fields, by specific objective (SO) and review question (SRQ)', P(4) + P(19), 'Category & Fields', tab('tab:extraction'))
extra += lt(8, 'Thematic traceability matrix: themes for each review question (SRQ), supporting studies and interpretation. Identifiers such as S038 are those of Table S1', 'l' + P(5) + P(11) + P(6), 'SRQ & Theme & Supporting studies & Interpretation', tab('tab:trace'))
s = s.replace('(opol_supplementary_1.pdf) ', '')
s = s.replace(': A Systematic Literature Review of Investigation, Action and Escalation', ': A Systematic Literature Review')
s = s.replace(r'IEEE Access\par', r'Global Journal of Engineering and Technology Review\par')
old = 'These tables were Appendices A to D of the manuscript; their rows are unchanged.'
assert old in s
s = s.replace(old, 'Table S5: search keywords. Table S6: IEEE Xplore search string. Table S7: data extraction fields. Table S8: thematic traceability matrix.')
i = s.index(r'\bibliographystyle')
s = s[:i] + extra + s[i:]
(E / 'supplementary_1.tex').write_text(s, encoding='utf-8')
b = re.sub(r'\\textbf\{Authors:\}.*\n', '', s)
b = re.sub(r'\\textbf\{Corresponding author:\}.*\n', '', b)
b = re.sub(r'\\textbf\{E-mail:\}.*\n', r'\\medskip' + '\n', b)
assert not re.search('Opol|Uganda', b), 'not anonymous'
(E / 'supplementary_1_blinded.tex').write_text(b, encoding='utf-8')

for blind, out in ((0, '../supplementary/Supplementary_File_2.xlsx'), (1, '../blinded/Supplementary_File_2_blinded.xlsx')):
    Path(out).parent.mkdir(exist_ok=True)
    wb = openpyxl.load_workbook(A / 'supplementary/opol_supplementary_2.xlsx')
    w = wb['README']
    for r in range(1, 20):
        k, c = w.cell(r, 1).value, w.cell(r, 2)
        if k == 'Article':
            c.value = TITLE
        if k == 'Journal':
            c.value = 'Global Journal of Engineering and Technology Review'
        if k == 'Authors':
            c.value = 'Withheld for double-blind review' if blind else 'Charis Opol, Lisa Lusinga Namugenyi, Nathaniel Mugenyi Anzo, Daniel Magero Mugulo, Cole Rodney Migisha, Raymond Ian Osolo'
        if blind and k in ('Corresponding author', 'E-mail'):
            c.value = 'Withheld'
    if blind:
        for ws in wb:
            for row in ws.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and re.search(r'opol\b|charis|uganda|\bucu\b|osolo', c.value, re.I):
                        print('IDENTIFYING', ws.title, c.coordinate, c.value[:150])
    wb.save(out)

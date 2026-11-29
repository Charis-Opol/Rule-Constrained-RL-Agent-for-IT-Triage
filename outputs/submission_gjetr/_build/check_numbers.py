"""Check the built manuscript against the IEEE Access source.  python -X utf8 check_numbers.py

1. Every number in the text, tables and abstract must occur in the IEEE Access manuscript
   (years in citations, the reference list and section/table numbers are left out).
2. The numeric cells of Tables 4, 6 and 7 must match the source tables row by row.
3. Every key cited in the source is cited here, and the abstract and length limits hold.
"""
import re
from pathlib import Path

import docx

src = Path('../../submission_ieee_access/source/manuscript.tex').read_text(encoding='utf-8')
flat = src.replace('\\%', '%').replace('--', '–').replace('\\,', ' ').replace('{', ' ').replace('}', ' ')
flat = re.sub(r'(\d),(\d{3})', r'\1\2', flat)
srcnums = set(re.findall(r'\d+(?:\.\d+)?', flat))
words = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, eight=8, nine=9, ten=10, eleven=11, fifteen=15, seventeen=17)

d = docx.Document('../Opol_et_al_GJETR_manuscript.docx')
paras = [p.text for p in d.paragraphs]
start, end = paras.index('INTRODUCTION'), paras.index('REFERENCES')
text = '\n'.join(paras[start:end]) + '\n' + '\n'.join(c.text for t in d.tables[0:1] for r in t.rows[1:] for c in r.cells[:1])
for t in d.tables[1:]:
    text += '\n' + '\n'.join(c.text for r in t.rows for c in r.cells)
text = re.sub(r'(\d),(\d{3})', r'\1\2', text)
text = re.sub(r'(\([^()]*?,|[A-Za-zşŞ.\'’]+ \()\s*\d{4}[a-z]?(?=[;)])', ' ', text)
text = re.sub(r', \d{4}(?=[;)])', ' ', text)
text = re.sub(r'(Table|Figure|SRQ|Table S|Supplementary File )\s*S?\d+', ' ', text)
bad = sorted({n for n in re.findall(r'\d+(?:\.\d+)?', text) if n not in srcnums})
print('numbers not in source:', bad)


def rows(label, n):
    for x in re.findall(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', src, re.S):
        if r'\label{%s}' % label in x:
            x = x[x.index(r'\midrule'):x.rindex(r'\bottomrule')]
            return [[int(v) for v in re.findall(r'(?<=& )\d+(?= ?[&\\])', ln)][-n:] for ln in x.split('\n') if '&' in ln]


for label, ti, n in (('tab:tareasons', 4, 1), ('tab:qualsummary', 6, 3), ('tab:coverage', 7, 1)):
    here = [[int(c.text) for c in r.cells[-n:]] for r in d.tables[ti].rows[1:]]
    print(label, 'match' if here == rows(label, n) else ('DIFF', here, rows(label, n)))
s5 = ' '.join(c.text for r in d.tables[5].rows for c in r.cells)
print('summary:', re.findall(r'\d+', s5))
for x in re.findall(r'\\begin\{table\*?\}.*?\\end\{table\*?\}', src, re.S):
    if 'tab:summary' in x:
        print('source: ', re.findall(r'& (\d+) \\\\', x))

keys = {k.strip() for g in re.findall(r'\\cite\{([^}]*)\}', src) for k in g.split(',')}
content = Path('content.txt').read_text(encoding='utf-8')
here = {k for g in re.findall(r'\[\[([\w,]+)\]\]', content) for k in g.split(',')} | set(re.findall(r'<<(\w+)>>', content))
print('cited in source only:', keys - here, ' here only:', here - keys)
ab = [p.text for p in d.tables[0].rows[1].cells[0].paragraphs]
print('abstract words:', len(' '.join(ab[1:5]).split()), '| title words:', len(paras[0].split()))
full = '\n'.join(paras)
print('em dash/ellipsis/contraction in body:', re.findall(r'—|…|\b\w+n[\'’]t\b', '\n'.join(paras[start:end])))
fonts = {(r.font.name, r.font.size.pt) for p in d.paragraphs for r in p.runs if r.text and r.font.size}
print('fonts:', fonts)

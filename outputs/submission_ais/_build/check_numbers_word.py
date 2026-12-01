"""Compare every number in the SNCS body with the Word manuscript body (python -X utf8)."""
import re
from collections import Counter
from docx import Document

D = Document('../word/Opol_et_al_AIS_manuscript.docx')


def text(el):
    return ''.join(t.text or '' for t in el.iter() if t.tag.endswith('}t'))


blocks = []
for el in D.element.body:
    if el.tag.endswith('}p'):
        blocks.append(text(el))
    elif el.tag.endswith('}tbl'):
        blocks += [text(tc) for tc in el.iter() if tc.tag.endswith('}tc')]
i = next(n for n, b in enumerate(blocks) if b.startswith('1\u2002Introduction'))
j, refs_at = blocks.index('Supplementary information'), blocks.index('References')
cites, first = set(), []
for c in re.findall(r'\[([\d–, ]+)\]', '\n'.join(blocks[i:refs_at])):
    for p in c.split(','):
        a = [int(x) for x in p.split('–')]
        for x in range(a[0], a[-1] + 1):
            if x not in cites:
                first.append(x)
            cites.add(x)
print('citations first used in order 1-55:', first == list(range(1, 56)))
body = blocks[i:j]
tabs = [int(m) for b in body if not re.match(r'Table \d+\u2002', b) for m in re.findall(r'Table[\u00a0 ](\d+)', b)]
order = list(dict.fromkeys(tabs))
print('table first-mention order:', order)
new = '\n'.join(re.sub(r'^[\d.]+\u2002', '', b) for b in body)
new = re.sub(r'\[[\d–, ]+\]', ' ', new)
new = re.sub(r'(Tables?|Section|Fig\.)[\u00a0 ]\d[\d.]*', ' ', new)
tex = open('../../submission_sncs/source/manuscript.tex', encoding='utf-8').read()
old = tex[tex.index(r'\section{Introduction}'):tex.index(r'\backmatter')]
old = re.sub(r'\{@\{\}[^\n]*?@\{\}\}', ' ', old)
old = re.sub(r'\\(cite\w*|label|ref|includegraphics|begin|end)\*?(\[[^]]*\])?\{[^}]*\}', ' ', old)


def num(t):
    return Counter(re.findall(r'\d+(?:\.\d+)?', t))


a, b = num(old), num(new)
print('numbers: source', sum(a.values()), 'manuscript', sum(b.values()), '| lost', dict(a - b), '| added', dict(b - a))
txt = '\n'.join(blocks)
print('LaTeX leftovers:', re.findall(r'\\\w+|\{|\}|\?\?|\[AQ', txt)[:10])
print('\n'.join(p.text for p in D.paragraphs if p.style.name.startswith('Heading')))

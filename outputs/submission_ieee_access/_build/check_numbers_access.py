"""Check that the body text of the IEEE Access manuscript carries the same numbers as the SNCS one.

Run:  python -I check_numbers_access.py <sncs_dir> <access_dir>
Compares the multiset of numbers in the text from the Introduction up to the back matter, after
removing citation keys, labels, references, file names and layout commands (whose digits are not
results). The abstract is checked separately against the SNCS abstract, with the numerals that
the IEEE abstract writes as words mapped back to digits.
"""
import re
import sys
from collections import Counter
from pathlib import Path

NUM = re.compile(r'\d+(?:[.,]\d+)?')


def body(t, start, end):
    t = t[t.index(start):t.index(end)]
    t = re.sub(r'\\(cite\w*|label|ref|includegraphics|begin|end|texttt)\{[^}]*\}', ' ', t)
    t = re.sub(r'\[[^\]]*\]', ' ', t)                       # float placement options
    t = re.sub(r'\{@\{\}.*?@\{\}\}', ' ', t)                 # tabular column specs
    t = re.sub(r'P\{[\d.]+cm\}', ' ', t)
    return Counter(NUM.findall(t))


sncs = (Path(sys.argv[1]) / 'source' / 'manuscript.tex').read_text(encoding='utf-8')
acc = (Path(sys.argv[2]) / 'source' / 'manuscript.tex').read_text(encoding='utf-8')
a = body(sncs, r'\section{Introduction}', r'\backmatter')
b = body(acc, r'\section{Introduction}', r'\section*{Supplementary Material}')
print('body numbers, SNCS:', sum(a.values()), ' Access:', sum(b.values()))
print('only in SNCS:', dict(a - b))
print('only in Access:', dict(b - a))

words = {'Four': '4', 'four': '4', 'Seventeen': '17', 'seven': '7', 'five': '5', 'three': '3'}
abs_s = re.search(r'\\abstract\{(.*?)\}\n', sncs, re.S).group(1)
abs_a = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', acc, re.S).group(1)
abs_s = abs_s.replace('three decisions', 'THREE decisions').replace('eight-item', 'EIGHT-item')
abs_a = abs_a.replace('three decisions', 'THREE decisions').replace('eight-item', 'EIGHT-item')
for w, d in words.items():
    abs_a = re.sub(r'\b' + w + r'\b', d, abs_a)
    abs_s = re.sub(r'\b' + w + r'\b', d, abs_s)
na = Counter(NUM.findall(abs_s.replace('2020 guideline', '')))
nb = Counter(NUM.findall(abs_a.replace('2020 guideline', '')))
print('abstract numbers identical:', na == nb, dict((na - nb) + (nb - na)))
sys.exit(1 if (a != b or na != nb) else 0)

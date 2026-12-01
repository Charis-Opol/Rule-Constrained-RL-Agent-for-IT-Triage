"""Compare numbers in the LaTeX body with the SNCS source (python -X utf8)."""
import re
from collections import Counter
A, B = '../../submission_sncs/source/manuscript.tex', '../source/manuscript.tex'
BS = chr(92)
def nums(f):
    t = open(f, encoding='utf-8').read()
    t = t[t.index(BS + 'section{Introduction}'):t.index(BS + 'backmatter')]
    t = re.sub(r'[\x5c](cite[a-z]*|label|ref|includegraphics)[{][^}]*[}]', ' ', t)
    t = re.sub(r"[0-9.]+cm", " ", t)
    return Counter(re.findall(r'[0-9]+(?:[.][0-9]+)?', t))
a, b = nums(A), nums(B)
print(sum(a.values()), sum(b.values()), 'lost', dict(a - b), 'added', dict(b - a))

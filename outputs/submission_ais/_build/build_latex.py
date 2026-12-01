r"""Build the AIS manuscript in the Springer Nature LaTeX template (December 2024).

Run from this folder:  python -X utf8 build_latex.py <unzipped sn-article-template folder>
Then in ../source:     pdflatex, bibtex, pdflatex, pdflatex  (manuscript)
Text and declarations come from common.py; only format changes are made here.
"""
import re
import shutil
import sys
from pathlib import Path

from common import ABSTRACT, AUTHORS, B, BACK, BIOS, KEYWORDS, LTWA, OUT, S, TITLE, bib, body

TPL = Path(sys.argv[1])
SRC = OUT / 'source'
SRC.mkdir(exist_ok=True)

# ---------------------------------------------------------------- bibliography (braces kept)
HEAD = '% References for the Autonomous Intelligent Systems submission (sn-aps style).\n'


def setf(entry, field, value):
    line = f'  {field} = {{{value}}}'
    pat = re.compile(r'\n\s*' + field + r'\s*=\s*\{.*\}(,?)(?=\n)')
    if pat.search(entry):
        return pat.sub(lambda m: '\n' + line + m.group(1), entry, count=1)
    return re.sub(r'(\S)\n\}$', lambda m: m.group(1).rstrip(',') + ',\n' + line + '\n}', entry)


def delf(entry, field):
    return re.sub(r'\n\s*' + field + r'\s*=\s*\{.*\},?(?=\n)', '', entry)


entries = []
NUM_DROP = ('janisch2019', 'alshiekh2018', 'tong2020')  # sn-aps prints volume or number, not both
for m in re.finditer(r'@\w+\{(\w+),.*?\n\}', bib, re.S):
    e, k = m.group(0), m.group(1)
    b = B[k]
    if 'others' in re.search(r'author\s*=\s*\{(.*)\}', e).group(1):
        e = setf(e, 'author', ' and '.join(f'{s}, {g}' for s, g in b['auth']))
    for f in ('doi', 'booktitle', 'volume', 'number', 'pages'):
        if b.get(f) and not (b['type'] == 'techreport'):
            val = b[f].replace('–', '--').replace('&', r'\&') if f != 'doi' else b[f]
            e = setf(e, f, val)
    if 'journal' in b:
        e = setf(e, 'journal', LTWA[b['journal']])
    if b['type'] == 'inproceedings':
        pub = {'10.1145': 'ACM', '10.1109': 'IEEE'}.get(b.get('doi', '').split('/')[0])
        if pub:
            e = setf(e, 'publisher', pub)
    if k in NUM_DROP:
        e = delf(e, 'number')
    if k == 'kovtun2026':
        e = setf(e, 'url', b['url'])
    if b['type'] == 'techreport' and 'arXiv' in b['number']:
        n = b['number'].split(':')[1]
        for f in ('institution', 'type', 'number', 'url'):
            e = delf(e, f)
        e = e.replace('@techreport', '@misc')
        e = setf(e, 'howpublished', f'arXiv preprint arXiv:{n}')
        e = setf(e, 'doi', f'10.48550/arXiv.{n}')
    entries.append(e)
(SRC / 'references.bib').write_text(HEAD + '\n' + '\n\n'.join(entries) + '\n', encoding='utf-8')

# ---------------------------------------------------------------- manuscript
PRE = r"""%% Manuscript for Autonomous Intelligent Systems (Springer), journal 43684. Article type: Review.
%% Springer Nature LaTeX template (December 2024), numbered sn-aps reference style.
%% Compile: pdflatex, bibtex, pdflatex, pdflatex. All files sit in one folder.
\documentclass[pdflatex,sn-aps]{sn-jnl}

\usepackage{graphicx}%
\usepackage{amsmath,amssymb,amsfonts}%
\usepackage{xcolor}%
\usepackage{textcomp}%
\usepackage{manyfoot}%
\usepackage{booktabs}%
\usepackage{array}%
\usepackage{tabularx}%
\usepackage{longtable}%

\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\newcolumntype{P}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\LTcapwidth}{\textwidth}

\raggedbottom
\newcommand{\urlprefix}{}% no "URL" before links in the reference list
% long table caption in the style of the other captions: no colon after the number
\makeatletter
\def\LT@makecaption#1#2#3{\LT@mcol\LT@cols{@{}l@{}}{\parbox[t]{\textwidth}{\footnotesize\raggedright#1{\textbf{#2}}\enspace#3\par\vskip4pt}}}
\makeatother

\begin{document}

\enlargethispage{4\baselineskip}% keeps the keywords on the title page

"""
out = PRE + r'\title[Reinforcement learning in IT incident triage: a systematic review]{' + TITLE + '}\n\n'
for i, (a, o) in enumerate(AUTHORS):
    g, s = a.rsplit(' ', 1)
    out += (r'\author%s{\fnm{%s} \sur{%s}~\href{https://orcid.org/%s}{\includegraphics[height=8pt]{orcid.png}}}'
            % ('*' if i == 0 else '', g, s, o))
    out += r'\email{B29654@students.ucu.ac.ug}\email{charisopol@gmail.com}' if i == 0 else ''
    out += '\n\n'
out += (r'\affil*{\orgdiv{Department of Computing and Technology, Faculty of Engineering, Design and Technology}, '
        r'\orgname{Uganda Christian University}, \orgaddress{\city{Mukono}, \country{Uganda}}}' + '\n\n')
out += r'\abstract{' + ABSTRACT + '}\n\n' + r'\keywords{' + KEYWORDS.replace(';', ',') + '}\n\n' + r'\maketitle' + '\n\n'
# sn-aps is number-only, so author names in the sentence are written out before the citation
def name(k):
    n = [a[0].replace('Ş', '@@c{S}') for a in B[k]['auth']]
    return (n[0] + ' et~al.' if len(n) > 2 else ' and '.join(n)).replace('@@', chr(92))


body = re.sub(r"\\citeauthor\{(\w+)\}'s~\\citep\{\w+\}",
              lambda m: name(m.group(1)) + "'s~" + chr(92) + 'cite{' + m.group(1) + '}', body)
body = re.sub(r'\\citet\{(\w+)\}', lambda m: name(m.group(1)) + '~' + chr(92) + 'cite{' + m.group(1) + '}', body)
body = body.replace(chr(92) + 'citep{', chr(92) + 'cite{')
# Table 15: numbered citations are short, so the theme column gets the width
old = 'P{2.7cm}P{4.3cm}P{3.7cm}'
assert body.count(old) == 1
body = body.replace(old, 'P{4.1cm}P{2.6cm}P{4.0cm}')
out += body.rstrip() + '\n\n' + r'\backmatter' + '\n'
back = re.sub(r'\\top\{([^}]*)\}', r'\\section*{\1}', BACK)
back = re.sub(r'\\sub\{([^}]*)\}', r'\\bmhead{\1}', back)
# long worksheet names may break after an underscore
back = re.sub(r'\\texttt\{([^}]*)\}', lambda m: r'\texttt{' + m.group(1).replace(r'\_', r'\_\allowbreak{}') + '}', back)
out += back + '\n' + r'\bibliography{references}' + '\n\n' + r'\section*{Author biographies}' + '\n{\\footnotesize\\raggedright\n'
for a, o in AUTHORS:
    out += (r'\noindent\textbf{' + a + '} ' + BIOS[a] + r' ORCID: \url{https://orcid.org/' + o + '}.' + '\n\n\\smallskip\n')
out += '}\n\n\\end{document}\n'
(SRC / 'manuscript.tex').write_text(out, encoding='utf-8')

shutil.copy(TPL / 'sn-jnl.cls', SRC)
# The class asks BibTeX for "sn-APS" although the template ships sn-aps.bst; the capital name also works on Linux.
shutil.copy(TPL / 'bst/sn-aps.bst', SRC / 'sn-APS.bst')
shutil.copy(S / 'source/orcid.png', SRC)
for i in '123':
    for x in ('pdf', 'eps'):
        shutil.copy(S / f'source/Fig{i}.{x}', SRC)
print('written', SRC)

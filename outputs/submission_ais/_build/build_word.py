r"""Build the Autonomous Intelligent Systems (Springer, 43684) Word manuscript.

Run from this folder:  python -X utf8 build_word.py
Input: ../../submission_sncs/source/manuscript.tex and references.bib (latest approved text), and
crossref.json (author lists and pages checked for the GJETR version). Only journal-format changes
are made; no result, count or rating changes. Text edits go in EDITS (each must apply once).
"""
from common import *
from common import S, B, body, BACK, BIOS

# ------------------------------------------------------------------------------- cross-references
REF, sec, nt, nf = {}, [0, 0, 0], 0, 0
LEVELS = ('section', 'subsection', 'subsubsection')


def step(level):
    sec[level] += 1
    sec[level + 1:] = [0] * (2 - level)
    return '.'.join(str(x) for x in sec[:level + 1])


for m in re.finditer(r'\\(section|subsection|subsubsection)\{|\\begin\{(table|longtable|figure)\}|\\label\{([^}]+)\}', body):
    if m.group(1):
        cur = step(LEVELS.index(m.group(1)))
    elif m.group(2) == 'figure':
        nf += 1
    elif m.group(2):
        nt += 1
    else:
        lab = m.group(3)
        REF[lab] = str(nt) if lab.startswith('tab') else str(nf) if lab.startswith('fig') else cur

# ------------------------------------------------------------------------------- inline LaTeX
TOK = re.compile(r"\\(textbf|emph|texttt|textsuperscript)\{|\\citeauthor\{(\w+)\}'s~\\citep\{\w+\}|\\citet\{(\w+)\}"
                 r"|\\citep\{([^}]+)\}|\\ref\{([^}]+)\}|\$([^$]*)\$")


def brace(s, i):
    """Index just after the brace that closes a group whose content starts at i."""
    d = 1
    while d:
        if s[i] == '\\':
            i += 1
        elif s[i] == '{':
            d += 1
        elif s[i] == '}':
            d -= 1
        i += 1
    return i


def plain(s, tt=False):
    s = re.sub(r'\s+', ' ', s)
    if not tt:
        for a, b in (('---', '—'), ('--', '–'), ('``', '“'), ("''", '”'), ('`', '‘'), ("'", '’')):
            s = s.replace(a, b)
    for a, b in (('\\,', '\u202f'), ('~', '\u00a0'), ('\\%', '%'), ('\\_', '_'), ('\\&', '&'), ('\\ ', ' ')):
        s = s.replace(a, b)
    assert '\\' not in s and '{' not in s, s
    return s


def runs(s, fmt=()):
    out, i = [], 0
    while True:
        m = TOK.search(s, i)
        if not m:
            out.append((plain(s[i:], 'texttt' in fmt), fmt))
            break
        out.append((plain(s[i:m.start()], 'texttt' in fmt), fmt))
        i = m.end()
        if m.group(1):
            e = brace(s, i)
            out += runs(s[i:e - 1], fmt + (m.group(1),))
            i = e
        elif m.group(2):
            out.append((name(m.group(2)) + '’s ' + cite(m.group(2)), fmt))
        elif m.group(3):
            out.append((name(m.group(3)) + '\u00a0' + cite(m.group(3)), fmt))
        elif m.group(4):
            out.append((cite(m.group(4)), fmt))
        elif m.group(5):
            out.append((REF[m.group(5)], fmt))
        else:
            q = m.group(6).strip()
            if q == '-':
                out.append(('−', fmt))
            elif q == r'\mathrm{O}(N^{2})':
                out += [('O(', fmt), ('N', fmt + ('emph',)), ('2', fmt + ('textsuperscript',)), (')', fmt)]
            elif q == r'\mathrm{O}(1)':
                out.append(('O(1)', fmt))
            else:
                assert re.fullmatch('[a-z]', q), q
                out.append((q, fmt + ('emph',)))
    return [r for r in out if r[0]]


# ------------------------------------------------------------------------------- Word document
D = Document()
pg = D.sections[0]
pg.page_width, pg.page_height = Cm(21), Cm(29.7)
pg.left_margin = pg.right_margin = pg.top_margin = pg.bottom_margin = Cm(2.5)
FONT = 'Times New Roman'


def setfont(st, size, bold=False, italic=False):
    st.font.name, st.font.size, st.font.bold, st.font.italic = FONT, Pt(size), bold, italic
    st.font.color.rgb = RGBColor(0, 0, 0)
    rf = st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if 'heme' in a:
            del rf.attrib[a]
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
        rf.set(qn(a), FONT)


N = D.styles['Normal']
setfont(N, 10)
N.paragraph_format.space_after, N.paragraph_format.line_spacing = Pt(6), 1.15
for i, (sz, it, bf, af) in enumerate(((13, 0, 16, 6), (11, 0, 12, 4), (10, 1, 10, 3)), 1):
    h = D.styles[f'Heading {i}']
    setfont(h, sz, not it, bool(it))
    h.paragraph_format.space_before, h.paragraph_format.space_after = Pt(bf), Pt(af)
    h.paragraph_format.keep_with_next = True
setfont(D.styles['Caption'], 9)
setfont(D.styles['Title'], 17, True)
bdr = D.styles['Title'].element.pPr.find(qn('w:pBdr'))
if bdr is not None:
    D.styles['Title'].element.pPr.remove(bdr)
D.core_properties.title, D.core_properties.author = TITLE, '; '.join(a for a, _ in AUTHORS)
D.core_properties.keywords, D.core_properties.comments = KEYWORDS, ''
lang = D.styles.element.find('.//' + qn('w:lang'))
if lang is not None:
    lang.set(qn('w:val'), 'en-GB')


def fill(p, rs, size=None):
    for t, f in rs:
        r = p.add_run(t)
        r.bold = True if 'textbf' in f else None
        r.italic = True if 'emph' in f else None
        r.font.superscript = True if 'textsuperscript' in f else None
        if size:
            r.font.size = Pt(size)
        if 'texttt' in f:
            r.font.name = 'Courier New'
            r.font.size = Pt((size or 10) - 1)
    return p


def para(s, style=None, justify=True, size=None):
    p = fill(D.add_paragraph(style=style), runs(s), size)
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def border(cell, **kw):
    tc = cell._tc.get_or_add_tcPr()
    b = tc.find(qn('w:tcBorders'))
    if b is None:
        b = OxmlElement('w:tcBorders')
        tc.append(b)
    for e in ('top', 'bottom'):
        if e in kw:
            x = OxmlElement('w:' + e)
            for a, v in (('val', 'single'), ('sz', str(kw[e])), ('space', '0'), ('color', '000000')):
                x.set(qn('w:' + a), v)
            b.append(x)


WID = {'tab:abbrev': (3, 13), 'tab:objectives': (4.2, 1.6, 3.4, 6.8), 'tab:keywords': (1.2, 6.5, 8.3),
       'tab:strings': (2.8, 13.2), 'tab:criteria': (2.4, 6.8, 6.8), 'tab:extraction': (2.8, 13.2),
       'tab:checklist': (1.2, 4.2, 10.6), 'tab:reconcile': (7, 2, 7), 'tab:tareasons': (2, 11.5, 2.5),
       'tab:notret': (1.4, 9, 5.6), 'tab:ftexcl': (1.4, 6, 8.6), 'tab:summary': (3, 10.5, 2.5),
       'tab:qualsummary': (1.6, 9.2, 1.7, 1.8, 1.7), 'tab:coverage': (3, 10.5, 2.5), 'tab:trace': (1.4, 4.6, 3.6, 6.4)}


def split_cells(r):
    return [c.strip() for c in re.split(r'(?<!\\)&', r)]


def table(src):
    cs = src.index(r'\caption{') + 9
    cap = src[cs:brace(src, cs) - 1]
    lab = re.search(r'\\label\{(tab:\w+)\}', src).group(1)
    foot = re.search(r'\\footnotetext\{(.*)\}\s*\\end\{table\}', src, re.S)
    if 'longtable' in src:
        head = re.search(r'\\toprule(.*?)\\\\', src, re.S).group(1)
        rows = src[src.index(r'\endfoot') + 8:src.index(r'\end{longtable}')]
    else:
        head, rows = src[src.index(r'\toprule') + 8:src.index(r'\botrule')].split(r'\midrule', 1)
        head = head.replace(r'\\', '')
    p = D.add_paragraph(style='Caption')
    fill(p, [(f'Table {REF[lab]}', ('textbf',)), ('\u2002', ())] + runs(cap))
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(8), Pt(3)
    data, rule = [], False
    for r in re.split(r'\\\\', rows):
        if r'\midrule' in r:
            rule = True
        r = r.replace(r'\midrule', '').replace(r'\addlinespace', '')
        if r.strip():
            data.append((split_cells(r), rule))
            rule = False
    W, H = WID[lab], split_cells(head)
    assert len(H) == len(W) and all(len(d[0]) == len(W) for d in data), lab
    T = D.add_table(rows=0, cols=len(W))
    T.alignment, T.autofit = WD_TABLE_ALIGNMENT.CENTER, False
    size = 8 if lab in ('tab:strings', 'tab:trace') else 8.5
    numeric = {i for i in range(1, len(W)) if all(re.fullmatch(r'\d+', d[0][i]) for d in data)}
    for ri, (cells, rl) in enumerate([(H, False)] + data):
        row = T.add_row()
        pr = row._tr.get_or_add_trPr()
        pr.append(OxmlElement('w:cantSplit'))
        if ri == 0:
            pr.append(OxmlElement('w:tblHeader'))
        for ci, c in enumerate(cells):
            cell = row.cells[ci]
            cell.width = Cm(W[ci])
            q = cell.paragraphs[0]
            q.paragraph_format.space_after = q.paragraph_format.space_before = Pt(1.5)
            q.paragraph_format.line_spacing = 1
            if ri < len(data) and lab not in ('tab:trace', 'tab:strings'):
                q.paragraph_format.keep_with_next = True
            rs = runs(c)
            fill(q, [(t, f + ('textbf',)) for t, f in rs] if ri == 0 else rs, size)
            if ci in numeric:
                q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            edges = {}
            if ri == 0:
                edges = {'top': 8, 'bottom': 4}
            elif rl:
                edges['top'] = 4
            if ri == len(data):
                edges['bottom'] = 8
            if edges:
                border(cell, **edges)
    for ci, w in enumerate(W):
        T.columns[ci].width = Cm(w)
    q = D.add_paragraph()
    q.paragraph_format.space_after = Pt(8)
    if foot:
        fill(q, runs(foot.group(1)), 8.5)
    else:
        q.paragraph_format.line_spacing = Pt(6)


ALT = {'prisma': 'PRISMA 2020 flow: 4399 records identified, 131 screened, 47 reports sought, 40 assessed, 34 studies included.',
       'coverage': 'Horizontal bar chart of the number of included studies, out of 34, containing each element of the review questions.',
       'evidence': 'Four components of the planned agent, each with its included evidence, and a box stating that no study combines all four for IT service incidents.'}
LOGS = Path('logs')
LOGS.mkdir(exist_ok=True)


def figure(src):
    f = re.search(r'\\includegraphics\{(\w+)\}', src).group(1)
    cs = src.index(r'\caption{') + 9
    cap = src[cs:brace(src, cs) - 1]
    lab = re.search(r'\\label\{fig:(\w+)\}', src).group(1)
    pdf, png = S / 'source' / (f + '.pdf'), LOGS / (f + '.png')
    subprocess.run(['pdftoppm', '-png', '-r', '1200', '-singlefile', str(pdf), str(png.with_suffix(''))], check=True)
    p = D.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(png), width=Pt(pymupdf.open(pdf)[0].rect.width))
    p._p.find('.//' + qn('wp:docPr')).set('descr', ALT[lab])
    c = D.add_paragraph(style='Caption')
    c.paragraph_format.space_after = Pt(10)
    assert not cap.rstrip().endswith('.')
    fill(c, [('Fig. ' + REF['fig:' + lab], ('textbf',)), ('\u2002', ())] + runs(cap))


# title page
D.add_paragraph(style='Title').add_run(TITLE)
p = D.add_paragraph()
for i, (a, _) in enumerate(AUTHORS):
    p.add_run(a).bold = True
    p.add_run('1' + (',*' if i == 0 else '')).font.superscript = True
    if i < 5:
        p.add_run(', ' if i < 4 else ' and ')
p = D.add_paragraph()
p.add_run('1').font.superscript = True
p.add_run(' ' + AFFIL)
for label, text in (('*Corresponding author: ', 'Charis Opol. E-mail: ' + MAIL),
                    ('ORCID: ', '; '.join(f'{a}, https://orcid.org/{o}' for a, o in AUTHORS)),
                    ('Article type: ', 'Review')):
    p = D.add_paragraph()
    p.add_run(label).bold = True
    p.add_run(text)
D.add_heading('Abstract', 1)
assert 150 <= len(ABSTRACT.split()) <= 250
para(ABSTRACT)
p = D.add_paragraph()
p.add_run('Keywords: ').bold = True
p.add_run(KEYWORDS)
p.add_run().add_break(WD_BREAK.PAGE)

# body
BLOCK = re.compile(r'(\\begin\{table\}.*?\\end\{table\}|\{\\scriptsize\s*\\begin\{longtable\}.*?\\end\{longtable\}\s*\}|'
                   r'\\begin\{figure\}.*?\\end\{figure\}|\\begin\{itemize\}.*?\\end\{itemize\}|'
                   r'\\begin\{enumerate\}.*?\\end\{enumerate\})', re.S)
sec[:] = [0, 0, 0]


def flow(s):
    for blk in re.split(r'\n\s*\n', s):
        blk = re.sub(r'\\label\{[^}]*\}', '', blk).strip()
        if not blk:
            continue
        m = re.match(r'\\(section|subsection|subsubsection)\{', blk)
        if m:
            e = brace(blk, m.end())
            l = LEVELS.index(m.group(1))
            D.add_heading(step(l) + '\u2002' + plain(blk[m.end():e - 1]), l + 1)
            flow(blk[e:])
        else:
            para(blk)


for part in BLOCK.split(body):
    if part.startswith((r'\begin{table}', r'{\scriptsize')):
        table(part)
    elif part.startswith(r'\begin{figure}'):
        figure(part)
    elif part.startswith((r'\begin{itemize}', r'\begin{enumerate}')):
        st = 'List Bullet' if 'itemize' in part else 'List Number'
        for it in re.split(r'\\item', re.sub(r'\\(begin|end)\{\w+\}', '', part))[1:]:
            para(it.strip(), st)
    else:
        flow(part)

for blk in re.split(r'\n\s*\n', BACK):
    blk = blk.strip()
    while m := re.match(r'\\(sub|top)\{([^}]*)\}\s*', blk):
        D.add_heading(m.group(2), 2 if m.group(1) == 'sub' else 1)
        blk = blk[m.end():]
    if blk:
        para(blk, justify='texttt' not in blk)

D.add_heading('References', 1)
for i, k in enumerate(ORDER, 1):
    p = D.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent, pf.first_line_indent, pf.space_after = Cm(0.9), Cm(-0.9), Pt(3)
    pf.tab_stops.add_tab_stop(Cm(0.9))
    p.add_run(f'{i}.\t{ref(k)}').font.size = Pt(9)

D.add_heading('Author biographies', 1)
for a, _ in AUTHORS:
    fill(D.add_paragraph(), [(a, ('textbf',)), (' ', ())] + runs(BIOS[a]), 9)

# automatic page number (the only field in the file)
f = pg.footer.paragraphs[0]
f.alignment = WD_ALIGN_PARAGRAPH.CENTER
fs = OxmlElement('w:fldSimple')
fs.set(qn('w:instr'), 'PAGE')
r = OxmlElement('w:r')
t = OxmlElement('w:t')
t.text = '1'
r.append(t)
fs.append(r)
f._p.append(fs)

D.save(OUT / 'word/Opol_et_al_AIS_manuscript.docx')
CITED = set(re.findall(r'\w+', ' '.join(re.findall(r'\\cite(?:t|p|author)\{([^}]+)\}', body))))
assert set(ORDER) == CITED, set(ORDER) ^ CITED
print(len(ORDER), 'references;', 'not cited:', set(B) - set(ORDER), '; abstract words:', len(ABSTRACT.split()))
(LOGS / 'refs.txt').write_text('\n'.join(f'{i}. {ref(k)}' for i, k in enumerate(ORDER, 1)), encoding='utf-8')

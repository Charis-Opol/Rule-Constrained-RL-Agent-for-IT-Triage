"""Flat LaTeX source ZIP (no .aux/.log/.blg/.out/.pdf output)."""
import zipfile
from pathlib import Path
S = Path('../source')
names = ['manuscript.tex', 'references.bib', 'manuscript.bbl', 'sn-jnl.cls', 'sn-APS.bst', 'orcid.png'] + [f'Fig{i}.{x}' for i in '123' for x in ('pdf', 'eps')]
with zipfile.ZipFile('../Opol_et_al_AIS_source.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for n in names:
        z.write(S / n, n)

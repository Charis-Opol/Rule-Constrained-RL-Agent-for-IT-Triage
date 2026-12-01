# Build the LaTeX manuscript:  bash build_latex.sh <unzipped sn-article-template folder>
python -X utf8 build_latex.py "$1" || exit 1
cd ../source
pdflatex -interaction=nonstopmode manuscript >/dev/null 2>&1
bibtex manuscript
for i in 1 2 3; do pdflatex -interaction=nonstopmode manuscript >/dev/null 2>&1; done
grep -nE "^!|undefined|Overfull|multiply|Output written|Label\(s\)" manuscript.log
cp manuscript.pdf ../Opol_et_al_AIS_manuscript.pdf

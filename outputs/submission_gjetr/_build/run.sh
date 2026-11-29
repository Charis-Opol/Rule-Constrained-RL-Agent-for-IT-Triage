# Rebuild both manuscripts and export PDFs (needs Word)
python build.py gjetr-manuscript-template.docx || exit 1
for p in Opol_et_al_GJETR_manuscript blinded/GJETR_manuscript_blinded; do
  w="$(cygpath -aw "../$p")"
  powershell -ExecutionPolicy Bypass -File topdf.ps1 "$w.docx" "$w.pdf"
done

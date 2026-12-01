# Word word count, page count and PDF export.  powershell -File topdf.ps1 <docx> <pdf>
param($i,$o)
$w=New-Object -ComObject Word.Application; $w.Visible=$false
$d=$w.Documents.Open($i,$false,$true)
$d.ExportAsFixedFormat($o,17)
"pages $($d.ComputeStatistics(2)) words $($d.ComputeStatistics(0,$true))"
$d.Close($false); $w.Quit()

# Abre el .docx con Microsoft Word, actualiza la tabla de contenido y los campos, guarda el .docx y exporta el PDF.
# Uso: powershell -File herramientas\exportar_pdf.ps1 -Docx documento\INFORME_AVANCE_01.docx -Pdf documento\INFORME_AVANCE_01.pdf
param(
  [Parameter(Mandatory = $true)][string]$Docx,
  [Parameter(Mandatory = $true)][string]$Pdf
)
$docx = (Resolve-Path $Docx).Path
$pdf = Join-Path (Split-Path $docx) (Split-Path $Pdf -Leaf)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
  $doc = $word.Documents.Open($docx)
  foreach ($t in $doc.TablesOfContents) { $t.Update() }
  $doc.Fields.Update() | Out-Null
  foreach ($t in $doc.TablesOfContents) { $t.Update() }
  $doc.Save()
  $doc.ExportAsFixedFormat($pdf, 17)   # 17 = wdExportFormatPDF
  "Páginas: " + $doc.ComputeStatistics(2)
  $doc.Close($false)
} finally {
  $word.Quit()
}
"PDF: $pdf"

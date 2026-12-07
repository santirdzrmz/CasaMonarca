# Compila los entregables LaTeX con XeLaTeX y copia los PDF a entregables/pdf y entregables/entrega-final.
# El Gantt (entrega-final/01-Cronograma-Gantt.pdf) se exporta de Google Sheets; no se genera aquí.
# Requisitos: TeX Live o TinyTeX con xelatex en el PATH, y la fuente Arial instalada.
# Uso (desde cualquier carpeta):  powershell -ExecutionPolicy Bypass -File entregables/compilar.ps1

$ErrorActionPreference = 'Stop'
$base = $PSScriptRoot
$salida = Join-Path $base 'pdf'
New-Item -ItemType Directory -Force $salida | Out-Null

$entregaFinal = Join-Path $base 'entrega-final'
New-Item -ItemType Directory -Force $entregaFinal | Out-Null

$documentos = @(
    @{ Carpeta = 'reporte-tecnico';   Archivo = 'reporte-tecnico';   Pdf = '01-Reporte-tecnico.pdf' },
    @{ Carpeta = 'reporte-ejecutivo'; Archivo = 'reporte-ejecutivo'; Pdf = '02-Reporte-ejecutivo.pdf' },
    @{ Carpeta = 'manual-desarrollo'; Archivo = 'manual-desarrollo'; Pdf = '03-Manual-de-desarrollo.pdf' },
    @{ Carpeta = 'sdk';               Archivo = 'sdk';               Pdf = '04-Documentacion-SDK.pdf' },
    # Carpeta de entrega final (Gantt, enlace Git, firma de conformidad y bitácora)
    @{ Carpeta = 'evidencias';  Archivo = 'evidencias';  Pdf = '02-Enlace-Git-y-evidencias.pdf'; Destino = $entregaFinal },
    @{ Carpeta = 'conformidad'; Archivo = 'conformidad'; Pdf = '03-Firma-de-conformidad.pdf';    Destino = $entregaFinal },
    @{ Carpeta = 'bitacora';    Archivo = 'bitacora';    Pdf = '04-Bitacora-completa.pdf';       Destino = $entregaFinal }
)

foreach ($doc in $documentos) {
    $destino = if ($doc.Destino) { $doc.Destino } else { $salida }
    Push-Location (Join-Path $base $doc.Carpeta)
    try {
        # Dos pasadas: la segunda resuelve índice, referencias cruzadas y número total de páginas.
        foreach ($pasada in 1..2) {
            xelatex -interaction=nonstopmode -halt-on-error "$($doc.Archivo).tex" | Out-Null
            if ($LASTEXITCODE -ne 0) { throw "Falló la compilación de $($doc.Archivo).tex (ver $($doc.Archivo).log)" }
        }
        Copy-Item "$($doc.Archivo).pdf" (Join-Path $destino $doc.Pdf) -Force
        Write-Host "OK  $($doc.Pdf)"
    } finally {
        Pop-Location
    }
}

# Manuales de usuario (generados desde Markdown con docs/manuales/generar_pdf.py)
$manuales = Join-Path $base '..\docs\manuales\pdf\Manual-completo-Casa-Monarca.pdf'
if (Test-Path $manuales) {
    Copy-Item $manuales (Join-Path $salida '05-Manuales-de-usuario.pdf') -Force
    Write-Host 'OK  05-Manuales-de-usuario.pdf'
}

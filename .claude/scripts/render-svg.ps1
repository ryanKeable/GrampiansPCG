# Renders an SVG to a PNG with headless Edge so it can be inspected. Usage:
#   powershell -File .claude/scripts/render-svg.ps1 <svg-path> <png-out-path> [width] [height]
# Needs Microsoft Edge (ships with Windows). Writes <out>.png, plus a 480px-wide <out>.jpg
# (a hook blocks reading larger images). Read the .jpg; delete both once checked.
param(
  [Parameter(Mandatory)][string]$Svg,
  [Parameter(Mandatory)][string]$Out,
  [int]$Width = 1100,
  [int]$Height = 1100
)
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if (-not (Test-Path $edge)) { throw "Edge not found at $edge" }
$svgPath = (Resolve-Path $Svg).Path
$outPath = [System.IO.Path]::GetFullPath($Out)
Remove-Item $outPath -ErrorAction SilentlyContinue
Start-Process -FilePath $edge -Wait -WindowStyle Hidden -ArgumentList '--headless=new', '--disable-gpu', '--hide-scrollbars', "--screenshot=$outPath", "--window-size=$Width,$Height", ('file:///' + ($svgPath -replace '\\', '/'))
if (-not (Test-Path $outPath)) { throw "Render failed: no PNG at $outPath" }
Add-Type -AssemblyName System.Drawing
$img = [System.Drawing.Image]::FromFile($outPath)
$h = [int]($img.Height * 480 / $img.Width)
$bmp = New-Object System.Drawing.Bitmap 480, $h
$gfx = [System.Drawing.Graphics]::FromImage($bmp)
$gfx.InterpolationMode = 'HighQualityBicubic'
$gfx.DrawImage($img, 0, 0, 480, $h)
$jpg = [System.IO.Path]::ChangeExtension($outPath, 'jpg')
$bmp.Save($jpg, [System.Drawing.Imaging.ImageFormat]::Jpeg)
$img.Dispose(); $bmp.Dispose(); $gfx.Dispose()
Write-Output $jpg

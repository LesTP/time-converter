param(
    [string]$OutputDirectory = 'src/resources'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path | Split-Path -Parent
Set-Location $projectRoot

if (-not (Test-Path $OutputDirectory)) {
    New-Item -ItemType Directory -Path $OutputDirectory | Out-Null
}

Add-Type -AssemblyName System.Drawing

function New-IconPng {
    param(
        [int]$Size,
        [string]$Path
    )

    $bitmap = New-Object System.Drawing.Bitmap($Size, $Size)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    try {
        $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
        $graphics.Clear([System.Drawing.Color]::FromArgb(0x1E,0x1E,0x1E))

        $brush = New-Object System.Drawing.Drawing2D.LinearGradientBrush(
            (New-Object System.Drawing.RectangleF(0,0,$Size,$Size)),
            [System.Drawing.Color]::FromArgb(0x00,0x78,0xD4),
            [System.Drawing.Color]::FromArgb(0x29,0x29,0x29),
            45
        )
        $graphics.FillEllipse($brush, 0, 0, $Size, $Size)

        $fontSize = [Math]::Max([Math]::Round($Size * 0.38), 12)
        $font = New-Object System.Drawing.Font('Segoe UI Semibold', $fontSize, [System.Drawing.FontStyle]::Bold, [System.Drawing.GraphicsUnit]::Pixel)
        $format = New-Object System.Drawing.StringFormat
        $format.Alignment = [System.Drawing.StringAlignment]::Center
        $format.LineAlignment = [System.Drawing.StringAlignment]::Center

        $textRect = New-Object System.Drawing.RectangleF(0, 0, $Size, $Size)
        $graphics.DrawString('TC', $font, [System.Drawing.Brushes]::White, $textRect, $format)

        $bitmap.Save($Path, [System.Drawing.Imaging.ImageFormat]::Png)
    }
    finally {
        $graphics.Dispose()
        $bitmap.Dispose()
    }
}

$sizes = 16, 32, 48, 64, 128, 256
$pngPaths = @()
foreach ($size in $sizes) {
    $path = Join-Path $OutputDirectory ("icon-$size.png")
    New-IconPng -Size $size -Path $path
    $pngPaths += $path
    Write-Host "Generated $path" -ForegroundColor Green
}

$icoPath = Join-Path $OutputDirectory 'app.ico'

$fs = [System.IO.File]::Create($icoPath)
try {
    # ICONDIR header
    $fs.Write([byte[]](0,0,1,0,1,0), 0, 6)

    $png256 = [System.IO.File]::ReadAllBytes((Join-Path $OutputDirectory 'icon-256.png'))
    $entry = New-Object byte[] 16
    $entry[0] = 0      # width 0 == 256
    $entry[1] = 0      # height 0 == 256
    $entry[2] = 0      # color count
    $entry[3] = 0      # reserved
    $entry[4] = 0      # planes
    $entry[5] = 0
    $entry[6] = 32     # bit count (32bpp)
    $entry[7] = 0

    $sizeBytes = [System.BitConverter]::GetBytes([UInt32]$png256.Length)
    $offset = 6 + 16
    $offsetBytes = [System.BitConverter]::GetBytes([UInt32]$offset)
    $sizeBytes.CopyTo($entry, 8)
    $offsetBytes.CopyTo($entry, 12)

    $fs.Write($entry, 0, $entry.Length)
    $fs.Write($png256, 0, $png256.Length)
}
finally {
    $fs.Dispose()
}

Write-Host "Generated $icoPath" -ForegroundColor Green

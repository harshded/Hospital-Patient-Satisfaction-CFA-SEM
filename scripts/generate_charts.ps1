Add-Type -AssemblyName System.Drawing

$outDir = "C:\Users\harsh\Documents\TP\Mit\portfolio_staging\12-hospital-patient-satisfaction-cfa-sem\assets\charts"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

function New-Canvas {
    param([int]$W = 1280, [int]$H = 720)
    $bmp = New-Object System.Drawing.Bitmap($W, $H)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::ClearTypeGridFit
    $g.Clear([System.Drawing.Color]::White)
    return @{ Bmp = $bmp; G = $g }
}

$fontTitle    = New-Object System.Drawing.Font("Segoe UI", 20, [System.Drawing.FontStyle]::Bold)
$fontSubtitle = New-Object System.Drawing.Font("Segoe UI", 11, [System.Drawing.FontStyle]::Regular)
$fontAxis     = New-Object System.Drawing.Font("Segoe UI", 10, [System.Drawing.FontStyle]::Bold)
$fontLabel    = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Regular)
$fontVal      = New-Object System.Drawing.Font("Segoe UI", 9.5, [System.Drawing.FontStyle]::Bold)
$fontFoot     = New-Object System.Drawing.Font("Segoe UI", 8.5, [System.Drawing.FontStyle]::Italic)

$brushNavy  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(29, 78, 216))
$brushTeal  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(13, 148, 136))
$brushAmber = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(217, 119, 6))
$brushDark  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$brushMuted = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(71, 85, 105))
$brushCard  = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(248, 250, 252))
$brushWhite = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)

$penGrid = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(226, 232, 240), 1)
$penAxis = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(100, 116, 139), 1.5)
$penNavy = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(29, 78, 216), 2.2)
$penTeal = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(13, 148, 136), 2.6)
$penNavy.EndCap = [System.Drawing.Drawing2D.LineCap]::ArrowAnchor
$penTeal.EndCap = [System.Drawing.Drawing2D.LineCap]::ArrowAnchor

$sfCenter = New-Object System.Drawing.StringFormat; $sfCenter.Alignment = [System.Drawing.StringAlignment]::Center
$sfRight  = New-Object System.Drawing.StringFormat; $sfRight.Alignment  = [System.Drawing.StringAlignment]::Far

# ==============================================================================
# CHART 1: Clean Publication-Grade SEM Path Diagram (Stata 16 Exact Loadings)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Hospital Patient Satisfaction: Structural Equation Model (SEM)', $fontTitle, $brushDark, 60, 24)
$g.DrawString('Stata 16 Standardized Estimates (N = 300) | All 8 measurement loadings >= 0.80; SP & MQ tied #1 drivers (beta = 0.26)', $fontSubtitle, $brushMuted, 60, 60)

$indicators = @(
    @('checkup',      0.86, 130, 0),
    @('wait_time',    0.90, 195, 0),
    @('doc_quality',  0.88, 275, 1),
    @('diagnosis',    0.85, 340, 1),
    @('hygiene',      0.87, 420, 2),
    @('room_quality', 0.89, 485, 2),
    @('friendliness', 0.80, 565, 3),
    @('amenities',    0.98, 630, 3)
)
$latents = @(
    @('Service Process (SP)',   162, 0.26, $brushNavy),
    @('Medical Quality (MQ)',   307, 0.26, $brushNavy),
    @('Facility Quality (FQ)',  452, 0.20, $brushTeal),
    @('Support Services (SS)',  597, 0.18, $brushAmber)
)

# Outcome box on right
$g.FillRectangle($brushNavy, 960, 330, 240, 95)
$g.DrawString('Overall Patient', $fontAxis, $brushWhite, 1080, 350, $sfCenter)
$g.DrawString('Satisfaction (sat)', $fontAxis, $brushWhite, 1080, 372, $sfCenter)
$g.DrawString('Intercept = 10 | eps = 0.80', $fontLabel, $brushWhite, 1080, 398, $sfCenter)

# Draw latent ovals & structural paths to outcome
for ($i = 0; $i -lt 4; $i++) {
    $ly = [float]$latents[$i][1]
    $g.FillEllipse($latents[$i][3], 470, ($ly - 30), 220, 60)
    $g.DrawString($latents[$i][0], $fontVal, $brushWhite, 580, ($ly - 9), $sfCenter)

    $g.DrawLine($penTeal, 690, $ly, 958, 377)
    $mx = 824; $my = ($ly + 377) / 2.0 - 16
    $g.DrawString(("beta = {0:F2}" -f [double]$latents[$i][2]), $fontVal, $brushDark, $mx, $my, $sfCenter)
}

# Draw indicator boxes & measurement arrows
foreach ($ind in $indicators) {
    $iy = [float]$ind[2]
    $lIdx = [int]$ind[3]
    $ly = [float]$latents[$lIdx][1]
    $g.FillRectangle($brushCard, 90, ($iy - 20), 190, 40)
    $g.DrawRectangle($penAxis, 90, ($iy - 20), 190, 40)
    $g.DrawString($ind[0], $fontAxis, $brushDark, 185, ($iy - 9), $sfCenter)

    $g.DrawLine($penNavy, 470, $ly, 282, $iy)
    $g.DrawString(("{0:F2}" -f [double]$ind[1]), $fontVal, $brushNavy, 365, (($iy + $ly)/2.0 - 12), $sfCenter)
}
$g.DrawString('Source: Stata 16 SEM Path Diagram (N = 300, SERVQUAL Healthcare Survey).', $fontFoot, $brushMuted, 60, 682)
$c.Bmp.Save((Join-Path $outDir "01_sem_path_diagram.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 2: CFA Measurement Loadings (8 Indicators)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('CFA Standardized Factor Loadings Across 8 SERVQUAL Indicators', $fontTitle, $brushDark, 60, 28)
$g.DrawString('All loadings range from 0.80 to 0.98 (well above the 0.70 psychometric threshold) — confirming strong construct validity', $fontSubtitle, $brushMuted, 60, 64)

$left = 250; $top = 130; $right = 1190; $bottom = 615; $plotW = $right - $left; $plotH = $bottom - $top
for ($v = 0.0; $v -le 1.01; $v += 0.2) {
    $px = [float]($left + $v * $plotW)
    $g.DrawLine($penGrid, $px, $top, $px, $bottom)
    $g.DrawString(("{0:F1}" -f $v), $fontLabel, $brushMuted, $px, $bottom + 10, $sfCenter)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$lRows = @(
    @('amenities (SS)', 0.98, $brushAmber),
    @('wait_time (SP)', 0.90, $brushNavy),
    @('room_quality (FQ)', 0.89, $brushTeal),
    @('doc_quality (MQ)', 0.88, $brushNavy),
    @('hygiene (FQ)', 0.87, $brushTeal),
    @('checkup (SP)', 0.86, $brushNavy),
    @('diagnosis (MQ)', 0.85, $brushNavy),
    @('friendliness (SS)', 0.80, $brushAmber)
)
$rh = $plotH / $lRows.Count
for ($i = 0; $i -lt $lRows.Count; $i++) {
    $cy = $top + ($i + 0.5) * $rh
    $w = [double]$lRows[$i][1] * $plotW
    $g.DrawString($lRows[$i][0], $fontAxis, $brushDark, $left - 12, [float]($cy - 9), $sfRight)
    $g.FillRectangle($lRows[$i][2], [float]$left, [float]($cy - 14), [float]$w, [float]28)
    $g.DrawString(("{0:F2}" -f [double]$lRows[$i][1]), $fontVal, $lRows[$i][2], [float]($left + $w + 8), [float]($cy - 9))
}
$g.DrawString('Source: Stata 16 CFA Output & src/sem_patient_satisfaction.py.', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "02_cfa_factor_loadings.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 3: Structural Path Coefficients (Priority Ranking for Hospitals)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Hospital Investment Priorities: Structural Impact on Satisfaction', $fontTitle, $brushDark, 60, 28)
$g.DrawString('Service Process (SP) and Medical Quality (MQ) tie as #1 satisfaction levers (beta = 0.26 each), ahead of Facility & Support', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
$maxY = 0.35
foreach ($v in @(0.0, 0.1, 0.2, 0.3)) {
    $y = $bottom - ($v / $maxY) * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString(("{0:F1}" -f $v), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$pBars = @(
    @("Service Process (SP)`nWait Time & Checkup", 0.26, $brushNavy),
    @("Medical Quality (MQ)`nDoctor & Diagnosis",   0.26, $brushNavy),
    @("Facility Quality (FQ)`nHygiene & Rooms",     0.20, $brushTeal),
    @("Support Services (SS)`nStaff & Amenities",   0.18, $brushAmber)
)
$slot = $plotW / 4.0
for ($i = 0; $i -lt 4; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $bh = ([double]$pBars[$i][1] / $maxY) * $plotH
    $g.FillRectangle($pBars[$i][2], [float]($cx - 65), [float]($bottom - $bh), [float]130, [float]$bh)
    $g.DrawString(("beta = {0:F2}" -f [double]$pBars[$i][1]), $fontVal, $pBars[$i][2], [float]$cx, [float]($bottom - $bh - 24), $sfCenter)
    $g.DrawString($pBars[$i][0], $fontAxis, $brushDark, [float]$cx, $bottom + 12, $sfCenter)
}
$g.DrawString('Source: Stata 16 SEM Structural Path Coefficients onto Overall Patient Satisfaction (sat).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "03_structural_impact_priority.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

# ==============================================================================
# CHART 4: Psychometric Reliability (AVE, Composite Reliability & Fornell-Larcker)
# ==============================================================================
$c = New-Canvas; $g = $c.G
$g.DrawString('Psychometric Validity: AVE, Composite Reliability & Discriminant Check', $fontTitle, $brushDark, 60, 28)
$g.DrawString('All 4 constructs exceed AVE >= 0.50 and CR >= 0.70, while sqrt(AVE) >> max inter-construct |r| (<= 0.16)', $fontSubtitle, $brushMuted, 60, 64)

$left = 110; $top = 135; $right = 1200; $bottom = 605; $plotW = $right - $left; $plotH = $bottom - $top
for ($v = 0.0; $v -le 1.01; $v += 0.2) {
    $y = $bottom - $v * $plotH
    $g.DrawLine($penGrid, $left, $y, $right, $y)
    $g.DrawString(("{0:F1}" -f $v), $fontLabel, $brushMuted, $left - 10, $y - 8, $sfRight)
}
$g.DrawLine($penAxis, $left, $bottom, $right, $bottom); $g.DrawLine($penAxis, $left, $top, $left, $bottom)

$vData = @(
    @('Service Process (SP)',  0.7748, 0.8730, 0.160),
    @('Medical Quality (MQ)',  0.7485, 0.8561, 0.073),
    @('Facility Quality (FQ)', 0.7745, 0.8729, 0.063),
    @('Support Services (SS)', 0.8002, 0.8878, 0.160)
)
$slot = $plotW / 4.0; $bw = 46
for ($i = 0; $i -lt 4; $i++) {
    $cx = $left + ($i + 0.5) * $slot
    $h1 = [double]$vData[$i][1] * $plotH
    $h2 = [double]$vData[$i][2] * $plotH
    $h3 = [double]$vData[$i][3] * $plotH
    $g.FillRectangle($brushNavy,  [float]($cx - 74), [float]($bottom - $h1), [float]$bw, [float]$h1)
    $g.FillRectangle($brushTeal,  [float]($cx - 23), [float]($bottom - $h2), [float]$bw, [float]$h2)
    $g.FillRectangle($brushAmber, [float]($cx + 28), [float]($bottom - $h3), [float]$bw, [float]$h3)

    $g.DrawString(("{0:F2}" -f [double]$vData[$i][1]), $fontVal, $brushNavy,  [float]($cx - 51), [float]($bottom - $h1 - 22), $sfCenter)
    $g.DrawString(("{0:F2}" -f [double]$vData[$i][2]), $fontVal, $brushTeal,  [float]($cx),      [float]($bottom - $h2 - 22), $sfCenter)
    $g.DrawString(("{0:F2}" -f [double]$vData[$i][3]), $fontVal, $brushAmber, [float]($cx + 51), [float]($bottom - $h3 - 22), $sfCenter)
    $g.DrawString($vData[$i][0], $fontAxis, $brushDark, [float]$cx, $bottom + 14, $sfCenter)
}
$g.FillRectangle($brushNavy, 660, 96, 16, 14);  $g.DrawString('AVE (>= 0.50)', $fontAxis, $brushDark, 682, 93)
$g.FillRectangle($brushTeal, 825, 96, 16, 14);  $g.DrawString('Composite Reliability (>= 0.70)', $fontAxis, $brushDark, 847, 93)
$g.FillRectangle($brushAmber, 1085, 96, 16, 14); $g.DrawString('Max |r|', $fontAxis, $brushDark, 1107, 93)
$g.DrawString('Source: src/sem_patient_satisfaction.py (AVE, CR & Fornell-Larcker Discriminant Validity).', $fontFoot, $brushMuted, 60, 680)
$c.Bmp.Save((Join-Path $outDir "04_psychometric_validity_ave_cr.png"), [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $c.Bmp.Dispose()

Write-Output "Generated 4 CFA/SEM charts successfully in $outDir"

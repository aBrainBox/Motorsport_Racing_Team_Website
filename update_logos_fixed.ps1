$directory = "d:\June Websites\Motorsport & Racing Team Website"

$newSvg = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" style="margin-right: 8px; vertical-align: text-bottom;">
  <rect x="2" y="2" width="2" height="20" rx="1" fill="var(--brand-orange)"/>
  <path d="M4 2H9V7H4V2Z" fill="var(--brand-orange)"/>
  <path d="M14 2H19V7H14V2Z" fill="var(--brand-orange)"/>
  <path d="M9 7H14V12H9V7Z" fill="var(--brand-orange)"/>
  <path d="M19 7H24V12H19V7Z" fill="var(--brand-orange)"/>
  <path d="M4 12H9V17H4V12Z" fill="var(--brand-orange)"/>
  <path d="M14 12H19V17H14V12Z" fill="var(--brand-orange)"/>
</svg>'

$files = Get-ChildItem -Path $directory -Filter "*.html"

foreach ($file in $files) {
    $content = Get-Content -Path $file.FullName -Raw
    
    # We want to match <svg ...> up to </svg> ensuring there's NO other <svg> in between.
    $pattern = '(?si)<svg(?:(?!<svg).)*?</svg>\s*(?=RACING TEAM)'
    
    $newContent = [regex]::Replace($content, $pattern, "$newSvg`n        ")
    
    if ($newContent -ne $content) {
        Set-Content -Path $file.FullName -Value $newContent -Encoding UTF8
        Write-Host "Updated $($file.Name)"
    }
}

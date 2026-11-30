# 스킬을 이 PC의 Claude Code에 설치한다(여러 번 실행해도 안전)
$kit = Split-Path $PSScriptRoot -Parent
$dst = Join-Path $env:USERPROFILE '.claude\skills\english-slides'
New-Item -ItemType Directory -Force $dst | Out-Null
Copy-Item (Join-Path $PSScriptRoot 'english-slides\SKILL.md') $dst -Force
[IO.File]::WriteAllText((Join-Path $dst 'kit_path.txt'), $kit, (New-Object Text.UTF8Encoding $false))
Write-Host "installed: $dst"

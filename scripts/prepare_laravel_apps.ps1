<#
  Download actual public Laravel project sources and apply deployment templates.
  DOES NOT deploy or push, modify your GitHub repositories, or copy company databases.
  Usage: powershell -ExecutionPolicy Bypass -File .\scripts\prepare_laravel_apps.ps1
#>
param([string]$Destination = "$PSScriptRoot\..\hosted-apps")
$ErrorActionPreference = 'Stop'
$Root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$Destination = [System.IO.Path]::GetFullPath($Destination)
New-Item -ItemType Directory -Force -Path $Destination | Out-Null
$apps = @('Drone-Operation','OC-Jaya','pertamina-lube-app')
foreach ($name in $apps) {
  $target = Join-Path $Destination $name
  if (-not (Test-Path $target)) {
    Write-Host "Cloning $name (your public original Laravel project)..."
    & git clone "https://github.com/R3tarb0y/$name.git" $target
    if ($LASTEXITCODE -ne 0) { throw "git clone failed for $name" }
  } else {
    Write-Host "Already exists, keeping local working tree: $target"
  }
  foreach ($file in @('Dockerfile','.dockerignore','railway.toml')) {
    $source = Join-Path $Root "deploy\laravel\$file"
    $dest = Join-Path $target $file
    if (Test-Path $dest) {
      Write-Warning "Not overwriting existing: $dest"
    } else {
      Copy-Item $source $dest
    }
  }
  Write-Host "Ready for inspection: $target" -ForegroundColor Green
}
Write-Host "Inspect database migrations and secrets before pushing each deployment template." -ForegroundColor Yellow

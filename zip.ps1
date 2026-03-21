# Build bg3mm_modpack.zip from the current directory
# Uses tar (built into Windows 10/11) to handle large files
# Excludes: .venv, .git, bg3mm.egg-info, dist, __pycache__, *.pyc

$ErrorActionPreference = "Stop"
$repoRoot = $PSScriptRoot
$zipName = "bg3mm_modpack.zip"
$zipPath = Join-Path (Split-Path $repoRoot -Parent) $zipName

# Remove existing zip if present
if (Test-Path $zipPath) {
    Remove-Item $zipPath -Force
    Write-Host "Removed existing $zipName"
}

Write-Host "Compressing to $zipName ..."
Write-Host "Source: $repoRoot"
Write-Host "Destination: $zipPath"

# Use tar with zip format — handles large files without stream limits
Push-Location (Split-Path $repoRoot -Parent)
$folderName = Split-Path $repoRoot -Leaf

tar -a -cf $zipPath `
    --exclude=".git" `
    --exclude=".venv" `
    --exclude="__pycache__" `
    --exclude="*.pyc" `
    --exclude="bg3mm.egg-info" `
    --exclude="dist" `
    $folderName

Pop-Location

if (Test-Path $zipPath) {
    $sizeMB = [math]::Round((Get-Item $zipPath).Length / 1MB, 1)
    Write-Host "Done: $zipPath ($sizeMB MB)"
} else {
    Write-Host "ERROR: Zip file was not created"
}

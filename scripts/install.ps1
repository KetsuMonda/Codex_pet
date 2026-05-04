$ErrorActionPreference = "Stop"

$sourceRoot = Split-Path -Parent $PSScriptRoot
$targetRoot = Join-Path $HOME ".codex\pets\accelerate-your-mind"

New-Item -ItemType Directory -Force $targetRoot | Out-Null
Copy-Item -LiteralPath (Join-Path $sourceRoot "pet.json") -Destination (Join-Path $targetRoot "pet.json") -Force
Copy-Item -LiteralPath (Join-Path $sourceRoot "spritesheet.webp") -Destination (Join-Path $targetRoot "spritesheet.webp") -Force

Write-Host "Installed Accelerate Your Mind Codex pet to $targetRoot"

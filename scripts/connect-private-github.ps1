param(
    [Parameter(Mandatory = $false)]
    [string]$RepoName = "devflow-private-workflow",

    [Parameter(Mandatory = $false)]
    [string]$BranchName = "main"
)

$ErrorActionPreference = "Stop"

Write-Host "[1/4] Ensure current path is project root"
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $projectRoot

Write-Host "[2/4] Initialize git repository if needed"
if (-not (Test-Path ".git")) {
    git init
    git checkout -b $BranchName
}
else {
    Write-Host "Git repository already initialized"
}

Write-Host "[3/4] Create private GitHub repository"
# Requires: gh auth login
$createResult = gh repo create $RepoName --private --source . --remote origin --push --confirm 2>&1
Write-Host $createResult

Write-Host "[4/4] Done"
Write-Host "Private repository connected as origin."

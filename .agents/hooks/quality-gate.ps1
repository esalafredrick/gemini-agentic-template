if (-not (Test-Path "package.json")) {
  Write-Output "No package.json found yet; skipping lint/typecheck/test gate."
  exit 0
}
$pkg = Get-Content "package.json" -Raw | ConvertFrom-Json
$scripts = $pkg.scripts
foreach ($name in @("typecheck", "lint", "test")) {
  if ($scripts.PSObject.Properties.Name -contains $name) {
    Write-Output "Running quality gate: npm run $name"
    npm run $name
    if ($LASTEXITCODE -ne 0) {
      Write-Error "BLOCKED by quality-gate.ps1: 'npm run $name' failed."
      exit 1
    }
  }
}
exit 0

param([string]$Command = "")
$blocked = @(
  "git\s+push\s+.*--force",
  "git\s+push\s+.*-f\b",
  "git\s+reset\s+--hard",
  "rm\s+-rf\s+/"
)
foreach ($pattern in $blocked) {
  if ($Command -match $pattern) {
    Write-Error "BLOCKED by guard-shell.ps1: Destructive command matched '$pattern'."
    exit 1
  }
}
if ($Command -match "git\s+commit") {
  $branch = (git rev-parse --abbrev-ref HEAD 2>$null).Trim()
  if ($branch -eq "main" -or $branch -eq "staging") {
    Write-Error "BLOCKED by guard-shell.ps1: Direct commits to '$branch' are forbidden. Use /git-flow."
    exit 1
  }
}
exit 0

param(
  [Parameter(Mandatory = $true)]
  [string]$Command
)

$root = Split-Path -Parent $PSScriptRoot
$env:PYTHONPATH = Join-Path $root 'src'
python (Join-Path $root 'main.py') $Command

$root = Split-Path -Parent $PSScriptRoot
python -m unittest discover -s (Join-Path $root 'tests') -p 'test_*.py' -v

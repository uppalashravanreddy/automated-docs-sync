$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
python "$scriptDir\secret_guard.py"

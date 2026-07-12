param(
    [string]$Python = "python"
)

$ErrorActionPreference = "Stop"

Write-Host "[emma-lite] Bootstrapping Windows environment..."

if (-not (Get-Command $Python -ErrorAction SilentlyContinue)) {
    if (Get-Command py -ErrorAction SilentlyContinue) {
        $Python = "py"
    } else {
        throw "Python was not found on PATH. Install Python 3.11+ before running this script."
    }
}

if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..."
    if ($Python -eq "py") {
        & py -3 -m venv .venv
    } else {
        & $Python -m venv .venv
    }
}

$VenvPython = ".\.venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    throw "Virtual environment bootstrap failed: $VenvPython not found."
}

Write-Host "Upgrading pip and installing dependencies..."
& $VenvPython -m pip install --upgrade pip
& $VenvPython -m pip install -r requirements.txt
if (Test-Path "requirements-dev.txt") {
    & $VenvPython -m pip install -r requirements-dev.txt
}

& $VenvPython -m pre_commit install

if (-not (Test-Path ".env") -and (Test-Path ".env.example")) {
    Write-Host "Creating local .env from .env.example..."
    Copy-Item ".env.example" ".env"
}

Write-Host "Bootstrap complete."
Write-Host "Next: update .env with your Gemini key (if needed), then run .\.venv\Scripts\python.exe app.py"
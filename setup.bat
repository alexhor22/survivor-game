@echo off
echo === survivor-game setup ===
echo.

:: ---- Python venv ----
echo [1/4] Creating virtual environment...
python -m venv .venv
if errorlevel 1 (
    echo ERROR: Could not create venv. Is Python 3 on your PATH?
    pause & exit /b 1
)

echo [2/4] Installing dependencies...
call .venv\Scripts\activate
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: pip install failed.
    pause & exit /b 1
)

:: ---- Git ----
git --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo [3/4] Git not found. Install it from https://git-scm.com and re-run this script.
    pause & exit /b 1
)

echo [3/4] Initialising git repo...
git init
git branch -m main
git config user.email "alexhor22@gmail.com"
git config user.name "Alex"
git add .
git commit -m "Initial commit: bullet-heaven game scaffold with pygame"

:: ---- GitHub ----
echo.
echo [4/4] Create the GitHub repo and push with these commands:
echo   gh auth login
echo   gh repo create survivor-game --public --source=. --remote=origin --push
echo.
echo (If you don't have gh: winget install --id GitHub.cli)
echo.
echo === Setup done! To run the game: ===
echo   .venv\Scripts\activate
echo   python main.py
echo.
pause

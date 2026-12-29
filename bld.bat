@echo off
REM Build, install and test in the current Python environment.
cd /d "%~dp0"
python -m pip install ".[test]" || exit /b 1
python -m pytest tests

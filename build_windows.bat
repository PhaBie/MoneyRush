@echo off
cd /d "%~dp0"
set "PYTHON_EXE=python"
if exist ".venv\Scripts\python.exe" set "PYTHON_EXE=.venv\Scripts\python.exe"
"%PYTHON_EXE%" -m pip install --upgrade pip
"%PYTHON_EXE%" -m pip install -r requirements.txt
"%PYTHON_EXE%" -m PyInstaller --noconfirm --clean --windowed --onedir --name MoneyRush --collect-data pgzero --add-data "images;images" --add-data "sounds;sounds" main.py
echo.
echo Build complete. EXE: dist\MoneyRush\MoneyRush.exe
pause

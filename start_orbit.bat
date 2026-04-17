@echo off
echo Starting Orbit Personal Assistant...
call "%~dp0venv\Scripts\activate.bat"
python "%~dp0main.py"
pause

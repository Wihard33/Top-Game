@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 goto :error
)

set "PY=%~dp0venv\Scripts\python.exe"

"%PY%" -c "import django, PIL" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    "%PY%" -m pip install --upgrade pip
    "%PY%" -m pip install "django==6.1.3" pillow
    if errorlevel 1 goto :error
)

"%PY%" manage.py migrate --noinput
if errorlevel 1 goto :error

start "" cmd /c "timeout /t 2 /nobreak >nul && start http://127.0.0.1:8000/"

echo Starting Django server at http://127.0.0.1:8000/
"%PY%" manage.py runserver
goto :end

:error
echo.
echo Launch failed. Check Python installation and output above.
pause

:end

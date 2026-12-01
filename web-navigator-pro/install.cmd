@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
set "PY_CMD="

python -c "import sys; sys.exit(0 if sys.version_info[0]==3 else 1)" >nul 2>nul
if %errorlevel%==0 set "PY_CMD=python"

if not defined PY_CMD (
  py -3 -c "import sys; sys.exit(0 if sys.version_info[0]==3 else 1)" >nul 2>nul
  if %errorlevel%==0 set "PY_CMD=py -3"
)

if not defined PY_CMD (
  for /d %%D in ("%LocalAppData%\Programs\Python\Python3*") do (
    if exist "%%~fD\python.exe" set "PY_CMD=%%~fD\python.exe"
  )
)

if not defined PY_CMD (
  echo Python 3 nao encontrado. Tentando instalacao automatica...
  where winget >nul 2>nul
  if %errorlevel%==0 (
    winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements --silent
    for /d %%D in ("%LocalAppData%\Programs\Python\Python3*") do (
      if exist "%%~fD\python.exe" set "PY_CMD=%%~fD\python.exe"
    )
  )
)

if not defined PY_CMD (
  where powershell >nul 2>nul
  if %errorlevel%==0 (
    powershell -NoProfile -ExecutionPolicy Bypass -File "%SCRIPT_DIR%install.ps1" %*
    exit /b %errorlevel%
  )
  echo Erro: Nao foi possivel instalar ou localizar Python 3 automaticamente.
  exit /b 1
)

if "%PY_CMD%"=="python" (
  python "%SCRIPT_DIR%scripts\install.py" %*
  exit /b %errorlevel%
)
if "%PY_CMD%"=="py -3" (
  py -3 "%SCRIPT_DIR%scripts\install.py" %*
  exit /b %errorlevel%
)
"%PY_CMD%" "%SCRIPT_DIR%scripts\install.py" %*
exit /b %errorlevel%

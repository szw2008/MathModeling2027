@echo off
setlocal
for %%V in (PYTHONPATH PYTHONHOME PYTHONNOUSERSITE PYTHONUSERBASE PYTHONPYCACHEPREFIX PYTHONUTF8 PYTHONIOENCODING PIP_CONFIG_FILE PIP_INDEX_URL PIP_TARGET PIP_CACHE_DIR PIP_TRUSTED_HOST) do set "%%V="
set "PYTHONROOT=%~dp0Python313"
set "PY=%PYTHONROOT%\python.exe"
set "PYTHONUTF8=1"
cd /d "%~dp0"
set "ROOT=%CD%"
title MathModeling2027 - JupyterLab
echo Starting JupyterLab for:
echo   %ROOT%
echo Keep this window open. Press Ctrl+C twice to stop the server.
echo.
"%PY%" -m jupyterlab --ServerApp.root_dir="%ROOT%"
set "ERR=%ERRORLEVEL%"
echo.
if not "%ERR%"=="0" echo JupyterLab exited with code %ERR%.
pause
endlocal & exit /b %ERR%

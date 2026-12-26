@echo off
setlocal
for %%V in (PYTHONPATH PYTHONHOME PYTHONNOUSERSITE PYTHONUSERBASE PYTHONPYCACHEPREFIX PYTHONUTF8 PYTHONIOENCODING PIP_CONFIG_FILE PIP_INDEX_URL PIP_TARGET PIP_CACHE_DIR PIP_TRUSTED_HOST) do set "%%V="
set "PYTHONROOT=%~dp0Python313"
set "PYTHONUTF8=1"
set "PATH=%PYTHONROOT%;%PYTHONROOT%\Scripts;%PATH%"
cd /d "%~dp0"
title MathModeling2027 - Python Command Prompt
echo Python 3.13.9 and the math-modeling libraries are ready.
echo Working folder: %CD%
echo Try: python --version
echo Try: python -m pip list
echo.
cmd /k

@echo off
setlocal
for %%V in (PYTHONPATH PYTHONHOME PYTHONNOUSERSITE PYTHONUSERBASE PYTHONPYCACHEPREFIX PYTHONUTF8 PYTHONIOENCODING PIP_CONFIG_FILE PIP_INDEX_URL PIP_TARGET PIP_CACHE_DIR PIP_TRUSTED_HOST) do set "%%V="
set "PYTHONROOT=%~dp0Python313"
set "PY=%PYTHONROOT%\python.exe"
set "PYTHONUTF8=1"
set "MPLBACKEND=Agg"
cd /d "%~dp0"
set "ROOT=%CD%"
chcp 65001 >nul
title MathModeling2027 - Self-check and examples
echo ============================================================
echo MathModeling 2027 - environment self-check and examples
echo All output is written inside this desktop copy.
echo ============================================================
echo.
echo [1/3] Environment self-check: hello_mathmodeling.py
"%PY%" "%ROOT%\code\hello_mathmodeling.py"
if errorlevel 1 goto failed
echo.
echo [2/3] Linear regression with scikit-learn: linear_regression_basic.py
"%PY%" "%ROOT%\code\linear_regression_basic.py"
if errorlevel 1 goto failed
echo.
echo [3/3] OLS inference with statsmodels: linear_regression_paper.py
"%PY%" "%ROOT%\code\linear_regression_paper.py"
if errorlevel 1 goto failed
echo.
echo ============================================================
echo All three scripts finished successfully.
echo Generated files: demo.png, linear_regression_result.png,
echo linear_regression_residuals.png, regression_summary.txt
echo ============================================================
pause
exit /b 0
:failed
echo.
echo A step failed. Please read the error message above.
pause
exit /b 1

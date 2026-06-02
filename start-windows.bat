@echo off
REM Lanzador para Windows: inicia el servidor local y abre la galaxia.
cd /d "%~dp0"
py server.py 2>nul || python server.py
pause

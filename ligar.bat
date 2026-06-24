@echo off
echo Iniciando o E-commerce no Docker...
start /b docker compose up
timeout /t 6 /nobreak >nul
start http://localhost:8000/docs
pause
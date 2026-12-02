@echo off
REM UdiCapas Gestao - inicia o sistema no Windows (duplo clique)
cd /d "%~dp0"
where python >nul 2>nul || (echo Python nao encontrado. Instale em https://www.python.org/downloads/ marcando "Add Python to PATH". & pause & exit /b 1)
if not exist .venv (
  echo Criando ambiente virtual...
  python -m venv .venv
)
call .venv\Scripts\activate.bat
pip install -q -r requirements.txt
start "" http://localhost:5000
python run.py
pause

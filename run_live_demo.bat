@echo off
rem Live incident demo on port 8502 (the full prototype stays on 8501).
rem Runs the pre-flight check first: agent, one live incident, and the local model (warmed up).
cd /d "%~dp0"
call .venv\Scripts\activate.bat
python -m tools.preflight_demo
if errorlevel 1 (
    echo.
    echo The core pipeline failed. Read the PROBLEM line above. Starting the dashboard anyway.
    pause
)
python -m streamlit run dashboard\live_app.py --server.port 8502

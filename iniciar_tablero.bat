@echo off
cd /d %~dp0
python -m streamlit run src\tablero_visual.py
pause
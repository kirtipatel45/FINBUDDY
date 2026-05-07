@echo off
echo Installing Streamlit...
pip install streamlit

echo Starting FinBuddy Fixed Dashboard...
echo.
echo Dashboard will open in your browser at: http://localhost:8501
echo.
streamlit run fixed_dashboard.py

pause
@echo off
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting Money Manager Dashboard...
echo.
python app.py
pause
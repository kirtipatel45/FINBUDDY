@echo off
echo Testing Excel Merger manually...

cd excel-merger
echo Current directory: %cd%
echo Files in directory:
dir *.py

echo.
echo Launching Excel Merger...
python merge_excels.py

pause
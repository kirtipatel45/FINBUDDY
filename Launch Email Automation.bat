@echo off
chcp 65001 >nul
cd /d "%~dp0FinBuddy\auto_mail_sending"
python bulk_mailer.py
pause

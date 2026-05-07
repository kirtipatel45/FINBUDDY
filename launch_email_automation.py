# -*- coding: utf-8 -*-
"""
Email Automation Launcher
Run this script to launch the Email Automation tool
"""
import os
import sys
import subprocess

# Set environment variables for proper encoding
os.environ['PYTHONIOENCODING'] = 'utf-8'

# Fix Windows encoding issues
if sys.platform.startswith('win'):
    try:
        import codecs
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except:
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.detach())

def launch_email_automation():
    """Launch the Email Automation tool"""
    try:
        # Get the directory where this script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        bulk_mailer_path = os.path.join(script_dir, "FinBuddy", "auto_mail_sending", "bulk_mailer.py")
        
        # Check if the file exists
        if not os.path.exists(bulk_mailer_path):
            print(f"Error: Could not find bulk_mailer.py at {bulk_mailer_path}")
            input("Press Enter to exit...")
            return
        
        print("Launching Email Automation...")
        print(f"Script location: {bulk_mailer_path}")
        
        # Change to the correct directory and run the script
        os.chdir(os.path.join(script_dir, "FinBuddy", "auto_mail_sending"))
        
        # Run the bulk mailer script
        subprocess.run([sys.executable, "bulk_mailer.py"], check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"Error running Email Automation: {e}")
        input("Press Enter to exit...")
    except Exception as e:
        print(f"Unexpected error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    launch_email_automation()

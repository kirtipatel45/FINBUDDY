# -*- coding: utf-8 -*-

import os
import sys
import locale

# Set environment variables for proper encoding
os.environ['PYTHONIOENCODING'] = 'utf-8'

# Fix Windows encoding issues
if sys.platform.startswith('win'):
    try:
        # Set console to UTF-8
        import codecs
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except:
        # Fallback for older Python versions
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.detach())
import pandas as pd
import smtplib
from email.message import EmailMessage
from tkinter import *
from tkinter import filedialog, messagebox
from datetime import datetime
from threading import Thread

# GUI State Variables
data_file = ""
attachments_folder = ""
log_file = "email_log.txt"
sender_email = ""
app_password = ""


# Email function
def send_email(to_email, subject, body, attachment_path):
    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = to_email
    msg.set_content(body)

    if os.path.exists(attachment_path):
        try:
            with open(attachment_path, 'rb') as f:
                file_data = f.read()
                file_name = os.path.basename(attachment_path)
                msg.add_attachment(
                    file_data,
                    maintype='application',
                    subtype='octet-stream',
                    filename=file_name
                )
        except Exception as e:
            return False, f"Error reading attachment: {str(e)}"
    else:
        return False, f"Attachment not found: {attachment_path}"

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender_email, app_password)
            smtp.send_message(msg)
        return True, "Success"
    except Exception as e:
        return False, str(e)


# Logging
def log_status(email, status, error="", to_gui=True):
    time_str = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_text = f"[{time_str}] {email}: {status} | {error}"
    # ✅ Force UTF-8 encoding while writing log
    with open(log_file, 'a', encoding='utf-8') as log:
        log.write(log_text + "\n")
    if to_gui:
        try:
            status_box.insert(END, log_text + "\n")
            status_box.see(END)
        except Exception as e:
            # Handle encoding issues in GUI display
            safe_text = log_text.encode('ascii', 'replace').decode('ascii')
            status_box.insert(END, safe_text + "\n")
            status_box.see(END)


# Background thread
def start_sending_thread():
    thread = Thread(target=start_sending)
    thread.start()


def start_sending():
    global sender_email, app_password
    sender_email = email_entry.get().strip()
    app_password = password_entry.get().strip()

    if not sender_email or not app_password:
        messagebox.showerror("Error", "Please enter both Gmail ID and App Password.")
        return
    if not data_file or not attachments_folder:
        messagebox.showerror("Error", "Please select both Excel file and attachment folder.")
        return

    try:
        # Try different encoding methods for Excel reading
        encodings = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1']
        df = None
        
        for encoding in encodings:
            try:
                df = pd.read_excel(data_file, engine="openpyxl")
                break
            except UnicodeDecodeError:
                continue
            except Exception as e:
                if encoding == encodings[-1]:  # Last encoding attempt
                    messagebox.showerror("Error", f"Failed to load Excel: {e}")
                    return
                continue
        
        if df is None:
            messagebox.showerror("Error", "Could not read Excel file with any encoding")
            return
            
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load Excel: {e}")
        return

    success_count = 0
    fail_count = 0
    status_box.delete(1.0, END)

    for _, row in df.iterrows():
        name = row['Name']
        email = row['Email']
        order_id = row['OrderID']
        amount = row['Amount']
        subject = f"Your Order Confirmation - Order {order_id}"
        body = f"""Hello {name},

Thank you for your purchase! Your order ID is {order_id}, and the total amount is {amount}.

Please find your invoice attached.

Regards,
Ashish"""

        attach_path = os.path.join(attachments_folder, f"{name}.pdf")
        success, result = send_email(email, subject, body, attach_path)

        log_status(email, "Success" if success else "Failed", "" if success else result)
        if success:
            success_count += 1
        else:
            fail_count += 1

    status_box.insert(END, f"\n✅ Sent: {success_count} | ❌ Failed: {fail_count}\nLog file: {log_file}\n")
    status_box.see(END)
    messagebox.showinfo("Done", f"✅ Sent: {success_count}\n❌ Failed: {fail_count}")


# GUI file selectors
def choose_excel():
    global data_file
    data_file = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx *.xls")])
    lbl_excel.config(text=f"Selected: {os.path.basename(data_file)}")


def choose_folder():
    global attachments_folder
    attachments_folder = filedialog.askdirectory()
    lbl_folder.config(text=f"Folder: {attachments_folder}")


# GUI Setup
try:
    app = Tk()
    app.title("Bulk Email Sender with Attachments")
    app.geometry("600x600")
except Exception as e:
    print(f"Error creating GUI: {e}")
    sys.exit(1)

# Email Entry
Label(app, text="Gmail ID:", font=("Arial", 12)).pack()
email_entry = Entry(app, width=50)
email_entry.pack()

Label(app, text="App Password:", font=("Arial", 12)).pack()
password_entry = Entry(app, show="*", width=50)
password_entry.pack()

# Excel & Folder
Label(app, text="Step 1: Select Excel File", font=("Arial", 12)).pack(pady=5)
Button(app, text="Choose Excel", command=choose_excel).pack()
lbl_excel = Label(app, text="No file selected")
lbl_excel.pack()

Label(app, text="Step 2: Select Attachment Folder", font=("Arial", 12)).pack(pady=5)
Button(app, text="Choose Folder", command=choose_folder).pack()
lbl_folder = Label(app, text="No folder selected")
lbl_folder.pack()

Button(app, text="Start Mailing", font=("Arial", 14), bg="green", fg="white", command=start_sending_thread).pack(pady=10)

Label(app, text="Live Status Log:", font=("Arial", 12)).pack()

scrollbar = Scrollbar(app)
scrollbar.pack(side=RIGHT, fill=Y)

status_box = Text(app, wrap='word', height=15, width=80, yscrollcommand=scrollbar.set)
status_box.pack(padx=10, pady=5, expand=True, fill=BOTH)
scrollbar.config(command=status_box.yview)

try:
    app.mainloop()
except Exception as e:
    print(f"Error in main loop: {e}")
    # Try to show error in a message box if possible
    try:
        messagebox.showerror("Error", f"Application error: {e}")
    except:
        print(f"Could not show error dialog: {e}")

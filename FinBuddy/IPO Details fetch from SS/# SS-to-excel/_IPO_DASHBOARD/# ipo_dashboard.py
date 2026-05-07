import os
import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import threading
from datetime import datetime

# Folder where scripts are saved
SCRIPTS_DIR = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\_IPO_DASHBOARD\scripts"

APPS = {
    "AngelOne": "angelone.py",
    "Groww": "groww.py",
    "Narada": "narada.py",
    "Upstox": "upstocks.py",
    "📂 Merge All Excel Files": "merge_excels.py",
    "💎 Beautify IPO Excel": "excel_design.py"
}

RUN_ALL_ORDER = [
    "angelone.py",
    "groww.py",
    "narada.py",
    "upstocks.py",
    "merge_excels.py",
    "excel_design.py"
]

# Logging
LOG_FILE = os.path.join(SCRIPTS_DIR, "process_log.txt")

def log(text):
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{timestamp} {text}\n")

def run_script(script_name, spinner_label):
    full_path = os.path.join(SCRIPTS_DIR, script_name)
    if not os.path.exists(full_path):
        messagebox.showerror("Error", f"Script not found:\n{full_path}")
        return

    stop_flag = {'stop': False}
    animate_spinner(spinner_label, stop_flag)

    def task():
        subprocess.call(["python", full_path], shell=True)
        stop_flag['stop'] = True
        print('\a')

    threading.Thread(target=task).start()

def run_all_scripts(spinner_label):
    stop_flag = {'stop': False}
    animate_spinner(spinner_label, stop_flag)

    def task():
        status_box.delete(0, tk.END)
        log("=== NEW RUN STARTED ===")
        total = len(RUN_ALL_ORDER)
        for idx, script in enumerate(RUN_ALL_ORDER, 1):
            script_name = os.path.basename(script)
            display_name = script_name.replace(".py", "").replace("_", " ").title()
            full_path = os.path.join(SCRIPTS_DIR, script)

            if os.path.exists(full_path):
                status_box.insert(tk.END, f"▶ Running: {display_name}")
                status_box.itemconfig(tk.END, {'fg': 'blue'})
                root.update_idletasks()

                returncode = subprocess.call(["python", full_path], shell=True)

                if returncode == 0:
                    status_box.insert(tk.END, f"✅ Completed: {display_name}")
                    status_box.itemconfig(tk.END, {'fg': 'green'})
                    log(f"✅ {display_name} completed")
                else:
                    status_box.insert(tk.END, f"⚠️ Failed: {display_name} (Retrying...)")
                    status_box.itemconfig(tk.END, {'fg': 'orange'})
                    root.update_idletasks()

                    returncode_retry = subprocess.call(["python", full_path], shell=True)
                    if returncode_retry == 0:
                        status_box.insert(tk.END, f"✅ Completed after retry: {display_name}")
                        status_box.itemconfig(tk.END, {'fg': 'green'})
                        log(f"✅ {display_name} completed after retry")
                    else:
                        status_box.insert(tk.END, f"❌ Failed Again: {display_name}")
                        status_box.itemconfig(tk.END, {'fg': 'red'})
                        log(f"❌ {display_name} failed twice")

            else:
                status_box.insert(tk.END, f"❌ Script Missing: {display_name}")
                status_box.itemconfig(tk.END, {'fg': 'red'})
                log(f"❌ {display_name} not found")

            percent = int((idx / total) * 100)
            progress_label.config(text=f"Progress: {percent}%")
            root.update_idletasks()

        stop_flag['stop'] = True
        print('\a')
        log("=== RUN COMPLETED ===")

    threading.Thread(target=task).start()

def animate_spinner(label, stop_flag):
    frames = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    i = 0
    def update():
        nonlocal i
        if not stop_flag['stop']:
            label.config(text=f"Processing {frames[i % len(frames)]}", fg="#e67e22")
            i += 1
            label.after(150, update)
        else:
            label.config(text="✅ Process Complete", fg="#27ae60")
    update()

# GUI Setup
root = tk.Tk()
root.title("💼 FinBuddy IPO Dashboard")
root.geometry("600x800")
root.configure(bg="#f8f9fa")
root.resizable(False, False)

# Main container
main_frame = tk.Frame(root, bg="#f8f9fa", padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

# Header
header_frame = tk.Frame(main_frame, bg="#f8f9fa")
header_frame.pack(fill="x", pady=(0, 20))

title_label = tk.Label(
    header_frame,
    text="💼 FinBuddy IPO Dashboard",
    font=("Segoe UI", 20, "bold"),
    bg="#f8f9fa",
    fg="#2c3e50"
)
title_label.pack()

subtitle_label = tk.Label(
    header_frame,
    text="Automated IPO Data Collection & Processing",
    font=("Segoe UI", 11),
    bg="#f8f9fa",
    fg="#7f8c8d"
)
subtitle_label.pack(pady=(5, 0))

# Status indicators
status_frame = tk.Frame(main_frame, bg="#f8f9fa")
status_frame.pack(fill="x", pady=(0, 15))

spinner_label = tk.Label(
    status_frame,
    text="Ready to process",
    font=("Segoe UI", 10),
    fg="#27ae60",
    bg="#f8f9fa"
)
spinner_label.pack()

progress_label = tk.Label(
    status_frame,
    text="Progress: 0%",
    font=("Segoe UI", 9),
    bg="#f8f9fa",
    fg="#95a5a6"
)
progress_label.pack(pady=(2, 0))

# Buttons container
buttons_frame = tk.Frame(main_frame, bg="#f8f9fa")
buttons_frame.pack(fill="x", pady=(0, 20))

# Platform buttons
platform_label = tk.Label(
    buttons_frame,
    text="📱 Trading Platforms",
    font=("Segoe UI", 12, "bold"),
    bg="#f8f9fa",
    fg="#2c3e50"
)
platform_label.pack(anchor="w", pady=(0, 10))

for app, script in list(APPS.items())[:4]:  # First 4 are platforms
    btn = tk.Button(
        buttons_frame,
        text=f"▶  {app}",
        font=("Segoe UI", 11),
        width=45,
        height=2,
        bg="#3498db",
        fg="#ffffff",
        activebackground="#2980b9",
        activeforeground="#ffffff",
        relief="flat",
        bd=0,
        cursor="hand2",
        command=lambda s=script: run_script(s, spinner_label)
    )
    btn.pack(pady=4, padx=5)

# Utility buttons
utility_label = tk.Label(
    buttons_frame,
    text="🛠️ Utilities",
    font=("Segoe UI", 12, "bold"),
    bg="#f8f9fa",
    fg="#2c3e50"
)
utility_label.pack(anchor="w", pady=(15, 10))

for app, script in list(APPS.items())[4:]:  # Last 2 are utilities
    btn = tk.Button(
        buttons_frame,
        text=f"{app}",
        font=("Segoe UI", 11),
        width=45,
        height=2,
        bg="#16a085",
        fg="#ffffff",
        activebackground="#138d75",
        activeforeground="#ffffff",
        relief="flat",
        bd=0,
        cursor="hand2",
        command=lambda s=script: run_script(s, spinner_label)
    )
    btn.pack(pady=4, padx=5)

# RUN ALL Button
run_all_btn = tk.Button(
    buttons_frame,
    text="🚀 RUN ALL PROCESSES",
    font=("Segoe UI", 12, "bold"),
    width=45,
    height=3,
    bg="#e74c3c",
    fg="#ffffff",
    activebackground="#c0392b",
    activeforeground="#ffffff",
    relief="flat",
    bd=0,
    cursor="hand2",
    command=lambda: run_all_scripts(spinner_label)
)
run_all_btn.pack(pady=(20, 0), padx=5)

# Status section
status_section = tk.Frame(main_frame, bg="#f8f9fa")
status_section.pack(fill="both", expand=True)

status_title = tk.Label(
    status_section,
    text="📊 Process Status",
    font=("Segoe UI", 12, "bold"),
    bg="#f8f9fa",
    fg="#2c3e50"
)
status_title.pack(anchor="w", pady=(0, 10))

# Status log with scrollbar
log_frame = tk.Frame(status_section, bg="#f8f9fa")
log_frame.pack(fill="both", expand=True)

status_box = tk.Listbox(
    log_frame,
    width=70,
    height=10,
    font=("Consolas", 9),
    bg="#ffffff",
    fg="#2c3e50",
    selectbackground="#ecf0f1",
    relief="solid",
    bd=1
)
status_box.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(log_frame, orient="vertical", command=status_box.yview)
scrollbar.pack(side="right", fill="y")
status_box.config(yscrollcommand=scrollbar.set)

# Footer
footer_label = tk.Label(
    main_frame,
    text="💾 Logs automatically saved to 'process_log.txt'",
    font=("Segoe UI", 9),
    bg="#f8f9fa",
    fg="#95a5a6"
)
footer_label.pack(pady=(10, 0))

root.mainloop()

import os
import cv2
import easyocr
import pandas as pd
import re
import threading
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
import tkinter as tk

reader = easyocr.Reader(['en'])

# ✅ Fixed Paths
INPUT_DIR = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\#input\upstocks"
OUTPUT_FILE = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\#output\upstocks_output.xlsx"

def preprocess_image(img_path):
    img = cv2.imread(img_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    enhanced = cv2.convertScaleAbs(gray, alpha=1.5, beta=20)
    return enhanced

def extract_text(img_path):
    image = preprocess_image(img_path)
    results = reader.readtext(image, detail=0)
    return "\n".join(results)

# 🔁 UPSTOCKS App ID: any alphanumeric word of length 16 excluding @ or .
def extract_application_id(text):
    matches = re.findall(r'\b[a-zA-Z0-9]{16}\b', text)
    for match in matches:
        if '@' not in match and '.' not in match:
            return match
    return "NOT_FOUND"

def extract_upi_id(text):
    match = re.search(r'\b[\w\.-]+@[\w]+\b', text)
    return match.group() if match else "NOT_FOUND"

def write_excel_highlight(data, file_path):
    df = pd.DataFrame(data)
    df.to_excel(file_path, index=False)

    wb = load_workbook(file_path)
    ws = wb.active

    red_fill = PatternFill(start_color="FFCCCC", end_color="FFCCCC", fill_type="solid")
    red_font = Font(color="FF0000", bold=True)

    for row in ws.iter_rows(min_row=2):
        for cell in row:
            if cell.value == "NOT_FOUND":
                cell.fill = red_fill
                cell.font = red_font

    wb.save(file_path)

def process_and_export_fixed(spinner_label):
    stop_flag = {'stop': False}
    progress = {'current': 0, 'total': 1}

    def animate():
        frames = ['|', '/', '-', '\\']
        i = 0
        def update():
            nonlocal i
            if not stop_flag['stop']:
                percent = int((progress['current'] / progress['total']) * 100)
                spinner_label.config(text=f"Processing... {frames[i % len(frames)]} {percent}%")
                i += 1
                spinner_label.after(200, update)
            else:
                spinner_label.config(text="✅ Processing Complete")
        update()

    animate()

    def task():
        image_extensions = (".jpg", ".jpeg", ".png")
        file_paths = [os.path.join(INPUT_DIR, f) for f in os.listdir(INPUT_DIR) if f.lower().endswith(image_extensions)]

        progress['total'] = len(file_paths)
        records = []

        for idx, path in enumerate(file_paths):
            name = os.path.splitext(os.path.basename(path))[0]
            text = extract_text(path)
            app_id = extract_application_id(text)
            upi_id = extract_upi_id(text)
            records.append({"NAME": name, "APPLICATION_ID": app_id, "UPI_ID": upi_id})
            progress['current'] = idx + 1

        write_excel_highlight(records, OUTPUT_FILE)
        stop_flag['stop'] = True
        print('\a')  # 🔔 System bell

    threading.Thread(target=task).start()

# GUI Setup
root = tk.Tk()
root.title("UPSTOX OCR - Auto Run")
root.geometry("400x250")

title = tk.Label(root, text="📥 UPSTOX OCR Extractor", font=("Arial", 16, "bold"))
title.pack(pady=20)

spinner_label = tk.Label(root, text="", font=("Arial", 12), fg="green")
spinner_label.pack(pady=5)

note = tk.Label(root, text="Auto-run | Live % | Excel Highlight | No Prompt", font=("Arial", 10, "italic"), fg="gray")
note.pack(pady=5)

# Auto start on launch
root.after(500, lambda: process_and_export_fixed(spinner_label))

root.mainloop()

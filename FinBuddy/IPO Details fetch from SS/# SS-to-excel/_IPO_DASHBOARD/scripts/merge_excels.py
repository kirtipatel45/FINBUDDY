import pandas as pd
import os
import tkinter as tk
from tkinter import messagebox
import threading

# ✅ Auto paths
INPUT_DIR = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\#output"
OUTPUT_FILE = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\_excel_design\IPO_Details.xlsx"

def merge_excels(spinner_label, root):
    stop_flag = {'stop': False}
    animate_spinner(spinner_label, stop_flag)

    def task():
        all_data = []
        files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".xlsx")]

        if not files:
            stop_flag['stop'] = True
            messagebox.showwarning("No Files", f"No Excel files found in:\n{INPUT_DIR}")
            return

        for file in files:
            try:
                full_path = os.path.join(INPUT_DIR, file)
                df = pd.read_excel(full_path)
                df["SOURCE"] = os.path.splitext(file)[0]
                all_data.append(df)
            except Exception as e:
                print(f"❌ Error reading {file}: {e}")

        if not all_data:
            stop_flag['stop'] = True
            messagebox.showerror("Error", "No valid Excel files to merge.")
            return

        final_df = pd.concat(all_data, ignore_index=True)
        final_df.to_excel(OUTPUT_FILE, index=False)

        stop_flag['stop'] = True
        print('\a')  # 🔔 Bell ring
        messagebox.showinfo("Done", f"✅ Merged {len(files)} file(s)\nSaved to:\n{OUTPUT_FILE}")

    threading.Thread(target=task).start()

def animate_spinner(label, stop_flag):
    frames = ['|', '/', '-', '\\']
    i = 0
    def update():
        nonlocal i
        if not stop_flag['stop']:
            label.config(text=f"Merging... {frames[i % len(frames)]}")
            i += 1
            label.after(200, update)
        else:
            label.config(text="✅ Merge Complete")
    update()

# ✅ GUI
def setup_gui():
    root = tk.Tk()
    root.title("📑 Merge IPO Excel Files")
    root.geometry("400x250")
    root.configure(bg="#f7fcff")

    title = tk.Label(root, text="📊 IPO Excel Merger", font=("Arial", 16, "bold"), bg="#f7fcff")
    title.pack(pady=20)

    spinner_label = tk.Label(root, text="", font=("Arial", 12), fg="blue", bg="#f7fcff")
    spinner_label.pack(pady=10)

    btn = tk.Button(root, text="🔁 Merge Now", font=("Arial", 13), bg="#d0f0ff", width=20, height=2,
                    command=lambda: merge_excels(spinner_label, root))
    btn.pack(pady=10)

    note = tk.Label(root, text="Auto merge from #output folder", font=("Arial", 9, "italic"), bg="#f7fcff", fg="gray")
    note.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    setup_gui()

import pandas as pd
import os
from tkinter import filedialog, Tk, messagebox

def merge_excels():
    root = Tk()
    root.withdraw()

    file_paths = filedialog.askopenfilenames(
        title="Select Excel Files to Merge",
        filetypes=[("Excel Files", "*.xlsx")]
    )

    if not file_paths:
        messagebox.showwarning("No Files", "No Excel files selected.")
        return

    all_data = []

    for file_path in file_paths:
        try:
            df = pd.read_excel(file_path)
            df["SOURCE"] = os.path.splitext(os.path.basename(file_path))[0]
            all_data.append(df)
        except Exception as e:
            print(f"❌ Error reading {file_path}: {e}")

    if not all_data:
        messagebox.showerror("Error", "No valid Excel files to merge.")
        return

    final_df = pd.concat(all_data, ignore_index=True)

    save_path = filedialog.asksaveasfilename(
        title="Save Merged Excel As",
        defaultextension=".xlsx",
        filetypes=[("Excel Files", "*.xlsx")]
    )

    if not save_path:
        return

    final_df.to_excel(save_path, index=False)
    messagebox.showinfo("Done", f"✅ Merged {len(file_paths)} files\nSaved as:\n{save_path}")

if __name__ == "__main__":
    merge_excels()

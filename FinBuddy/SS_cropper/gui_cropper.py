import cv2
import os
import platform
import tkinter as tk
from tkinter import filedialog, messagebox
import numpy as np

def match_and_crop(image, template, threshold=0.8):
    try:
        img_gray_orig = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        temp_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
        h, w = temp_gray.shape

        for scale in [0.9, 1.0, 1.1, 1.2]:
            resized = cv2.resize(img_gray_orig, (0, 0), fx=scale, fy=scale)
            if resized.shape[0] < h or resized.shape[1] < w:
                continue

            result = cv2.matchTemplate(resized, temp_gray, cv2.TM_CCOEFF_NORMED)
            _, max_val, _, max_loc = cv2.minMaxLoc(result)

            if max_val >= threshold:
                top_left = max_loc
                x1 = int(top_left[0] / scale)
                y1 = int(top_left[1] / scale)
                x2 = int((top_left[0] + w) / scale)
                y2 = int((top_left[1] + h) / scale)
                return image[y1:y2, x1:x2]
    except:
        pass
    return None

def match_with_multiple_refs(image, refs, threshold=0.8):
    for ref in refs:
        cropped = match_and_crop(image, ref, threshold)
        if cropped is not None:
            return cropped
    return None

def play_done_sound():
    try:
        if platform.system() == "Windows":
            import winsound
            winsound.Beep(1000, 300)
        else:
            print('\a')  # Fallback beep for Linux/macOS
    except:
        pass

class CropperApp:
    def __init__(self, master):
        self.master = master
        self.master.title("IPO Screenshot Auto Cropper")
        self.master.geometry("420x360")

        self.light_template_paths = []
        self.dark_template_paths = []
        self.light_images = []
        self.dark_images = []

        tk.Label(master, text="📋 IPO Auto Cropper", font=("Helvetica", 16)).pack(pady=10)

        tk.Button(master, text="🔆 Load Light Template(s)", command=self.load_light_templates).pack(pady=2)
        tk.Button(master, text="🌙 Load Dark Template(s)", command=self.load_dark_templates).pack(pady=2)

        tk.Button(master, text="📁 Select Light Image(s)", command=self.load_light_images).pack(pady=6)
        tk.Button(master, text="📁 Select Dark Image(s)", command=self.load_dark_images).pack(pady=2)

        tk.Button(master, text="✂️ Crop & Save", command=self.crop_images).pack(pady=15)

        self.status_label = tk.Label(master, text="", fg="green")
        self.status_label.pack()

    def load_light_templates(self):
        self.light_template_paths = list(filedialog.askopenfilenames(
            title="Select Light Templates", filetypes=[("Image Files", "*.png *.jpg *.jpeg")]))
        self.status_label.config(text=f"✅ Loaded {len(self.light_template_paths)} light template(s)")

    def load_dark_templates(self):
        self.dark_template_paths = list(filedialog.askopenfilenames(
            title="Select Dark Templates", filetypes=[("Image Files", "*.png *.jpg *.jpeg")]))
        self.status_label.config(text=f"✅ Loaded {len(self.dark_template_paths)} dark template(s)")

    def load_light_images(self):
        self.light_images = list(filedialog.askopenfilenames(
            title="Select Light Screenshots", filetypes=[("Image Files", "*.png *.jpg *.jpeg")]))
        self.status_label.config(text=f"✅ Loaded {len(self.light_images)} light image(s)")

    def load_dark_images(self):
        self.dark_images = list(filedialog.askopenfilenames(
            title="Select Dark Screenshots", filetypes=[("Image Files", "*.png *.jpg *.jpeg")]))
        self.status_label.config(text=f"✅ Loaded {len(self.dark_images)} dark image(s)")

    def crop_images(self):
        output_dir = filedialog.askdirectory(title="Select Output Folder to Save Cropped Images")
        if not output_dir:
            messagebox.showwarning("No Folder", "Please select a folder to save cropped images.")
            return

        light_refs = [cv2.imread(p) for p in self.light_template_paths]
        dark_refs = [cv2.imread(p) for p in self.dark_template_paths]

        total_done = 0
        missed = []

        # Light image processing
        for path in self.light_images:
            img = cv2.imread(path)
            cropped = match_with_multiple_refs(img, light_refs)
            name = os.path.basename(path)
            if cropped is not None:
                cv2.imwrite(os.path.join(output_dir, name), cropped)
                total_done += 1
            else:
                missed.append(name)

        # Dark image processing
        for path in self.dark_images:
            img = cv2.imread(path)
            cropped = match_with_multiple_refs(img, dark_refs)
            name = os.path.basename(path)
            if cropped is not None:
                cv2.imwrite(os.path.join(output_dir, name), cropped)
                total_done += 1
            else:
                missed.append(name)

        # Save missed file list
        if missed:
            missed_file_path = os.path.join(output_dir, "missed_files.txt")
            with open(missed_file_path, "w") as f:
                f.write("\n".join(missed))

        msg = f"✅ Cropped {total_done} image(s)\n"
        if missed:
            msg += f"⚠️ {len(missed)} image(s) skipped\nSaved in: {output_dir}"
        else:
            msg += f"All images processed successfully!\nSaved in: {output_dir}"

        self.status_label.config(text=msg)
        messagebox.showinfo("Done", msg)
        play_done_sound()

if __name__ == "__main__":
    root = tk.Tk()
    app = CropperApp(root)
    root.mainloop()

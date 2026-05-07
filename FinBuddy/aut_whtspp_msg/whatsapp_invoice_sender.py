import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import pywhatkit as pwk
import os
from datetime import datetime
import time

class WhatsAppInvoiceSender:
    def __init__(self, root):
        self.root = root
        self.root.title("WhatsApp Invoice Sender")
        self.root.geometry("600x500")
        
        self.invoice_path = ""
        self.excel_path = ""
        
        self.setup_ui()
    
    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Invoice folder selection
        ttk.Label(main_frame, text="Select Invoice Folder:", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        invoice_frame = ttk.Frame(main_frame)
        invoice_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        
        self.invoice_path_var = tk.StringVar()
        ttk.Entry(invoice_frame, textvariable=self.invoice_path_var, width=50, state="readonly").grid(row=0, column=0, padx=(0, 10))
        ttk.Button(invoice_frame, text="Browse", command=self.select_invoice_folder).grid(row=0, column=1)
        
        # Excel file selection
        ttk.Label(main_frame, text="Select Client Excel File:", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        
        excel_frame = ttk.Frame(main_frame)
        excel_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 15))
        
        self.excel_path_var = tk.StringVar()
        ttk.Entry(excel_frame, textvariable=self.excel_path_var, width=50, state="readonly").grid(row=0, column=0, padx=(0, 10))
        ttk.Button(excel_frame, text="Browse", command=self.select_excel_file).grid(row=0, column=1)
        
        # Message template
        ttk.Label(main_frame, text="Message Template:", font=("Arial", 12, "bold")).grid(row=4, column=0, sticky=tk.W, pady=(0, 5))
        
        self.message_text = tk.Text(main_frame, height=8, width=60)
        self.message_text.grid(row=5, column=0, columnspan=2, pady=(0, 15))
        self.message_text.insert("1.0", "Dear {name},\n\nThank you for your purchase! Please find your invoice attached.\n\nBest regards,\nFinBuddy Team")
        
        # Preview button
        ttk.Button(main_frame, text="Preview Data", command=self.preview_data).grid(row=6, column=0, pady=10, padx=(0, 10))
        
        # Send button
        ttk.Button(main_frame, text="Send Messages", command=self.send_messages, style="Accent.TButton").grid(row=6, column=1, pady=10)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready to send messages...")
        ttk.Label(main_frame, textvariable=self.status_var, foreground="blue").grid(row=7, column=0, columnspan=2, pady=10)
    
    def select_invoice_folder(self):
        folder = filedialog.askdirectory(title="Select Invoice Folder")
        if folder:
            self.invoice_path = folder
            self.invoice_path_var.set(folder)
    
    def select_excel_file(self):
        file = filedialog.askopenfilename(
            title="Select Client Excel File",
            filetypes=[("Excel files", "*.xlsx *.xls")]
        )
        if file:
            self.excel_path = file
            self.excel_path_var.set(file)
    
    def preview_data(self):
        if not self.excel_path:
            messagebox.showerror("Error", "Please select Excel file first!")
            return
        
        try:
            df = pd.read_excel(self.excel_path)
            preview_window = tk.Toplevel(self.root)
            preview_window.title("Data Preview")
            preview_window.geometry("500x300")
            
            # Create treeview for data display
            tree = ttk.Treeview(preview_window)
            tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Configure columns
            tree["columns"] = list(df.columns)
            tree["show"] = "headings"
            
            for col in df.columns:
                tree.heading(col, text=col)
                tree.column(col, width=100)
            
            # Insert data
            for index, row in df.iterrows():
                tree.insert("", "end", values=list(row))
                
        except Exception as e:
            messagebox.showerror("Error", f"Error reading Excel file: {str(e)}")
    
    def send_messages(self):
        if not self.invoice_path or not self.excel_path:
            messagebox.showerror("Error", "Please select both invoice folder and Excel file!")
            return
        
        message_template = self.message_text.get("1.0", tk.END).strip()
        if not message_template:
            messagebox.showerror("Error", "Please enter a message template!")
            return
        
        try:
            df = pd.read_excel(self.excel_path)
            
            # Check required columns
            required_cols = ['name', 'phone', 'invoice_id']
            missing_cols = [col for col in required_cols if col not in df.columns]
            if missing_cols:
                messagebox.showerror("Error", f"Missing columns in Excel: {', '.join(missing_cols)}")
                return
            
            total_clients = len(df)
            success_count = 0
            
            for index, row in df.iterrows():
                try:
                    name = row['name']
                    phone = str(row['phone'])
                    invoice_id = str(row['invoice_id'])
                    
                    # Format phone number
                    if not phone.startswith('+'):
                        phone = '+91' + phone.replace(' ', '').replace('-', '')
                    
                    # Prepare message
                    message = message_template.format(name=name)
                    
                    # Find invoice file
                    invoice_file = None
                    for ext in ['.jpg', '.jpeg', '.png', '.pdf']:
                        potential_file = os.path.join(self.invoice_path, f"{invoice_id}{ext}")
                        if os.path.exists(potential_file):
                            invoice_file = potential_file
                            break
                    
                    # Update status
                    self.status_var.set(f"Sending to {name} ({index + 1}/{total_clients})...")
                    self.root.update()
                    
                    # Calculate send time
                    now = datetime.now()
                    hour = now.hour
                    minute = now.minute + 2  # Send after 2 minutes
                    
                    if minute >= 60:
                        hour += 1
                        minute -= 60
                    
                    # Send message with or without image
                    if invoice_file:
                        pwk.sendwhats_image(phone, invoice_file, message, hour, minute)
                    else:
                        pwk.sendwhatmsg(phone, message, hour, minute)
                    
                    success_count += 1
                    
                    # Wait between messages
                    time.sleep(15)
                    
                except Exception as e:
                    print(f"Error sending to {name}: {str(e)}")
                    continue
            
            self.status_var.set(f"Completed! Sent {success_count}/{total_clients} messages successfully.")
            messagebox.showinfo("Success", f"Messages sent successfully to {success_count} clients!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error processing: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WhatsAppInvoiceSender(root)
    root.mainloop()
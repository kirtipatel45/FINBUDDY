from fpdf import FPDF
import pandas as pd
import os
import qrcode
from datetime import datetime
from PIL import Image

# Config
LOGO_PATH = "logo.png"
OUTPUT_DIR = "invoices"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# GST Rates
CGST_RATE = 9
SGST_RATE = 9

# Load client data
df = pd.read_excel("clients.xlsx")

class InvoicePDF(FPDF):
    def header(self):
        if os.path.exists(LOGO_PATH):
            self.image(LOGO_PATH, 10, 8, 33)
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "TAX INVOICE", border=0, ln=1, align="C")

    def footer(self):
        self.set_y(-30)
        self.set_font("Arial", "", 10)
        self.cell(0, 10, "Signature: ______________________", ln=True, align="R")
        self.cell(0, 10, "This is a system-generated invoice.", ln=True, align="C")

def generate_qr(invoice_id):
    qr = qrcode.make(invoice_id)
    qr_path = f"temp_qr_{invoice_id}.png"
    qr.save(qr_path)
    return qr_path

for _, row in df.iterrows():
    name = row['Name']
    order_id = row['OrderID']
    amount = float(row['Amount'])
    gstin = row.get('GSTIN', 'N/A')

    pdf = InvoicePDF()
    pdf.add_page()
    pdf.set_font("Arial", "", 12)

    # Invoice details
    date_str = datetime.now().strftime("%d-%m-%Y")
    pdf.cell(100, 10, f"Invoice No: {order_id}", ln=0)
    pdf.cell(0, 10, f"Date: {date_str}", ln=1)
    pdf.cell(100, 10, f"Billed To: {name}", ln=0)
    pdf.cell(0, 10, f"GSTIN: {gstin}", ln=1)
    pdf.ln(5)

    # Item table
    pdf.set_fill_color(220, 220, 220)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(80, 10, "Description", 1, 0, "C", fill=True)
    pdf.cell(30, 10, "Qty", 1, 0, "C", fill=True)
    pdf.cell(40, 10, "Rate", 1, 0, "C", fill=True)
    pdf.cell(40, 10, "Amount", 1, 1, "C", fill=True)

    # Item row
    pdf.set_font("Arial", "", 12)
    pdf.cell(80, 10, "Purchase of Services", 1)
    pdf.cell(30, 10, "1", 1)
    pdf.cell(40, 10, f"{amount:.2f}", 1)
    pdf.cell(40, 10, f"{amount:.2f}", 1, 1)

    # Taxes
    taxable = amount
    cgst = round(taxable * CGST_RATE / 100, 2)
    sgst = round(taxable * SGST_RATE / 100, 2)
    total = taxable + cgst + sgst

    pdf.cell(150, 10, "Taxable Value", 1)
    pdf.cell(40, 10, f"{taxable:.2f}", 1, 1)
    pdf.cell(150, 10, f"CGST @ {CGST_RATE}%", 1)
    pdf.cell(40, 10, f"{cgst:.2f}", 1, 1)
    pdf.cell(150, 10, f"SGST @ {SGST_RATE}%", 1)
    pdf.cell(40, 10, f"{sgst:.2f}", 1, 1)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(150, 10, "Total Invoice Amount", 1)
    pdf.cell(40, 10, f"{total:.2f}", 1, 1)

    # QR Code
    qr_path = generate_qr(order_id)
    pdf.image(qr_path, x=160, y=pdf.get_y() + 10, w=30)
    os.remove(qr_path)

    # Save PDF
    out_path = os.path.join(OUTPUT_DIR, f"{name}.pdf")
    pdf.output(out_path)

print(f"✅ GST invoices generated for {len(df)} clients in '{OUTPUT_DIR}/'")

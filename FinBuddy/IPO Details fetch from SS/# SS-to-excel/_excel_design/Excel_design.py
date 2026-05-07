import pandas as pd
import os
from tkinter import Tk, filedialog, messagebox

def beautify_excel(input_path, output_path):
    df = pd.read_excel(input_path)

    # Clean blank rows/columns
    df.dropna(how='all', inplace=True)
    df.dropna(axis=1, how='all', inplace=True)

    writer = pd.ExcelWriter(output_path, engine='xlsxwriter')
    df.to_excel(writer, index=False, sheet_name='IPO_Details')

    workbook = writer.book
    worksheet = writer.sheets['IPO_Details']

    # Add Excel table
    (max_row, max_col) = df.shape
    worksheet.add_table(0, 0, max_row, max_col - 1, {
        'name': 'IPO_Table',
        'columns': [{'header': col} for col in df.columns],
        'style': 'Table Style Medium 4'
    })

    # Formatting
    header_format = workbook.add_format({
        'bold': True,
        'text_wrap': True,
        'align': 'center',
        'valign': 'vcenter',
        'fg_color': '#4F81BD',
        'font_color': 'white',
        'border': 1
    })

    cell_format = workbook.add_format({
        'align': 'center',
        'valign': 'vcenter',
        'border': 1
    })

    for col_num, col in enumerate(df.columns):
        col_width = max(df[col].astype(str).map(len).max(), len(col)) + 5
        worksheet.set_column(col_num, col_num, col_width, cell_format)
        worksheet.write(0, col_num, col, header_format)

    worksheet.freeze_panes(1, 0)
    writer.close()
    messagebox.showinfo("✅ Success", f"Styled Excel saved at:\n{output_path}")

# Fixed paths
default_input_path = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\_excel_design\IPO_Details.xlsx"
output_path = r"C:\Users\15ind\OneDrive\Desktop\CLG prj\CLG Projects\3. FinBuddy\project\app\IPO Details fetch from SS\# SS-to-excel\IPO_Detail.xlsx"

def get_input_excel():
    if os.path.exists(default_input_path):
        return default_input_path
    else:
        # Open file dialog if default not found
        root = Tk()
        root.withdraw()
        file_path = filedialog.askopenfilename(
            title="📄 Select IPO Excel File",
            filetypes=[("Excel Files", "*.xlsx *.xls")]
        )
        if not file_path:
            messagebox.showerror("❌ Cancelled", "No file selected.")
            return None
        return file_path

# Main
if __name__ == "__main__":
    input_file = get_input_excel()
    if input_file:
        beautify_excel(input_file, output_path)

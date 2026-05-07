import pandas as pd

# Sample data structure for clients.xlsx
sample_data = {
    'name': ['Rahul Sharma', 'Priya Singh', 'Amit Kumar', 'Sneha Patel', 'Vikash Gupta'],
    'phone': ['9876543210', '8765432109', '7654321098', '6543210987', '5432109876'],
    'invoice_id': ['1', '2', '3', '4', '5']
}

# Create DataFrame and save to Excel
df = pd.DataFrame(sample_data)
df.to_excel('sample_clients.xlsx', index=False)

print("Sample Excel file created with columns:")
print("- name: Client name")
print("- phone: WhatsApp number (without +91)")
print("- invoice_id: Matches with invoice file name (1.jpg, 2.jpg, etc.)")
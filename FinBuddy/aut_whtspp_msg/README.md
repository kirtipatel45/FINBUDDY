# WhatsApp Invoice Sender

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. WhatsApp Web Setup
- Open WhatsApp Web in your browser (web.whatsapp.com)
- Scan QR code with your phone
- Keep the browser tab open during message sending

### 3. Excel File Format
Your `clients.xlsx` should have these columns:
- `name`: Client name
- `phone`: WhatsApp number (without +91)
- `invoice_id`: Invoice file name (matches with image files)

Example:
| name | phone | invoice_id |
|------|-------|------------|
| Rahul Sharma | 9876543210 | 1 |
| Priya Singh | 8765432109 | 2 |

### 4. Invoice Files
- Keep invoice images in a folder (invoices/)
- Name files as: 1.jpg, 2.jpg, 3.jpg, etc.
- Supported formats: .jpg, .jpeg, .png, .pdf

## Usage

1. Run the application:
```bash
python whatsapp_invoice_sender.py
```

2. Select invoice folder path
3. Select clients Excel file
4. Edit message template (use {name} for client name)
5. Click "Preview Data" to check your Excel file
6. Click "Send Messages" to start sending

## Important Notes

- Messages are sent with 2-minute delay and 15-second intervals
- Keep WhatsApp Web open during the process
- Don't close the application while sending
- Check your phone for WhatsApp Web connection

## Message Template Variables
- `{name}`: Will be replaced with client name from Excel

## Troubleshooting

1. **WhatsApp Web not connected**: Check browser and phone connection
2. **File not found**: Ensure invoice files match invoice_id in Excel
3. **Phone number format**: Use 10-digit numbers without +91
4. **Excel errors**: Check column names are exactly: name, phone, invoice_id
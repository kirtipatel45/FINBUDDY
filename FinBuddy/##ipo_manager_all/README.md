# IPO Manager Dashboard

A comprehensive IPO management system with database storage and Excel export functionality.

## Features

### IPO Management
- **Upcoming IPOs**: Track upcoming IPO launches
- **Live IPOs**: Monitor currently open IPOs
- **Closed IPOs**: View historical IPO data
- **API Integration**: Fetch IPO data from external APIs
- **Manual Entry**: Add IPOs manually
- **Status Tracking**: Automatic status updates based on dates

### Client Management
- **Add/Edit/Delete Clients**: Complete client management
- **Required Fields**: Name, PAN Number (mandatory)
- **Optional Fields**: Bank details, UPI ID, Demat account number
- **Client Bank Integration**: Auto-fetch bank details for applications

### Bank Management
- **My Banks**: Manage your personal bank accounts
- **Client Banks**: View client bank information
- **UPI Integration**: Store and manage UPI IDs
- **Account Management**: Add/edit/remove bank accounts

### IPO Applications
- **Select IPO**: Choose from live IPOs
- **Client Selection**: Pick client for application
- **Bank Selection**: Choose between client bank or your bank
- **UPI Management**: Auto-fill or manual UPI entry
- **Lot Management**: Specify quantity and amount
- **Status Tracking**: Monitor application status

### Reports & Export
- **Excel Export**: Export all data types to Excel
- **Complete Reports**: Multi-sheet Excel reports
- **Statistics Dashboard**: View key metrics
- **Filter Options**: Filter data by various criteria

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python main.py
```

## Usage

1. **Start with Client Management**: Add your clients with PAN numbers
2. **Add Bank Details**: Set up your banks and client bank information
3. **Fetch/Add IPOs**: Use API or manual entry to add IPO information
4. **Apply for IPOs**: Select IPO, client, and bank details to apply
5. **Export Data**: Generate Excel reports for record keeping

## Database

The application uses SQLite database with the following tables:
- `ipos`: IPO information and status
- `clients`: Client details and bank information
- `my_banks`: Your personal bank accounts
- `ipo_applications`: IPO application records

## File Structure

```
ipo_manager_all/
├── main.py              # Main application GUI
├── database.py          # Database operations
├── ipo_api.py          # API integration (mock implementation)
├── excel_export.py     # Excel export functionality
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Features in Detail

### Navigation Tabs
- **IPO Management**: View and manage IPO data
- **Clients**: Manage client information
- **Banks**: Handle bank account details
- **Apply IPO**: Submit IPO applications
- **Reports & Export**: Generate reports and export data

### Data Persistence
- All data is stored in SQLite database
- Automatic database initialization
- Data remains persistent between sessions

### Export Options
- Individual data exports (Clients, IPOs, Applications)
- Complete multi-sheet Excel reports
- Timestamped file names
- Customizable export locations

## Notes

- PAN number is mandatory for all clients
- IPO status automatically updates based on open/close dates
- UPI IDs can be auto-filled from client data
- All exports include timestamps for version control
- Database file (`ipo_manager.db`) is created automatically

## Future Enhancements

- Real IPO API integration
- Email notifications for IPO status changes
- Advanced filtering and search options
- Backup and restore functionality
- Multi-user support
# Money Manager Dashboard

A comprehensive personal finance management system to track your money across different categories and accounts.

## Features

### 📚 Khatabook
- Track loans to friends with dynamic categories (General, Roomies, Night Out, Food, Travel, Other)
- Record both money lent and borrowed
- View transaction history and balances

### 🏦 Bank Accounts
- Manage multiple bank accounts (up to 5)
- Support for Savings, Current, FD, and RD accounts
- Track total bank balance

### 📈 Demat Account
- Track stock portfolio
- Monitor current stock prices and total value
- Calculate portfolio performance

### 💰 SIP Investments
- Manage Systematic Investment Plans
- Track monthly investments and current values
- Monitor gains/losses

### 🤝 IPO Investments (Friends Account)
- Track IPO applications through friends' accounts
- Monitor status (Applied, Allotted, Not Allotted, Invested, Sold)
- Manage investment amounts

### ⚖️ Debts & Credits
- Track personal debts and credits
- Set due dates for payments
- Monitor net debt/credit position

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and go to `http://localhost:5000`

## Usage

1. **Dashboard**: View your complete financial overview with total net worth
2. **Add Data**: Use individual sections to add transactions, accounts, and investments
3. **Track Progress**: Monitor your financial health across all categories
4. **Manage Records**: View detailed transaction history and account balances

## Database

The application uses SQLite database (`money_manager.db`) which will be created automatically when you first run the app.

## Security Note

Remember to:
- Keep your database file secure
- Use strong passwords if deploying to production
- Regularly backup your data
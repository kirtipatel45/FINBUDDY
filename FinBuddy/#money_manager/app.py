from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import sqlite3
from datetime import datetime
import os
import pandas as pd
from io import BytesIO

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

import os
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'money_manager.db')

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Khatabook table (loans to friends)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS khatabook (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            friend_name TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            transaction_type TEXT NOT NULL,
            date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            description TEXT
        )
    ''')
    
    # Bank accounts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bank_accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            bank_name TEXT NOT NULL,
            account_type TEXT NOT NULL,
            balance REAL NOT NULL,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Demat account table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS demat_account (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            current_price REAL NOT NULL,
            total_value REAL NOT NULL,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # SIP table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sip_investments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fund_name TEXT NOT NULL,
            monthly_amount REAL NOT NULL,
            current_value REAL NOT NULL,
            start_date DATE NOT NULL,
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Friends account for IPO
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS friends_ipo (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            friend_name TEXT NOT NULL,
            ipo_name TEXT NOT NULL,
            amount REAL NOT NULL,
            status TEXT NOT NULL,
            date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Debts and Credits table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS debts_credits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            due_date DATE,
            status TEXT DEFAULT 'pending',
            date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db_connection():
    try:
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

@app.route('/')
def dashboard():
    conn = get_db_connection()
    
    # Get summary data
    khatabook_total = conn.execute('SELECT SUM(CASE WHEN transaction_type="lent" THEN amount ELSE -amount END) as total FROM khatabook').fetchone()['total'] or 0
    bank_total = conn.execute('SELECT SUM(balance) as total FROM bank_accounts').fetchone()['total'] or 0
    demat_total = conn.execute('SELECT SUM(total_value) as total FROM demat_account').fetchone()['total'] or 0
    sip_total = conn.execute('SELECT SUM(current_value) as total FROM sip_investments').fetchone()['total'] or 0
    ipo_total = conn.execute('SELECT SUM(amount) as total FROM friends_ipo WHERE status="invested"').fetchone()['total'] or 0
    debt_total = conn.execute('SELECT SUM(CASE WHEN type="debt" THEN -amount ELSE amount END) as total FROM debts_credits WHERE status="pending"').fetchone()['total'] or 0
    
    conn.close()
    
    summary = {
        'khatabook': khatabook_total,
        'banks': bank_total,
        'demat': demat_total,
        'sip': sip_total,
        'ipo': ipo_total,
        'debt_credit': debt_total,
        'total': khatabook_total + bank_total + demat_total + sip_total + ipo_total + debt_total
    }
    
    return render_template('dashboard.html', summary=summary)

@app.route('/khatabook')
def khatabook():
    conn = get_db_connection()
    transactions = conn.execute('SELECT * FROM khatabook ORDER BY date_created DESC').fetchall()
    conn.close()
    return render_template('khatabook.html', transactions=transactions)

@app.route('/add_khatabook', methods=['POST'])
def add_khatabook():
    friend_name = request.form['friend_name']
    amount = float(request.form['amount'])
    category = request.form['category']
    transaction_type = request.form['transaction_type']
    description = request.form['description']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO khatabook (friend_name, amount, category, transaction_type, description) VALUES (?, ?, ?, ?, ?)',
                 (friend_name, amount, category, transaction_type, description))
    conn.commit()
    conn.close()
    
    flash('Transaction added successfully!')
    return redirect(url_for('khatabook'))

@app.route('/edit_khatabook/<int:id>', methods=['GET', 'POST'])
def edit_khatabook(id):
    conn = get_db_connection()
    if request.method == 'POST':
        conn.execute('UPDATE khatabook SET friend_name=?, amount=?, category=?, transaction_type=?, description=? WHERE id=?',
                     (request.form['friend_name'], float(request.form['amount']), request.form['category'], 
                      request.form['transaction_type'], request.form['description'], id))
        conn.commit()
        conn.close()
        flash('Transaction updated successfully!')
        return redirect(url_for('khatabook'))
    
    transaction = conn.execute('SELECT * FROM khatabook WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit_khatabook.html', transaction=transaction)

@app.route('/delete_khatabook/<int:id>')
def delete_khatabook(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM khatabook WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Transaction deleted successfully!')
    return redirect(url_for('khatabook'))

@app.route('/banks')
def banks():
    conn = get_db_connection()
    accounts = conn.execute('SELECT * FROM bank_accounts ORDER BY bank_name').fetchall()
    conn.close()
    return render_template('banks.html', accounts=accounts)

@app.route('/add_bank', methods=['POST'])
def add_bank():
    bank_name = request.form['bank_name']
    account_type = request.form['account_type']
    balance = float(request.form['balance'])
    
    conn = get_db_connection()
    conn.execute('INSERT INTO bank_accounts (bank_name, account_type, balance) VALUES (?, ?, ?)',
                 (bank_name, account_type, balance))
    conn.commit()
    conn.close()
    
    flash('Bank account added successfully!')
    return redirect(url_for('banks'))

@app.route('/edit_bank/<int:id>', methods=['GET', 'POST'])
def edit_bank(id):
    conn = get_db_connection()
    if request.method == 'POST':
        conn.execute('UPDATE bank_accounts SET bank_name=?, account_type=?, balance=? WHERE id=?',
                     (request.form['bank_name'], request.form['account_type'], float(request.form['balance']), id))
        conn.commit()
        conn.close()
        flash('Bank account updated successfully!')
        return redirect(url_for('banks'))
    
    account = conn.execute('SELECT * FROM bank_accounts WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit_bank.html', account=account)

@app.route('/delete_bank/<int:id>')
def delete_bank(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM bank_accounts WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Bank account deleted successfully!')
    return redirect(url_for('banks'))

@app.route('/demat')
def demat():
    conn = get_db_connection()
    stocks = conn.execute('SELECT * FROM demat_account ORDER BY stock_name').fetchall()
    conn.close()
    return render_template('demat.html', stocks=stocks)

@app.route('/add_stock', methods=['POST'])
def add_stock():
    stock_name = request.form['stock_name']
    quantity = int(request.form['quantity'])
    current_price = float(request.form['current_price'])
    total_value = quantity * current_price
    
    conn = get_db_connection()
    conn.execute('INSERT INTO demat_account (stock_name, quantity, current_price, total_value) VALUES (?, ?, ?, ?)',
                 (stock_name, quantity, current_price, total_value))
    conn.commit()
    conn.close()
    
    flash('Stock added successfully!')
    return redirect(url_for('demat'))

@app.route('/edit_stock/<int:id>', methods=['GET', 'POST'])
def edit_stock(id):
    conn = get_db_connection()
    if request.method == 'POST':
        quantity = int(request.form['quantity'])
        current_price = float(request.form['current_price'])
        total_value = quantity * current_price
        conn.execute('UPDATE demat_account SET stock_name=?, quantity=?, current_price=?, total_value=? WHERE id=?',
                     (request.form['stock_name'], quantity, current_price, total_value, id))
        conn.commit()
        conn.close()
        flash('Stock updated successfully!')
        return redirect(url_for('demat'))
    
    stock = conn.execute('SELECT * FROM demat_account WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit_stock.html', stock=stock)

@app.route('/delete_stock/<int:id>')
def delete_stock(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM demat_account WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Stock deleted successfully!')
    return redirect(url_for('demat'))

@app.route('/sip')
def sip():
    conn = get_db_connection()
    sips = conn.execute('SELECT * FROM sip_investments ORDER BY fund_name').fetchall()
    conn.close()
    return render_template('sip.html', sips=sips)

@app.route('/add_sip', methods=['POST'])
def add_sip():
    fund_name = request.form['fund_name']
    monthly_amount = float(request.form['monthly_amount'])
    current_value = float(request.form['current_value'])
    start_date = request.form['start_date']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO sip_investments (fund_name, monthly_amount, current_value, start_date) VALUES (?, ?, ?, ?)',
                 (fund_name, monthly_amount, current_value, start_date))
    conn.commit()
    conn.close()
    
    flash('SIP added successfully!')
    return redirect(url_for('sip'))

@app.route('/edit_sip/<int:id>', methods=['GET', 'POST'])
def edit_sip(id):
    conn = get_db_connection()
    if request.method == 'POST':
        conn.execute('UPDATE sip_investments SET fund_name=?, monthly_amount=?, current_value=?, start_date=? WHERE id=?',
                     (request.form['fund_name'], float(request.form['monthly_amount']), 
                      float(request.form['current_value']), request.form['start_date'], id))
        conn.commit()
        conn.close()
        flash('SIP updated successfully!')
        return redirect(url_for('sip'))
    
    sip = conn.execute('SELECT * FROM sip_investments WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit_sip.html', sip=sip)

@app.route('/delete_sip/<int:id>')
def delete_sip(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM sip_investments WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('SIP deleted successfully!')
    return redirect(url_for('sip'))

@app.route('/ipo')
def ipo():
    conn = get_db_connection()
    ipos = conn.execute('SELECT * FROM friends_ipo ORDER BY date_created DESC').fetchall()
    conn.close()
    return render_template('ipo.html', ipos=ipos)

@app.route('/add_ipo', methods=['POST'])
def add_ipo():
    friend_name = request.form['friend_name']
    ipo_name = request.form['ipo_name']
    amount = float(request.form['amount'])
    status = request.form['status']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO friends_ipo (friend_name, ipo_name, amount, status) VALUES (?, ?, ?, ?)',
                 (friend_name, ipo_name, amount, status))
    conn.commit()
    conn.close()
    
    flash('IPO record added successfully!')
    return redirect(url_for('ipo'))

@app.route('/edit_ipo/<int:id>', methods=['GET', 'POST'])
def edit_ipo(id):
    conn = get_db_connection()
    if request.method == 'POST':
        conn.execute('UPDATE friends_ipo SET friend_name=?, ipo_name=?, amount=?, status=? WHERE id=?',
                     (request.form['friend_name'], request.form['ipo_name'], 
                      float(request.form['amount']), request.form['status'], id))
        conn.commit()
        conn.close()
        flash('IPO record updated successfully!')
        return redirect(url_for('ipo'))
    
    ipo = conn.execute('SELECT * FROM friends_ipo WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit_ipo.html', ipo=ipo)

@app.route('/delete_ipo/<int:id>')
def delete_ipo(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM friends_ipo WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('IPO record deleted successfully!')
    return redirect(url_for('ipo'))

@app.route('/debts')
def debts():
    conn = get_db_connection()
    debts = conn.execute('SELECT * FROM debts_credits ORDER BY date_created DESC').fetchall()
    conn.close()
    return render_template('debts.html', debts=debts)

@app.route('/add_debt', methods=['POST'])
def add_debt():
    debt_type = request.form['type']
    description = request.form['description']
    amount = float(request.form['amount'])
    due_date = request.form['due_date'] if request.form['due_date'] else None
    
    conn = get_db_connection()
    conn.execute('INSERT INTO debts_credits (type, description, amount, due_date) VALUES (?, ?, ?, ?)',
                 (debt_type, description, amount, due_date))
    conn.commit()
    conn.close()
    
    flash('Debt/Credit added successfully!')
    return redirect(url_for('debts'))

@app.route('/edit_debt/<int:id>', methods=['GET', 'POST'])
def edit_debt(id):
    conn = get_db_connection()
    if request.method == 'POST':
        due_date = request.form['due_date'] if request.form['due_date'] else None
        conn.execute('UPDATE debts_credits SET type=?, description=?, amount=?, due_date=? WHERE id=?',
                     (request.form['type'], request.form['description'], 
                      float(request.form['amount']), due_date, id))
        conn.commit()
        conn.close()
        flash('Debt/Credit updated successfully!')
        return redirect(url_for('debts'))
    
    debt = conn.execute('SELECT * FROM debts_credits WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit_debt.html', debt=debt)

@app.route('/delete_debt/<int:id>')
def delete_debt(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM debts_credits WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Debt/Credit deleted successfully!')
    return redirect(url_for('debts'))

@app.route('/export_excel')
def export_excel():
    conn = get_db_connection()
    
    # Create Excel writer object
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        
        # Khatabook data
        khatabook_data = conn.execute('SELECT * FROM khatabook ORDER BY date_created DESC').fetchall()
        if khatabook_data:
            df_khatabook = pd.DataFrame([dict(row) for row in khatabook_data])
            df_khatabook.to_excel(writer, sheet_name='Khatabook', index=False)
        
        # Bank accounts data
        bank_data = conn.execute('SELECT * FROM bank_accounts ORDER BY last_updated DESC').fetchall()
        if bank_data:
            df_banks = pd.DataFrame([dict(row) for row in bank_data])
            df_banks.to_excel(writer, sheet_name='Bank_Accounts', index=False)
        
        # Demat account data
        demat_data = conn.execute('SELECT * FROM demat_account ORDER BY last_updated DESC').fetchall()
        if demat_data:
            df_demat = pd.DataFrame([dict(row) for row in demat_data])
            df_demat.to_excel(writer, sheet_name='Demat_Account', index=False)
        
        # SIP investments data
        sip_data = conn.execute('SELECT * FROM sip_investments ORDER BY last_updated DESC').fetchall()
        if sip_data:
            df_sip = pd.DataFrame([dict(row) for row in sip_data])
            df_sip.to_excel(writer, sheet_name='SIP_Investments', index=False)
        
        # IPO data
        ipo_data = conn.execute('SELECT * FROM friends_ipo ORDER BY date_created DESC').fetchall()
        if ipo_data:
            df_ipo = pd.DataFrame([dict(row) for row in ipo_data])
            df_ipo.to_excel(writer, sheet_name='IPO_Investments', index=False)
        
        # Debts and Credits data
        debt_data = conn.execute('SELECT * FROM debts_credits ORDER BY date_created DESC').fetchall()
        if debt_data:
            df_debts = pd.DataFrame([dict(row) for row in debt_data])
            df_debts.to_excel(writer, sheet_name='Debts_Credits', index=False)
        
        # Summary sheet
        summary_data = {
            'Category': ['Khatabook', 'Bank Accounts', 'Demat Account', 'SIP Investments', 'IPO Investments', 'Debts/Credits'],
            'Total_Value': [
                conn.execute('SELECT SUM(CASE WHEN transaction_type="lent" THEN amount ELSE -amount END) FROM khatabook').fetchone()[0] or 0,
                conn.execute('SELECT SUM(balance) FROM bank_accounts').fetchone()[0] or 0,
                conn.execute('SELECT SUM(total_value) FROM demat_account').fetchone()[0] or 0,
                conn.execute('SELECT SUM(current_value) FROM sip_investments').fetchone()[0] or 0,
                conn.execute('SELECT SUM(amount) FROM friends_ipo WHERE status="invested"').fetchone()[0] or 0,
                conn.execute('SELECT SUM(CASE WHEN type="debt" THEN -amount ELSE amount END) FROM debts_credits WHERE status="pending"').fetchone()[0] or 0
            ]
        }
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Summary', index=False)
    
    conn.close()
    output.seek(0)
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'money_manager_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    )

if __name__ == '__main__':
    print(f"Database path: {DATABASE}")
    print(f"Database exists: {os.path.exists(DATABASE)}")
    init_db()
    app.run(debug=True, port=5001)
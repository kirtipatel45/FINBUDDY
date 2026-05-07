import sqlite3
import os
from datetime import datetime
from path_manager import path_manager

class Database:
    def __init__(self, db_name="ipo_manager.db"):
        # Get the absolute path for the database
        self.db_name = path_manager.get_database_path(db_name)
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # IPOs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ipos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                company TEXT NOT NULL,
                price_range TEXT,
                lot_size INTEGER,
                open_date DATE,
                close_date DATE,
                status TEXT DEFAULT 'upcoming',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Clients table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS clients (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                pan_no TEXT NOT NULL UNIQUE,
                bank_name TEXT,
                acc_no TEXT,
                upi_id TEXT,
                demat_acc_no TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # My Banks table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS my_banks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                bank_name TEXT NOT NULL,
                acc_no TEXT NOT NULL,
                upi_id TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # IPO Applications table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ipo_applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ipo_id INTEGER,
                client_id INTEGER,
                bank_type TEXT,
                bank_id INTEGER,
                upi_id TEXT,
                lot_quantity INTEGER,
                amount REAL,
                status TEXT DEFAULT 'applied',
                application_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (ipo_id) REFERENCES ipos (id),
                FOREIGN KEY (client_id) REFERENCES clients (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    # IPO methods
    def add_ipo(self, name, company, price_range, lot_size, open_date, close_date, status='upcoming'):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO ipos (name, company, price_range, lot_size, open_date, close_date, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (name, company, price_range, lot_size, open_date, close_date, status))
        conn.commit()
        conn.close()
    
    def get_ipos(self, status=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        if status:
            cursor.execute('SELECT * FROM ipos WHERE status = ? ORDER BY open_date DESC', (status,))
        else:
            cursor.execute('SELECT * FROM ipos ORDER BY open_date DESC')
        result = cursor.fetchall()
        conn.close()
        return result
    
    def update_ipo_status(self, ipo_id, status):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('UPDATE ipos SET status = ? WHERE id = ?', (status, ipo_id))
        conn.commit()
        conn.close()
    
    # Client methods
    def add_client(self, name, pan_no, bank_name='', acc_no='', upi_id='', demat_acc_no=''):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO clients (name, pan_no, bank_name, acc_no, upi_id, demat_acc_no)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, pan_no, bank_name, acc_no, upi_id, demat_acc_no))
        conn.commit()
        conn.close()
    
    def get_clients(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM clients ORDER BY name')
        result = cursor.fetchall()
        conn.close()
        return result
    
    def update_client(self, client_id, name, pan_no, bank_name, acc_no, upi_id, demat_acc_no):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE clients SET name=?, pan_no=?, bank_name=?, acc_no=?, upi_id=?, demat_acc_no=?
            WHERE id=?
        ''', (name, pan_no, bank_name, acc_no, upi_id, demat_acc_no, client_id))
        conn.commit()
        conn.close()
    
    def delete_client(self, client_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM clients WHERE id=?', (client_id,))
        conn.commit()
        conn.close()
    
    # My Bank methods
    def add_my_bank(self, bank_name, acc_no, upi_id=''):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO my_banks (bank_name, acc_no, upi_id)
            VALUES (?, ?, ?)
        ''', (bank_name, acc_no, upi_id))
        conn.commit()
        conn.close()
    
    def get_my_banks(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM my_banks ORDER BY bank_name')
        result = cursor.fetchall()
        conn.close()
        return result
    
    def update_my_bank(self, bank_id, bank_name, acc_no, upi_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE my_banks SET bank_name=?, acc_no=?, upi_id=? WHERE id=?
        ''', (bank_name, acc_no, upi_id, bank_id))
        conn.commit()
        conn.close()
    
    def delete_my_bank(self, bank_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM my_banks WHERE id=?', (bank_id,))
        conn.commit()
        conn.close()
    
    # IPO Application methods
    def add_application(self, ipo_id, client_id, bank_type, bank_id, upi_id, lot_quantity, amount):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO ipo_applications (ipo_id, client_id, bank_type, bank_id, upi_id, lot_quantity, amount)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (ipo_id, client_id, bank_type, bank_id, upi_id, lot_quantity, amount))
        conn.commit()
        conn.close()
    
    def get_applications(self, status=None):
        conn = self.get_connection()
        cursor = conn.cursor()
        query = '''
            SELECT a.*, i.name as ipo_name, c.name as client_name, i.status as ipo_status
            FROM ipo_applications a
            JOIN ipos i ON a.ipo_id = i.id
            JOIN clients c ON a.client_id = c.id
        '''
        if status:
            query += ' WHERE a.status = ?'
            cursor.execute(query + ' ORDER BY a.application_date DESC', (status,))
        else:
            cursor.execute(query + ' ORDER BY a.application_date DESC')
        result = cursor.fetchall()
        conn.close()
        return result
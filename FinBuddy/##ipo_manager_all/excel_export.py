import pandas as pd
from datetime import datetime
import os
from tkinter import filedialog, messagebox
from path_manager import path_manager


class ExcelExporter:
    def __init__(self, database):
        self.db = database
        self.export_folder = path_manager.get_exports_dir()
    
    def get_export_path(self, filename):
        return os.path.join(self.export_folder, filename)
    
    def export_clients(self, filename=None):
        """Export clients data to Excel"""
        if not filename:
            filename = f"clients_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        clients = self.db.get_clients()
        if not clients:
            return False, "No clients data to export"
        
        columns = ['ID', 'Name', 'PAN No', 'Bank Name', 'Account No', 'UPI ID', 'Demat Acc No', 'Created At']
        df = pd.DataFrame(clients, columns=columns)
        
        try:
            filepath = self.get_export_path(filename)
            df.to_excel(filepath, index=False, sheet_name='Clients')
            return True, f"Clients exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_ipos(self, filename=None, status=None):
        """Export IPOs data to Excel"""
        if not filename:
            status_suffix = f"_{status}" if status else "_all"
            filename = f"ipos_export{status_suffix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        ipos = self.db.get_ipos(status)
        if not ipos:
            return False, "No IPOs data to export"
        
        columns = ['ID', 'Name', 'Company', 'Price Range', 'Lot Size', 'Open Date', 'Close Date', 'Status', 'Created At']
        df = pd.DataFrame(ipos, columns=columns)
        
        try:
            filepath = self.get_export_path(filename)
            df.to_excel(filepath, index=False, sheet_name='IPOs')
            return True, f"IPOs exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_specific_ipo_applications(self, ipo_id, ipo_name, filename=None):
        """Export applications for a specific IPO"""
        if not filename:
            safe_name = path_manager.get_safe_filename(ipo_name)
            filename = f"ipo_applications_{safe_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        # Get applications for specific IPO
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, i.name as ipo_name, c.name as client_name, i.status as ipo_status
            FROM ipo_applications a
            JOIN ipos i ON a.ipo_id = i.id
            JOIN clients c ON a.client_id = c.id
            WHERE a.ipo_id = ?
            ORDER BY a.application_date DESC
        ''', (ipo_id,))
        applications = cursor.fetchall()
        conn.close()
        
        if not applications:
            return False, f"No applications found for {ipo_name}"
        
        columns = ['ID', 'IPO ID', 'Client ID', 'Bank Type', 'Bank ID', 'UPI ID', 'Lot Quantity', 
                  'Amount', 'Status', 'Application Date', 'IPO Name', 'Client Name', 'IPO Status']
        df = pd.DataFrame(applications, columns=columns)
        
        try:
            filepath = self.get_export_path(filename)
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Applications', index=False)
                
                # Add summary sheet
                summary_data = {
                    'IPO Name': [ipo_name],
                    'Total Applications': [len(applications)],
                    'Total Amount': [sum([app[7] for app in applications if app[7]])],
                    'Export Date': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')]
                }
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            return True, f"Applications for {ipo_name} exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_applications(self, filename=None):
        """Export IPO applications to Excel"""
        if not filename:
            filename = f"applications_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        applications = self.db.get_applications()
        if not applications:
            return False, "No applications data to export"
        
        columns = ['ID', 'IPO ID', 'Client ID', 'Bank Type', 'Bank ID', 'UPI ID', 'Lot Quantity', 
                  'Amount', 'Status', 'Application Date', 'IPO Name', 'Client Name', 'IPO Status']
        df = pd.DataFrame(applications, columns=columns)
        
        try:
            filepath = self.get_export_path(filename)
            df.to_excel(filepath, index=False, sheet_name='Applications')
            return True, f"Applications exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_my_banks(self, filename=None):
        """Export my banks data to Excel"""
        if not filename:
            filename = f"my_banks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        banks = self.db.get_my_banks()
        if not banks:
            return False, "No banks data to export"
        
        columns = ['ID', 'Bank Name', 'Account No', 'UPI ID', 'Created At']
        df = pd.DataFrame(banks, columns=columns)
        
        try:
            filepath = self.get_export_path(filename)
            df.to_excel(filepath, index=False, sheet_name='My Banks')
            return True, f"My banks exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_complete_report(self, filename=None):
        """Export complete report with all data in multiple sheets"""
        if not filename:
            filename = f"complete_ipo_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        
        try:
            filepath = self.get_export_path(filename)
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                # Export IPOs
                ipos = self.db.get_ipos()
                if ipos:
                    ipo_columns = ['ID', 'Name', 'Company', 'Price Range', 'Lot Size', 'Open Date', 'Close Date', 'Status', 'Created At']
                    df_ipos = pd.DataFrame(ipos, columns=ipo_columns)
                    df_ipos.to_excel(writer, sheet_name='IPOs', index=False)
                
                # Export Clients
                clients = self.db.get_clients()
                if clients:
                    client_columns = ['ID', 'Name', 'PAN No', 'Bank Name', 'Account No', 'UPI ID', 'Demat Acc No', 'Created At']
                    df_clients = pd.DataFrame(clients, columns=client_columns)
                    df_clients.to_excel(writer, sheet_name='Clients', index=False)
                
                # Export Applications
                applications = self.db.get_applications()
                if applications:
                    app_columns = ['ID', 'IPO ID', 'Client ID', 'Bank Type', 'Bank ID', 'UPI ID', 'Lot Quantity', 
                                  'Amount', 'Status', 'Application Date', 'IPO Name', 'Client Name', 'IPO Status']
                    df_apps = pd.DataFrame(applications, columns=app_columns)
                    df_apps.to_excel(writer, sheet_name='Applications', index=False)
                
                # Export My Banks
                banks = self.db.get_my_banks()
                if banks:
                    bank_columns = ['ID', 'Bank Name', 'Account No', 'UPI ID', 'Created At']
                    df_banks = pd.DataFrame(banks, columns=bank_columns)
                    df_banks.to_excel(writer, sheet_name='My Banks', index=False)
            
            return True, f"Complete report exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
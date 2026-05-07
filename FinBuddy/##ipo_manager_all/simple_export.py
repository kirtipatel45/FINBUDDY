import csv
import os
from datetime import datetime
from path_manager import path_manager

class SimpleExporter:
    def __init__(self, database):
        self.db = database
        self.export_folder = path_manager.get_exports_dir()
    
    def get_export_path(self, filename):
        return os.path.join(self.export_folder, filename)
    
    def export_clients(self, filename=None):
        if not filename:
            filename = f"clients_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        clients = self.db.get_clients()
        if not clients:
            return False, "No clients data to export"
        
        try:
            filepath = self.get_export_path(filename)
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['ID', 'Name', 'PAN No', 'Bank Name', 'Account No', 'UPI ID', 'Demat Acc No', 'Created At'])
                writer.writerows(clients)
            
            return True, f"Clients exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_ipos(self, filename=None, status=None):
        if not filename:
            status_suffix = f"_{status}" if status else "_all"
            filename = f"ipos_export{status_suffix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        ipos = self.db.get_ipos(status)
        if not ipos:
            return False, "No IPOs data to export"
        
        try:
            filepath = self.get_export_path(filename)
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['ID', 'Name', 'Company', 'Price Range', 'Lot Size', 'Open Date', 'Close Date', 'Status', 'Created At'])
                writer.writerows(ipos)
            
            return True, f"IPOs exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_applications(self, filename=None):
        if not filename:
            filename = f"applications_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        applications = self.db.get_applications()
        if not applications:
            return False, "No applications data to export"
        
        try:
            filepath = self.get_export_path(filename)
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['ID', 'IPO ID', 'Client ID', 'Bank Type', 'Bank ID', 'UPI ID', 'Lot Quantity', 
                               'Amount', 'Status', 'Application Date', 'IPO Name', 'Client Name', 'IPO Status'])
                writer.writerows(applications)
            
            return True, f"Applications exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_my_banks(self, filename=None):
        if not filename:
            filename = f"my_banks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        banks = self.db.get_my_banks()
        if not banks:
            return False, "No banks data to export"
        
        try:
            filepath = self.get_export_path(filename)
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['ID', 'Bank Name', 'Account No', 'UPI ID', 'Created At'])
                writer.writerows(banks)
            
            return True, f"My banks exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_specific_ipo_applications(self, ipo_id, ipo_name, filename=None):
        if not filename:
            safe_name = path_manager.get_safe_filename(ipo_name)
            filename = f"ipo_applications_{safe_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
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
        
        try:
            filepath = self.get_export_path(filename)
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['ID', 'IPO ID', 'Client ID', 'Bank Type', 'Bank ID', 'UPI ID', 'Lot Quantity', 
                               'Amount', 'Status', 'Application Date', 'IPO Name', 'Client Name', 'IPO Status'])
                writer.writerows(applications)
            
            return True, f"Applications for {ipo_name} exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
    
    def export_complete_report(self, filename=None):
        if not filename:
            filename = f"complete_ipo_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        try:
            filepath = self.get_export_path(filename)
            
            # Create a comprehensive report in CSV format
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                
                # Write summary
                writer.writerow(['IPO MANAGER COMPLETE REPORT'])
                writer.writerow(['Generated on:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')])
                writer.writerow([])
                
                # IPOs section
                writer.writerow(['=== IPOs ==='])
                writer.writerow(['ID', 'Name', 'Company', 'Price Range', 'Lot Size', 'Open Date', 'Close Date', 'Status'])
                ipos = self.db.get_ipos()
                for ipo in ipos:
                    writer.writerow(ipo)
                
                writer.writerow([])
                
                # Clients section
                writer.writerow(['=== CLIENTS ==='])
                writer.writerow(['ID', 'Name', 'PAN No', 'Bank Name', 'Account No', 'UPI ID', 'Demat Acc No'])
                clients = self.db.get_clients()
                for client in clients:
                    writer.writerow(client)
                
                writer.writerow([])
                
                # Applications section
                writer.writerow(['=== APPLICATIONS ==='])
                writer.writerow(['ID', 'IPO ID', 'Client ID', 'Bank Type', 'UPI ID', 'Lot Quantity', 'Amount', 'Status', 'Date', 'IPO Name', 'Client Name'])
                applications = self.db.get_applications()
                for app in applications:
                    writer.writerow(app)
                
                writer.writerow([])
                
                # Banks section
                writer.writerow(['=== MY BANKS ==='])
                writer.writerow(['ID', 'Bank Name', 'Account No', 'UPI ID'])
                banks = self.db.get_my_banks()
                for bank in banks:
                    writer.writerow(bank)
            
            return True, f"Complete report exported to {filepath}"
        except Exception as e:
            return False, f"Export failed: {str(e)}"
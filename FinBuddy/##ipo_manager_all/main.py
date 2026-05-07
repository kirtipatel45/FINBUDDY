import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, date
from database import Database
from ipo_api import IPOApi
from excel_export import ExcelExporter
from path_manager import path_manager
import os

class IPOManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💼 IPO Manager Pro Dashboard")
        self.root.geometry("1500x950")
        self.root.configure(bg='#f5f6fa')
        self.root.state('zoomed')  # Maximize window
        
        # Configure modern styling
        self.setup_styles()
        
        # Initialize database and API
        self.db = Database()
        self.api = IPOApi()
        self.exporter = ExcelExporter(self.db)
        
        # Create header
        self.create_header()
        
        # Create main interface
        self.create_widgets()
        self.refresh_all_data()
    
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Header.TFrame', background='#2c3e50')
        style.configure('Header.TLabel', background='#2c3e50', foreground='white', font=('Segoe UI', 18, 'bold'))
        style.configure('Subtitle.TLabel', background='#2c3e50', foreground='#ecf0f1', font=('Segoe UI', 11))
        
        # Enhanced button styles
        style.configure('Action.TButton', font=('Segoe UI', 9, 'bold'), padding=(12, 8))
        style.configure('Success.TButton', background='#27ae60', foreground='white', font=('Segoe UI', 9, 'bold'))
        style.configure('Danger.TButton', background='#e74c3c', foreground='white', font=('Segoe UI', 9, 'bold'))
        style.configure('Primary.TButton', background='#3498db', foreground='white', font=('Segoe UI', 9, 'bold'))
        style.configure('Warning.TButton', background='#f39c12', foreground='white', font=('Segoe UI', 9, 'bold'))
        
        # Notebook styling
        style.configure('TNotebook', background='#ecf0f1', borderwidth=0)
        style.configure('TNotebook.Tab', padding=[25, 12], font=('Segoe UI', 11, 'bold'))
        
        # Treeview styling
        style.configure('Treeview', background='white', foreground='#2c3e50', font=('Segoe UI', 9))
        style.configure('Treeview.Heading', background='#34495e', foreground='white', font=('Segoe UI', 10, 'bold'))
        
        # LabelFrame styling
        style.configure('TLabelframe', background='#f5f6fa')
        style.configure('TLabelframe.Label', background='#f5f6fa', font=('Segoe UI', 11, 'bold'))
    
    def create_header(self):
        header_frame = ttk.Frame(self.root, style='Header.TFrame')
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Title and subtitle
        title_frame = ttk.Frame(header_frame, style='Header.TFrame')
        title_frame.pack(fill=tk.X, padx=25, pady=20)
        
        ttk.Label(title_frame, text="💼 IPO Manager Pro Dashboard", style='Header.TLabel').pack(side=tk.LEFT)
        ttk.Label(title_frame, text="Advanced IPO Application Tracking & Management System", style='Subtitle.TLabel').pack(side=tk.LEFT, padx=(25, 0))
        
        # Quick stats frame
        stats_frame = ttk.Frame(header_frame, style='Header.TFrame')
        stats_frame.pack(fill=tk.X, padx=25, pady=(0, 20))
        
        self.quick_stats = ttk.Label(stats_frame, text="Loading statistics...", style='Subtitle.TLabel')
        self.quick_stats.pack(side=tk.LEFT)
        
        # Export folder info
        export_info = ttk.Label(stats_frame, text=f"📁 Exports: {self.exporter.export_folder}", style='Subtitle.TLabel')
        export_info.pack(side=tk.RIGHT)
    
    def create_widgets(self):
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=25, pady=(0, 25))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs with enhanced icons
        self.create_ipo_tab()
        self.create_clients_tab()
        self.create_banks_tab()
        self.create_apply_ipo_tab()
        self.create_reports_tab()
    
    def create_ipo_tab(self):
        # IPO Management Tab
        self.ipo_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.ipo_frame, text="📈 IPO Management")
        
        # Header section
        header_section = ttk.LabelFrame(self.ipo_frame, text="🔧 IPO Operations", padding=20)
        header_section.pack(fill=tk.X, padx=20, pady=15)
        
        # Action buttons with enhanced styling
        btn_frame = ttk.Frame(header_section)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(btn_frame, text="🔄 Fetch from API", command=self.fetch_ipos_from_api, style='Primary.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="➕ Add IPO", command=self.add_manual_ipo, style='Success.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="✏️ Edit IPO", command=self.edit_ipo, style='Warning.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="🗑️ Delete IPO", command=self.delete_ipo, style='Danger.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="📊 Export Specific", command=self.export_specific_ipo, style='Action.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="🔄 Refresh", command=self.refresh_ipos, style='Action.TButton').pack(side=tk.LEFT, padx=8)
        
        # Filter section
        filter_frame = ttk.Frame(header_section)
        filter_frame.pack(fill=tk.X, pady=(15, 0))
        
        ttk.Label(filter_frame, text="🔍 Filter by Status:", font=('Segoe UI', 11, 'bold')).pack(side=tk.LEFT, padx=(0, 15))
        self.ipo_status_filter = ttk.Combobox(filter_frame, values=['All', 'upcoming', 'live', 'closed'], width=15, font=('Segoe UI', 10))
        self.ipo_status_filter.set('All')
        self.ipo_status_filter.pack(side=tk.LEFT)
        self.ipo_status_filter.bind('<<ComboboxSelected>>', self.filter_ipos)
        
        # IPO count display
        self.ipo_count_label = ttk.Label(filter_frame, text="Total IPOs: 0", font=('Segoe UI', 11, 'bold'))
        self.ipo_count_label.pack(side=tk.RIGHT, padx=15)
        
        # Data section
        data_section = ttk.LabelFrame(self.ipo_frame, text="📊 IPO Database", padding=20)
        data_section.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # IPO Treeview with container
        tree_container = ttk.Frame(data_section)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        columns = ('ID', 'Name', 'Company', 'Price Range', 'Lot Size', 'Open Date', 'Close Date', 'Status')
        self.ipo_tree = ttk.Treeview(tree_container, columns=columns, show='headings', height=20)
        
        # Enhanced column configuration
        col_widths = {'ID': 60, 'Name': 220, 'Company': 200, 'Price Range': 120, 'Lot Size': 100, 'Open Date': 120, 'Close Date': 120, 'Status': 100}
        for col in columns:
            self.ipo_tree.heading(col, text=col)
            self.ipo_tree.column(col, width=col_widths.get(col, 120), anchor='center')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.ipo_tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_container, orient=tk.HORIZONTAL, command=self.ipo_tree.xview)
        self.ipo_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Pack treeview and scrollbars
        self.ipo_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_clients_tab(self):
        # Clients Tab
        self.clients_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.clients_frame, text="👥 Clients")
        
        # Header section
        header_section = ttk.LabelFrame(self.clients_frame, text="🔧 Client Management", padding=20)
        header_section.pack(fill=tk.X, padx=20, pady=15)
        
        # Action buttons
        btn_frame = ttk.Frame(header_section)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(btn_frame, text="➕ Add Client", command=self.add_client, style='Success.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="✏️ Edit Client", command=self.edit_client, style='Primary.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="🗑️ Delete Client", command=self.delete_client, style='Danger.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="📄 Export Excel", command=self.export_clients, style='Action.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="🔄 Refresh", command=self.refresh_clients, style='Action.TButton').pack(side=tk.LEFT, padx=8)
        
        # Client count display
        self.client_count_label = ttk.Label(header_section, text="Total Clients: 0", font=('Segoe UI', 11, 'bold'))
        self.client_count_label.pack(side=tk.RIGHT, padx=15)
        
        # Data section
        data_section = ttk.LabelFrame(self.clients_frame, text="👥 Client Database", padding=20)
        data_section.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Clients Treeview with container
        tree_container = ttk.Frame(data_section)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        columns = ('ID', 'Name', 'PAN No', 'Bank Name', 'Account No', 'UPI ID', 'Demat Acc No')
        self.clients_tree = ttk.Treeview(tree_container, columns=columns, show='headings', height=22)
        
        # Enhanced column configuration
        col_widths = {'ID': 60, 'Name': 180, 'PAN No': 140, 'Bank Name': 180, 'Account No': 180, 'UPI ID': 180, 'Demat Acc No': 180}
        for col in columns:
            self.clients_tree.heading(col, text=col)
            self.clients_tree.column(col, width=col_widths.get(col, 150), anchor='center')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.clients_tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_container, orient=tk.HORIZONTAL, command=self.clients_tree.xview)
        self.clients_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.clients_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_banks_tab(self):
        # Banks Tab
        self.banks_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.banks_frame, text="🏦 Banks")
        
        # Create sub-tabs for My Banks and Client Banks
        banks_notebook = ttk.Notebook(self.banks_frame)
        banks_notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # My Banks Tab
        my_banks_frame = ttk.Frame(banks_notebook)
        banks_notebook.add(my_banks_frame, text="💳 My Banks")
        
        # Header section for my banks
        my_banks_header = ttk.LabelFrame(my_banks_frame, text="🔧 My Bank Management", padding=20)
        my_banks_header.pack(fill=tk.X, padx=15, pady=15)
        
        btn_frame = ttk.Frame(my_banks_header)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(btn_frame, text="➕ Add Bank", command=self.add_my_bank, style='Success.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="✏️ Edit Bank", command=self.edit_my_bank, style='Primary.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="🗑️ Delete Bank", command=self.delete_my_bank, style='Danger.TButton').pack(side=tk.LEFT, padx=8)
        ttk.Button(btn_frame, text="📄 Export Excel", command=self.export_my_banks, style='Action.TButton').pack(side=tk.LEFT, padx=8)
        
        # My bank count display
        self.my_bank_count_label = ttk.Label(my_banks_header, text="Total Banks: 0", font=('Segoe UI', 11, 'bold'))
        self.my_bank_count_label.pack(side=tk.RIGHT, padx=15)
        
        # My Banks data section
        my_banks_data = ttk.LabelFrame(my_banks_frame, text="💳 My Bank Accounts", padding=20)
        my_banks_data.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        tree_container1 = ttk.Frame(my_banks_data)
        tree_container1.pack(fill=tk.BOTH, expand=True)
        
        columns = ('ID', 'Bank Name', 'Account No', 'UPI ID')
        self.my_banks_tree = ttk.Treeview(tree_container1, columns=columns, show='headings', height=18)
        
        col_widths = {'ID': 60, 'Bank Name': 250, 'Account No': 250, 'UPI ID': 250}
        for col in columns:
            self.my_banks_tree.heading(col, text=col)
            self.my_banks_tree.column(col, width=col_widths.get(col, 200), anchor='center')
        
        v_scrollbar1 = ttk.Scrollbar(tree_container1, orient=tk.VERTICAL, command=self.my_banks_tree.yview)
        self.my_banks_tree.configure(yscrollcommand=v_scrollbar1.set)
        
        self.my_banks_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar1.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Client Banks Tab
        client_banks_frame = ttk.Frame(banks_notebook)
        banks_notebook.add(client_banks_frame, text="👥 Client Banks")
        
        # Info section
        info_section = ttk.LabelFrame(client_banks_frame, text="ℹ️ Information", padding=20)
        info_section.pack(fill=tk.X, padx=15, pady=15)
        
        ttk.Label(info_section, text="📊 Client bank details are automatically synchronized from client information", 
                 font=('Segoe UI', 12), foreground='#7f8c8d').pack()
        
        # Client Banks data section
        client_banks_data = ttk.LabelFrame(client_banks_frame, text="👥 Client Bank Database", padding=20)
        client_banks_data.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        tree_container2 = ttk.Frame(client_banks_data)
        tree_container2.pack(fill=tk.BOTH, expand=True)
        
        columns = ('Client Name', 'PAN No', 'Bank Name', 'Account No', 'UPI ID')
        self.client_banks_tree = ttk.Treeview(tree_container2, columns=columns, show='headings', height=18)
        
        col_widths = {'Client Name': 180, 'PAN No': 140, 'Bank Name': 180, 'Account No': 180, 'UPI ID': 180}
        for col in columns:
            self.client_banks_tree.heading(col, text=col)
            self.client_banks_tree.column(col, width=col_widths.get(col, 150), anchor='center')
        
        v_scrollbar2 = ttk.Scrollbar(tree_container2, orient=tk.VERTICAL, command=self.client_banks_tree.yview)
        self.client_banks_tree.configure(yscrollcommand=v_scrollbar2.set)
        
        self.client_banks_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar2.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_apply_ipo_tab(self):
        # Apply IPO Tab
        self.apply_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.apply_frame, text="📝 Apply IPO")
        
        # Main container with two columns
        main_container = ttk.Frame(self.apply_frame)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left frame for application form
        left_section = ttk.LabelFrame(main_container, text="📝 IPO Application Form", padding=25)
        left_section.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        
        # Form fields with enhanced styling
        form_fields = [
            ("Select IPO:", "selected_ipo", ttk.Combobox, {'width': 40, 'state': 'readonly', 'font': ('Segoe UI', 10)}),
            ("Select Client:", "selected_client", ttk.Combobox, {'width': 40, 'state': 'readonly', 'font': ('Segoe UI', 10)}),
            ("Bank Type:", "bank_type", ttk.Combobox, {'values': ['Client Bank', 'My Bank'], 'width': 40, 'state': 'readonly', 'font': ('Segoe UI', 10)}),
            ("Select Bank:", "selected_bank", ttk.Combobox, {'width': 40, 'state': 'readonly', 'font': ('Segoe UI', 10)}),
            ("UPI ID:", "upi_entry", ttk.Entry, {'width': 40, 'font': ('Segoe UI', 10)}),
            ("Lot Quantity:", "lot_quantity", ttk.Entry, {'width': 40, 'font': ('Segoe UI', 10)}),
            ("Amount (₹):", "amount_entry", ttk.Entry, {'width': 40, 'font': ('Segoe UI', 10)})
        ]
        
        for label_text, attr_name, widget_class, kwargs in form_fields:
            # Label
            label_frame = ttk.Frame(left_section)
            label_frame.pack(fill=tk.X, pady=(15, 8))
            ttk.Label(label_frame, text=label_text, font=('Segoe UI', 12, 'bold')).pack(anchor=tk.W)
            
            # Widget
            widget = widget_class(left_section, **kwargs)
            widget.pack(pady=(0, 8))
            setattr(self, attr_name, widget)
        
        # Bind events
        self.selected_client.bind('<<ComboboxSelected>>', self.on_client_selected)
        self.bank_type.bind('<<ComboboxSelected>>', self.on_bank_type_selected)
        
        # Apply button with enhanced styling
        button_frame = ttk.Frame(left_section)
        button_frame.pack(fill=tk.X, pady=25)
        
        apply_btn = ttk.Button(button_frame, text="🚀 Apply for IPO", command=self.apply_for_ipo, style='Success.TButton')
        apply_btn.pack(fill=tk.X, pady=8)
        
        clear_btn = ttk.Button(button_frame, text="🔄 Clear Form", command=self.clear_apply_form, style='Action.TButton')
        clear_btn.pack(fill=tk.X, pady=8)
        
        # Right section for applications list
        right_section = ttk.LabelFrame(main_container, text="📈 Application History", padding=20)
        right_section.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Applications header
        app_header = ttk.Frame(right_section)
        app_header.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(app_header, text="📊 Recent Applications", font=('Segoe UI', 14, 'bold')).pack(side=tk.LEFT)
        self.app_count_label = ttk.Label(app_header, text="Total: 0", font=('Segoe UI', 11, 'bold'))
        self.app_count_label.pack(side=tk.RIGHT)
        
        # Applications Treeview with container
        tree_container = ttk.Frame(right_section)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        columns = ('ID', 'IPO Name', 'Client Name', 'Bank Type', 'UPI ID', 'Lots', 'Amount', 'Status', 'Date')
        self.applications_tree = ttk.Treeview(tree_container, columns=columns, show='headings', height=28)
        
        # Enhanced column configuration
        col_widths = {'ID': 50, 'IPO Name': 140, 'Client Name': 120, 'Bank Type': 100, 'UPI ID': 140, 'Lots': 60, 'Amount': 100, 'Status': 80, 'Date': 100}
        for col in columns:
            self.applications_tree.heading(col, text=col)
            self.applications_tree.column(col, width=col_widths.get(col, 100), anchor='center')
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.applications_tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_container, orient=tk.HORIZONTAL, command=self.applications_tree.xview)
        self.applications_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        self.applications_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_reports_tab(self):
        # Reports Tab
        self.reports_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.reports_frame, text="📄 Reports & Export")
        
        # Main container
        main_container = ttk.Frame(self.reports_frame)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Export section
        export_section = ttk.LabelFrame(main_container, text="📊 Data Export Options", padding=25)
        export_section.pack(fill=tk.X, pady=(0, 20))
        
        # Export buttons with enhanced icons
        export_buttons = [
            ("👥 Export Clients", self.export_clients, 'Primary.TButton'),
            ("📈 Export IPOs", self.export_ipos, 'Primary.TButton'),
            ("📝 Export Applications", self.export_applications, 'Primary.TButton'),
            ("💳 Export My Banks", self.export_my_banks, 'Primary.TButton'),
            ("📁 Complete Report", self.export_complete_report, 'Success.TButton'),
            ("📂 Open Export Folder", self.open_export_folder, 'Action.TButton')
        ]
        
        btn_container = ttk.Frame(export_section)
        btn_container.pack(fill=tk.X)
        
        for i, (text, command, style) in enumerate(export_buttons):
            if i == 3:  # Start new row after 3 buttons
                btn_container = ttk.Frame(export_section)
                btn_container.pack(fill=tk.X, pady=(10, 0))
            ttk.Button(btn_container, text=text, command=command, style=style).pack(side=tk.LEFT, padx=12, pady=8)
        
        # Statistics section
        stats_section = ttk.LabelFrame(main_container, text="📊 Dashboard Statistics", padding=25)
        stats_section.pack(fill=tk.BOTH, expand=True)
        
        # Stats header
        stats_header = ttk.Frame(stats_section)
        stats_header.pack(fill=tk.X, pady=(0, 15))
        
        ttk.Label(stats_header, text="📈 System Overview", font=('Segoe UI', 16, 'bold')).pack(side=tk.LEFT)
        ttk.Button(stats_header, text="🔄 Refresh", command=self.refresh_statistics, style='Action.TButton').pack(side=tk.RIGHT)
        
        # Stats display with enhanced styling
        stats_container = ttk.Frame(stats_section)
        stats_container.pack(fill=tk.BOTH, expand=True)
        
        self.stats_text = tk.Text(stats_container, height=22, width=120, font=('Consolas', 11), 
                                 bg='#f8f9fa', fg='#2c3e50', relief=tk.FLAT, padx=20, pady=20)
        
        stats_scrollbar = ttk.Scrollbar(stats_container, orient=tk.VERTICAL, command=self.stats_text.yview)
        self.stats_text.configure(yscrollcommand=stats_scrollbar.set)
        
        self.stats_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        stats_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # Enhanced IPO Management Methods
    def edit_ipo(self):
        selected = self.ipo_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an IPO to edit")
            return
        
        ipo_data = self.ipo_tree.item(selected[0])['values']
        self.ipo_dialog(edit_mode=True, ipo_data=ipo_data)
    
    def delete_ipo(self):
        selected = self.ipo_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an IPO to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this IPO?"):
            ipo_id = self.ipo_tree.item(selected[0])['values'][0]
            try:
                conn = self.db.get_connection()
                cursor = conn.cursor()
                cursor.execute('DELETE FROM ipos WHERE id=?', (ipo_id,))
                conn.commit()
                conn.close()
                self.refresh_ipos()
                messagebox.showinfo("Success", "IPO deleted successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete IPO: {str(e)}")
    
    def export_specific_ipo(self):
        selected = self.ipo_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an IPO to export its applications")
            return
        
        ipo_data = self.ipo_tree.item(selected[0])['values']
        ipo_id, ipo_name = ipo_data[0], ipo_data[1]
        
        success, message = self.exporter.export_specific_ipo_applications(ipo_id, ipo_name)
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def export_my_banks(self):
        success, message = self.exporter.export_my_banks()
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def open_export_folder(self):
        try:
            # Ensure the export folder exists using path manager
            if path_manager.ensure_directory_exists(self.exporter.export_folder):
                os.startfile(self.exporter.export_folder)
            else:
                messagebox.showerror("Error", "Could not create or access export folder")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open export folder: {str(e)}")
    
    # IPO Management Methods
    def fetch_ipos_from_api(self):
        try:
            live_ipos = self.api.fetch_live_ipos()
            upcoming_ipos = self.api.fetch_upcoming_ipos()
            
            all_ipos = live_ipos + upcoming_ipos
            
            for ipo in all_ipos:
                # Update status based on dates
                status = self.api.update_ipo_status(ipo)
                self.db.add_ipo(
                    ipo['name'], ipo['company'], ipo['price_range'],
                    ipo['lot_size'], ipo['open_date'], ipo['close_date'], status
                )
            
            self.refresh_ipos()
            messagebox.showinfo("Success", f"Fetched {len(all_ipos)} IPOs from API")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch IPOs: {str(e)}")
    
    def add_manual_ipo(self):
        self.ipo_dialog()
    
    def ipo_dialog(self, edit_mode=False, ipo_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add IPO" if not edit_mode else "Edit IPO")
        dialog.geometry("450x400")
        dialog.configure(bg='#f5f6fa')
        
        # Form fields
        fields = [
            ("IPO Name:", "name_entry"),
            ("Company:", "company_entry"),
            ("Price Range:", "price_entry"),
            ("Lot Size:", "lot_entry"),
            ("Open Date (YYYY-MM-DD):", "open_date_entry"),
            ("Close Date (YYYY-MM-DD):", "close_date_entry")
        ]
        
        entries = {}
        for label_text, entry_name in fields:
            ttk.Label(dialog, text=label_text, font=('Segoe UI', 10, 'bold')).pack(pady=(10, 5))
            entry = ttk.Entry(dialog, width=45, font=('Segoe UI', 10))
            entry.pack(pady=(0, 5))
            entries[entry_name] = entry
        
        ttk.Label(dialog, text="Status:", font=('Segoe UI', 10, 'bold')).pack(pady=(10, 5))
        status_combo = ttk.Combobox(dialog, values=['upcoming', 'live', 'closed'], width=42, font=('Segoe UI', 10))
        status_combo.pack(pady=(0, 5))
        
        # Fill data if editing
        if edit_mode and ipo_data:
            entries['name_entry'].insert(0, ipo_data[1])
            entries['company_entry'].insert(0, ipo_data[2])
            entries['price_entry'].insert(0, ipo_data[3])
            entries['lot_entry'].insert(0, ipo_data[4])
            entries['open_date_entry'].insert(0, ipo_data[5])
            entries['close_date_entry'].insert(0, ipo_data[6])
            status_combo.set(ipo_data[7])
        
        def save_ipo():
            try:
                if edit_mode:
                    conn = self.db.get_connection()
                    cursor = conn.cursor()
                    cursor.execute('''
                        UPDATE ipos SET name=?, company=?, price_range=?, lot_size=?, 
                        open_date=?, close_date=?, status=? WHERE id=?
                    ''', (entries['name_entry'].get(), entries['company_entry'].get(), 
                         entries['price_entry'].get(), int(entries['lot_entry'].get()),
                         entries['open_date_entry'].get(), entries['close_date_entry'].get(),
                         status_combo.get(), ipo_data[0]))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "IPO updated successfully")
                else:
                    self.db.add_ipo(
                        entries['name_entry'].get(), entries['company_entry'].get(), 
                        entries['price_entry'].get(), int(entries['lot_entry'].get()),
                        entries['open_date_entry'].get(), entries['close_date_entry'].get(),
                        status_combo.get()
                    )
                    messagebox.showinfo("Success", "IPO added successfully")
                
                self.refresh_ipos()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save IPO: {str(e)}")
        
        ttk.Button(dialog, text="Save", command=save_ipo, style='Success.TButton').pack(pady=25)
    
    def refresh_ipos(self):
        # Clear existing items
        for item in self.ipo_tree.get_children():
            self.ipo_tree.delete(item)
        
        # Get IPOs based on filter
        status_filter = self.ipo_status_filter.get()
        if status_filter == 'All':
            ipos = self.db.get_ipos()
        else:
            ipos = self.db.get_ipos(status_filter)
        
        # Populate tree with status-based colors
        for i, ipo in enumerate(ipos):
            tag = 'live' if ipo[7] == 'live' else 'upcoming' if ipo[7] == 'upcoming' else 'closed'
            self.ipo_tree.insert('', tk.END, values=ipo, tags=(tag,))
        
        # Configure status colors
        self.ipo_tree.tag_configure('live', background='#d4edda', foreground='#155724')
        self.ipo_tree.tag_configure('upcoming', background='#fff3cd', foreground='#856404')
        self.ipo_tree.tag_configure('closed', background='#f8d7da', foreground='#721c24')
        
        # Update IPO count
        if hasattr(self, 'ipo_count_label'):
            self.ipo_count_label.config(text=f"Total IPOs: {len(ipos)}")
        
        # Update IPO combobox in apply tab
        self.update_ipo_combobox()
    
    def filter_ipos(self, event=None):
        self.refresh_ipos()
    
    def update_ipo_combobox(self):
        live_ipos = self.db.get_ipos('live')
        ipo_options = [f"{ipo[1]} - {ipo[2]}" for ipo in live_ipos]
        if hasattr(self, 'selected_ipo'):
            self.selected_ipo['values'] = ipo_options
    
    # Client Management Methods
    def add_client(self):
        self.client_dialog()
    
    def edit_client(self):
        selected = self.clients_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a client to edit")
            return
        
        client_data = self.clients_tree.item(selected[0])['values']
        self.client_dialog(edit_mode=True, client_data=client_data)
    
    def delete_client(self):
        selected = self.clients_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a client to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this client?"):
            client_id = self.clients_tree.item(selected[0])['values'][0]
            self.db.delete_client(client_id)
            self.refresh_clients()
            messagebox.showinfo("Success", "Client deleted successfully")
    
    def client_dialog(self, edit_mode=False, client_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Client" if not edit_mode else "Edit Client")
        dialog.geometry("450x500")
        dialog.configure(bg='#f5f6fa')
        
        # Form fields
        fields = [
            ("Name: *", "name_entry"),
            ("PAN No: *", "pan_entry"),
            ("Bank Name:", "bank_entry"),
            ("Account No:", "acc_entry"),
            ("UPI ID:", "upi_entry"),
            ("Demat Account No:", "demat_entry")
        ]
        
        entries = {}
        for label_text, entry_name in fields:
            ttk.Label(dialog, text=label_text, font=('Segoe UI', 10, 'bold')).pack(pady=(10, 5))
            entry = ttk.Entry(dialog, width=45, font=('Segoe UI', 10))
            entry.pack(pady=(0, 5))
            entries[entry_name] = entry
        
        # Fill data if editing
        if edit_mode and client_data:
            entries['name_entry'].insert(0, client_data[1])
            entries['pan_entry'].insert(0, client_data[2])
            entries['bank_entry'].insert(0, client_data[3] or '')
            entries['acc_entry'].insert(0, client_data[4] or '')
            entries['upi_entry'].insert(0, client_data[5] or '')
            entries['demat_entry'].insert(0, client_data[6] or '')
        
        def save_client():
            if not entries['name_entry'].get() or not entries['pan_entry'].get():
                messagebox.showerror("Error", "Name and PAN No are required")
                return
            
            try:
                if edit_mode:
                    self.db.update_client(
                        client_data[0], entries['name_entry'].get(), entries['pan_entry'].get(),
                        entries['bank_entry'].get(), entries['acc_entry'].get(), 
                        entries['upi_entry'].get(), entries['demat_entry'].get()
                    )
                    messagebox.showinfo("Success", "Client updated successfully")
                else:
                    self.db.add_client(
                        entries['name_entry'].get(), entries['pan_entry'].get(), 
                        entries['bank_entry'].get(), entries['acc_entry'].get(), 
                        entries['upi_entry'].get(), entries['demat_entry'].get()
                    )
                    messagebox.showinfo("Success", "Client added successfully")
                
                self.refresh_clients()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save client: {str(e)}")
        
        ttk.Button(dialog, text="Save", command=save_client, style='Success.TButton').pack(pady=25)
    
    def refresh_clients(self):
        # Clear existing items
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        
        # Get clients
        clients = self.db.get_clients()
        
        # Populate tree with alternating row colors
        for i, client in enumerate(clients):
            tag = 'evenrow' if i % 2 == 0 else 'oddrow'
            self.clients_tree.insert('', tk.END, values=client, tags=(tag,))
        
        # Configure row colors
        self.clients_tree.tag_configure('evenrow', background='#f8f9fa')
        self.clients_tree.tag_configure('oddrow', background='white')
        
        # Update client count
        if hasattr(self, 'client_count_label'):
            self.client_count_label.config(text=f"Total Clients: {len(clients)}")
        
        # Update client combobox in apply tab
        self.update_client_combobox()
        
        # Update client banks tree
        self.refresh_client_banks()
        
        # Update quick stats
        self.update_quick_stats()
    
    def update_client_combobox(self):
        clients = self.db.get_clients()
        client_options = [f"{client[1]} ({client[2]})" for client in clients]
        if hasattr(self, 'selected_client'):
            self.selected_client['values'] = client_options
    
    def refresh_client_banks(self):
        # Clear existing items
        for item in self.client_banks_tree.get_children():
            self.client_banks_tree.delete(item)
        
        # Get clients with bank details
        clients = self.db.get_clients()
        
        # Populate tree
        for client in clients:
            if client[3]:  # If bank name exists
                self.client_banks_tree.insert('', tk.END, values=(client[1], client[2], client[3], client[4], client[5]))
    
    # Bank Management Methods
    def add_my_bank(self):
        self.bank_dialog()
    
    def edit_my_bank(self):
        selected = self.my_banks_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a bank to edit")
            return
        
        bank_data = self.my_banks_tree.item(selected[0])['values']
        self.bank_dialog(edit_mode=True, bank_data=bank_data)
    
    def delete_my_bank(self):
        selected = self.my_banks_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a bank to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this bank?"):
            bank_id = self.my_banks_tree.item(selected[0])['values'][0]
            self.db.delete_my_bank(bank_id)
            self.refresh_my_banks()
            messagebox.showinfo("Success", "Bank deleted successfully")
    
    def bank_dialog(self, edit_mode=False, bank_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Add Bank" if not edit_mode else "Edit Bank")
        dialog.geometry("450x300")
        dialog.configure(bg='#f5f6fa')
        
        # Form fields
        fields = [
            ("Bank Name:", "bank_name_entry"),
            ("Account No:", "acc_no_entry"),
            ("UPI ID:", "upi_id_entry")
        ]
        
        entries = {}
        for label_text, entry_name in fields:
            ttk.Label(dialog, text=label_text, font=('Segoe UI', 10, 'bold')).pack(pady=(10, 5))
            entry = ttk.Entry(dialog, width=45, font=('Segoe UI', 10))
            entry.pack(pady=(0, 5))
            entries[entry_name] = entry
        
        # Fill data if editing
        if edit_mode and bank_data:
            entries['bank_name_entry'].insert(0, bank_data[1])
            entries['acc_no_entry'].insert(0, bank_data[2])
            entries['upi_id_entry'].insert(0, bank_data[3] or '')
        
        def save_bank():
            if not entries['bank_name_entry'].get() or not entries['acc_no_entry'].get():
                messagebox.showerror("Error", "Bank name and account number are required")
                return
            
            try:
                if edit_mode:
                    self.db.update_my_bank(
                        bank_data[0], entries['bank_name_entry'].get(), 
                        entries['acc_no_entry'].get(), entries['upi_id_entry'].get()
                    )
                    messagebox.showinfo("Success", "Bank updated successfully")
                else:
                    self.db.add_my_bank(
                        entries['bank_name_entry'].get(), entries['acc_no_entry'].get(), 
                        entries['upi_id_entry'].get()
                    )
                    messagebox.showinfo("Success", "Bank added successfully")
                
                self.refresh_my_banks()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save bank: {str(e)}")
        
        ttk.Button(dialog, text="Save", command=save_bank, style='Success.TButton').pack(pady=25)
    
    def refresh_my_banks(self):
        # Clear existing items
        for item in self.my_banks_tree.get_children():
            self.my_banks_tree.delete(item)
        
        # Get banks
        banks = self.db.get_my_banks()
        
        # Populate tree
        for bank in banks:
            self.my_banks_tree.insert('', tk.END, values=bank)
        
        # Update bank count
        if hasattr(self, 'my_bank_count_label'):
            self.my_bank_count_label.config(text=f"Total Banks: {len(banks)}")
    
    # Apply IPO Methods
    def on_client_selected(self, event=None):
        # Auto-fill UPI from client data if available
        client_text = self.selected_client.get()
        if client_text:
            clients = self.db.get_clients()
            for client in clients:
                if f"{client[1]} ({client[2]})" == client_text:
                    if client[5]:  # UPI ID exists
                        self.upi_entry.delete(0, tk.END)
                        self.upi_entry.insert(0, client[5])
                    break
    
    def on_bank_type_selected(self, event=None):
        bank_type = self.bank_type.get()
        if bank_type == 'Client Bank':
            # Show client banks
            client_text = self.selected_client.get()
            if client_text:
                clients = self.db.get_clients()
                for client in clients:
                    if f"{client[1]} ({client[2]})" == client_text:
                        if client[3]:  # Bank name exists
                            self.selected_bank['values'] = [f"{client[3]} - {client[4]}"]
                        break
        elif bank_type == 'My Bank':
            # Show my banks
            banks = self.db.get_my_banks()
            bank_options = [f"{bank[1]} - {bank[2]}" for bank in banks]
            self.selected_bank['values'] = bank_options
    
    def apply_for_ipo(self):
        # Validate inputs
        if not all([self.selected_ipo.get(), self.selected_client.get(), 
                   self.bank_type.get(), self.selected_bank.get(), 
                   self.upi_entry.get(), self.lot_quantity.get(), self.amount_entry.get()]):
            messagebox.showerror("Error", "Please fill all required fields")
            return
        
        try:
            # Get IPO ID
            ipo_text = self.selected_ipo.get()
            ipos = self.db.get_ipos('live')
            ipo_id = None
            for ipo in ipos:
                if f"{ipo[1]} - {ipo[2]}" == ipo_text:
                    ipo_id = ipo[0]
                    break
            
            # Get Client ID
            client_text = self.selected_client.get()
            clients = self.db.get_clients()
            client_id = None
            for client in clients:
                if f"{client[1]} ({client[2]})" == client_text:
                    client_id = client[0]
                    break
            
            # Get Bank ID (simplified for this implementation)
            bank_id = 1  # This should be properly implemented based on selected bank
            
            # Add application
            self.db.add_application(
                ipo_id, client_id, self.bank_type.get(), bank_id,
                self.upi_entry.get(), int(self.lot_quantity.get()), float(self.amount_entry.get())
            )
            
            self.refresh_applications()
            messagebox.showinfo("Success", "IPO application submitted successfully")
            
            # Clear form
            self.clear_apply_form()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply for IPO: {str(e)}")
    
    def clear_apply_form(self):
        self.selected_ipo.set('')
        self.selected_client.set('')
        self.bank_type.set('')
        self.selected_bank.set('')
        self.upi_entry.delete(0, tk.END)
        self.lot_quantity.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
    
    def refresh_applications(self):
        # Clear existing items
        for item in self.applications_tree.get_children():
            self.applications_tree.delete(item)
        
        # Get applications
        applications = self.db.get_applications()
        
        # Populate tree with status-based colors
        for i, app in enumerate(applications):
            # Format the data for display
            display_data = (
                app[0], app[10], app[11], app[3], app[5], app[6], f"₹{app[7]:,.2f}", app[8],
                app[9][:10] if app[9] else ''  # Show only date part
            )
            
            # Color coding based on status
            if app[8] == 'applied':
                tag = 'applied'
            elif app[8] == 'allotted':
                tag = 'allotted'
            else:
                tag = 'default'
            
            self.applications_tree.insert('', tk.END, values=display_data, tags=(tag,))
        
        # Configure status colors
        self.applications_tree.tag_configure('applied', background='#fff3cd', foreground='#856404')
        self.applications_tree.tag_configure('allotted', background='#d4edda', foreground='#155724')
        self.applications_tree.tag_configure('default', background='white')
        
        # Update application count
        if hasattr(self, 'app_count_label'):
            self.app_count_label.config(text=f"Total: {len(applications)}")
    
    # Export Methods
    def export_clients(self):
        success, message = self.exporter.export_clients()
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def export_ipos(self):
        success, message = self.exporter.export_ipos()
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def export_applications(self):
        success, message = self.exporter.export_applications()
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def export_complete_report(self):
        success, message = self.exporter.export_complete_report()
        if success:
            messagebox.showinfo("Success", message)
        else:
            messagebox.showerror("Error", message)
    
    def refresh_statistics(self):
        # Clear existing text
        self.stats_text.delete(1.0, tk.END)
        
        # Get statistics
        clients = self.db.get_clients()
        ipos = self.db.get_ipos()
        applications = self.db.get_applications()
        my_banks = self.db.get_my_banks()
        
        # Count by status
        upcoming_ipos = len(self.db.get_ipos('upcoming'))
        live_ipos = len(self.db.get_ipos('live'))
        closed_ipos = len(self.db.get_ipos('closed'))
        
        # Calculate totals
        total_amount = sum([app[7] for app in applications if app[7]])
        clients_with_banks = len([c for c in clients if c[3]])
        
        # Create enhanced statistics text
        stats = f"""╔══════════════════════════════════════════════════════════════════════════╗
║                    📊 IPO MANAGER PRO DASHBOARD                          ║
║                      COMPREHENSIVE STATISTICS REPORT                     ║
╚══════════════════════════════════════════════════════════════════════════╝

🏢 CLIENT MANAGEMENT OVERVIEW
{'═' * 75}
👥 Total Clients Registered: {len(clients):,}
🏦 Clients with Bank Details: {clients_with_banks:,}
📊 Bank Integration Rate: {(clients_with_banks/len(clients)*100) if clients else 0:.1f}%
💳 Average Banks per Client: {(clients_with_banks/len(clients)) if clients else 0:.2f}

📈 IPO PORTFOLIO ANALYSIS
{'═' * 75}
📋 Total IPOs Tracked: {len(ipos):,}
⏰ Upcoming IPOs: {upcoming_ipos:,}
🔴 Live IPOs (Active): {live_ipos:,}
✅ Closed IPOs: {closed_ipos:,}
📊 Live IPO Percentage: {(live_ipos/len(ipos)*100) if ipos else 0:.1f}%

💼 APPLICATION SUMMARY
{'═' * 75}
📝 Total Applications Submitted: {len(applications):,}
💰 Total Investment Amount: ₹{total_amount:,.2f}
📊 Average Investment per Application: ₹{(total_amount/len(applications)) if applications else 0:,.2f}
🎯 Applications per IPO: {(len(applications)/len(ipos)) if ipos else 0:.2f}

🏦 BANKING INFRASTRUCTURE
{'═' * 75}
🏛️ My Personal Bank Accounts: {len(my_banks):,}
🔗 Client Bank Accounts: {clients_with_banks:,}
📊 Total Banking Relationships: {len(my_banks) + clients_with_banks:,}

📅 RECENT ACTIVITY LOG
{'═' * 75}"""
        
        # Add recent applications with enhanced formatting
        recent_apps = applications[:7]
        if recent_apps:
            for i, app in enumerate(recent_apps, 1):
                stats += f"\n{i:2d}. 🎯 {app[11]:<20} → {app[10]:<25} (₹{app[7]:>8,.2f}) - {app[9][:10]}"
        else:
            stats += "\n    📭 No recent applications found"
        
        stats += f"""

{'═' * 75}
📊 SYSTEM PERFORMANCE METRICS
{'═' * 75}
🔄 Database Records: {len(clients) + len(ipos) + len(applications) + len(my_banks):,}
📁 Export Folder: {self.exporter.export_folder}
⏰ Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
🚀 System Status: Operational"""
        
        self.stats_text.insert(1.0, stats)
    
    def update_quick_stats(self):
        clients = self.db.get_clients()
        ipos = self.db.get_ipos()
        applications = self.db.get_applications()
        live_ipos = len(self.db.get_ipos('live'))
        
        stats_text = f"📊 {len(clients)} Clients | 📈 {len(ipos)} IPOs | 🔴 {live_ipos} Live | 📝 {len(applications)} Applications | 💰 ₹{sum([app[7] for app in applications if app[7]]):,.0f} Total"
        self.quick_stats.config(text=stats_text)
    
    def refresh_all_data(self):
        self.refresh_ipos()
        self.refresh_clients()
        self.refresh_my_banks()
        self.refresh_applications()
        self.refresh_statistics()
        self.update_quick_stats()

if __name__ == "__main__":
    root = tk.Tk()
    app = IPOManagerApp(root)
    root.mainloop()
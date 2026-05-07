import streamlit as st
import subprocess
import os
import sys
import threading
import time

# Page configuration
st.set_page_config(
    page_title="FinBuddy Master Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful design
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    
    .tool-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        border-left: 5px solid var(--accent-color);
        margin-bottom: 1rem;
        transition: transform 0.2s ease;
    }
    
    .tool-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.12);
    }
    
    .status-success { color: #27ae60; font-weight: bold; }
    .status-error { color: #e74c3c; font-weight: bold; }
    .status-running { color: #f39c12; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>💼 FinBuddy Master Dashboard</h1>
    <p>Complete Business Automation Suite - 12 Powerful Tools</p>
</div>
""", unsafe_allow_html=True)

# Tool configurations with all 12 folders
TOOLS = [
    {
        "name": "IPO Manager",
        "folder": "##ipo_manager_all",
        "main_file": "app.py",
        "description": "Complete IPO tracking and management system with Flask web interface",
        "icon": "📊",
        "color": "#3498db",
        "type": "web"  # Flask app
    },
    {
        "name": "Money Manager", 
        "folder": "#money_manager",
        "main_file": "app.py",
        "description": "Personal finance tracking with banks, SIPs, stocks, and debts",
        "icon": "💰",
        "color": "#27ae60",
        "type": "web"  # Flask app
    },
    {
        "name": "WhatsApp Automation",
        "folder": "aut_whtspp_msg", 
        "main_file": "whatsapp_invoice_sender.py",
        "description": "Automated WhatsApp invoice sending with PyWhatKit",
        "icon": "💬",
        "color": "#25d366",
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "Email Automation",
        "folder": "auto_mail_sending",
        "main_file": "bulk_mailer.py", 
        "description": "Bulk email sending with PDF attachments",
        "icon": "📧",
        "color": "#f39c12",
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "Form Filler Extension",
        "folder": "auto-form-filler-extension/AutoFiller_Exctension",
        "main_file": "script.py",
        "description": "Chrome extension for auto-filling web forms",
        "icon": "📝", 
        "color": "#9b59b6",
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "Excel Merger",
        "folder": "excel-merger",
        "main_file": "merge_excels.py",
        "description": "Merge multiple Excel files into single workbook",
        "icon": "🔗",
        "color": "#1abc9c", 
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "GST Invoice Scanner",
        "folder": "GST-NO-SCANNER", 
        "main_file": "# dashboard.py",
        "description": "OCR-based GST invoice processing with Tesseract",
        "icon": "🧾",
        "color": "#e74c3c",
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "IPO Details Fetcher", 
        "folder": "IPO Details fetch from SS/# SS-to-excel/_IPO_DASHBOARD",
        "main_file": "# ipo_dashboard.py",
        "description": "Extract IPO details from screenshots using OCR",
        "icon": "📈",
        "color": "#fd79a8",
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "GST Reconciliation",
        "folder": "reco",
        "main_file": "complete_dashboard.py", 
        "description": "Advanced GST reconciliation with GSTR2B matching",
        "icon": "📋",
        "color": "#00b894",
        "type": "gui"  # Tkinter GUI
    },
    {
        "name": "Screenshot Cropper",
        "folder": "SS_cropper",
        "main_file": "gui_cropper.py",
        "description": "Smart screenshot cropping with template matching", 
        "icon": "✂️",
        "color": "#6c5ce7",
        "type": "gui"  # Tkinter GUI
    }
]

# Session state for tracking tool status
if 'tool_status' not in st.session_state:
    st.session_state.tool_status = {}

def launch_tool(tool):
    """
    Launch tool based on its type
    
    How Dashboard Connection Works:
    1. Get tool path by joining folder + main_file
    2. Check if file exists
    3. For GUI tools: Use subprocess.Popen with CREATE_NEW_CONSOLE
    4. For Web tools: Use subprocess.Popen normally
    5. Track status in session_state
    """
    
    tool_path = os.path.join(os.path.dirname(__file__), tool["folder"], tool["main_file"])
    tool_dir = os.path.dirname(tool_path)
    
    # Check if tool exists
    if not os.path.exists(tool_path):
        st.error(f"❌ Tool not found: {tool_path}")
        st.session_state.tool_status[tool["name"]] = "error"
        return False
    
    try:
        # Launch based on tool type
        if tool["type"] == "gui":
            # For Tkinter GUI apps - launch in separate console
            process = subprocess.Popen(
                [sys.executable, tool_path],
                cwd=tool_dir,
                creationflags=subprocess.CREATE_NEW_CONSOLE,
                shell=False
            )
        else:  # web apps
            # For Flask web apps - launch normally
            process = subprocess.Popen(
                [sys.executable, tool_path],
                cwd=tool_dir,
                shell=False
            )
        
        st.session_state.tool_status[tool["name"]] = "running"
        return True
        
    except Exception as e:
        st.error(f"❌ Failed to launch {tool['name']}: {str(e)}")
        st.session_state.tool_status[tool["name"]] = "error"
        return False

# Sidebar with instructions
with st.sidebar:
    st.markdown("## 📋 How It Works")
    st.markdown("""
    **Dashboard Connection Process:**
    
    1. **Tool Detection**: Dashboard scans all folders for main scripts
    2. **Path Resolution**: Combines folder + filename to get full path  
    3. **Type Detection**: Identifies GUI vs Web applications
    4. **Process Launch**: Uses subprocess.Popen to run tools
    5. **Status Tracking**: Monitors running/success/error states
    
    **Tool Types:**
    - 🖥️ **GUI Tools**: Open in separate console windows (Tkinter)
    - 🌐 **Web Tools**: Start local servers (Flask apps)
    """)
    
    def launch_tool(folder, script):
    try:
        # Build full path to script
        script_path = os.path.join(os.getcwd(), folder, script)

        # Run in a new console (Windows)
        subprocess.Popen(
            [sys.executable, script_path],
            creationflags=subprocess.CREATE_NEW_CONSOLE
        )

        return "running"
    except Exception as e:
        print("Error launching", script, ":", e)
        return "error"

    
    st.markdown("## 🔧 Tool Status")
    if st.session_state.tool_status:
        for tool_name, status in st.session_state.tool_status.items():
            if status == "running":
                st.markdown(f"🟢 **{tool_name}**: Running")
            elif status == "error": 
                st.markdown(f"🔴 **{tool_name}**: Error")
    else:
        st.markdown("No tools launched yet")
    
    if st.button("🔄 Clear All Status"):
        st.session_state.tool_status = {}
        st.rerun()

# Main dashboard - 2 column layout
col1, col2 = st.columns(2)

for i, tool in enumerate(TOOLS):
    # Alternate between columns
    current_col = col1 if i % 2 == 0 else col2
    
    with current_col:
        # Tool card with custom styling
        st.markdown(f"""
        <div class="tool-card" style="--accent-color: {tool['color']}">
            <h3>{tool['icon']} {tool['name']}</h3>
            <p style="color: #666; margin-bottom: 1rem; font-size: 0.9rem;">
                {tool['description']}
            </p>
            <p style="color: #999; font-size: 0.8rem;">
                📁 {tool['folder']}<br>
                📄 {tool['main_file']}<br>
                🏷️ Type: {tool['type'].upper()}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Launch button
        button_key = f"launch_{tool['name'].replace(' ', '_').lower()}"
        if st.button(f"🚀 Launch {tool['name']}", key=button_key, use_container_width=True):
            with st.spinner(f"Starting {tool['name']}..."):
                if launch_tool(tool):
                    st.success(f"✅ {tool['name']} launched successfully!")
                    if tool['type'] == 'web':
                        st.info("🌐 Web app started! Check console for URL (usually http://localhost:5000)")
                    else:
                        st.info("🖥️ GUI app opened in separate window!")
                    time.sleep(1)
                    st.rerun()
        
        # Show current status
        if tool["name"] in st.session_state.tool_status:
            status = st.session_state.tool_status[tool["name"]]
            if status == "running":
                st.markdown('<p class="status-success">🟢 Currently Running</p>', unsafe_allow_html=True)
            elif status == "error":
                st.markdown('<p class="status-error">🔴 Launch Failed</p>', unsafe_allow_html=True)
        
        st.markdown("---")

# Footer with explanation
st.markdown("---")
st.markdown("""
### 🎯 Dashboard Connection Explanation:

**How Tools Connect to Dashboard:**

1. **File System Mapping**: Dashboard maps each folder to its main executable script
2. **Dynamic Path Building**: `os.path.join(base_path, folder, main_file)` creates full path
3. **Process Management**: `subprocess.Popen()` launches tools in separate processes
4. **Type-Based Launching**: 
   - GUI tools get `CREATE_NEW_CONSOLE` flag for separate windows
   - Web tools run normally and start local servers
5. **State Management**: Streamlit session_state tracks which tools are running

**Why This Approach:**
- ✅ No conflicts between Tkinter applications
- ✅ Each tool runs independently  
- ✅ Web and GUI tools handled differently
- ✅ Real-time status tracking
- ✅ Easy to add new tools

**Adding New Tools:**
Just add entry to TOOLS list with folder, main_file, and type!
""")

st.markdown("""
<div style="text-align: center; padding: 2rem; background: #f8f9fa; border-radius: 10px; margin-top: 2rem;">
    <h4>🚀 FinBuddy Master Dashboard</h4>
    <p>Built with Streamlit • All 12 tools integrated seamlessly</p>
</div>
""", unsafe_allow_html=True)
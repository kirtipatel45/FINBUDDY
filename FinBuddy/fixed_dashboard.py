import streamlit as st
import subprocess
import os
import sys
import time

# Page config
st.set_page_config(
    page_title="FinBuddy Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS - Modern & Professional
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .top-navbar {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 1rem 3rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 2px 20px rgba(0,0,0,0.1);
        z-index: 9999;
    }
    
    .logo {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .nav-links {
        display: flex;
        gap: 2rem;
        align-items: center;
    }
    
    .nav-links a {
        color: #2d3436;
        text-decoration: none;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s;
        position: relative;
    }
    
    .nav-links a:hover {
        color: #667eea;
    }
    
    .nav-links a::after {
        content: '';
        position: absolute;
        bottom: -5px;
        left: 0;
        width: 0;
        height: 2px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        transition: width 0.3s;
    }
    
    .nav-links a:hover::after {
        width: 100%;
    }
    
    .signin-btn {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.6rem 1.5rem;
        border-radius: 25px;
        text-decoration: none;
        font-weight: 600;
        transition: all 0.3s;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .signin-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
        color: white;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0;
        margin-top: 80px;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        text-align: center;
        color: white;
        margin: -1rem -1rem 2rem -1rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }
    
    .main-header h1 {
        font-size: 3.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 3px 3px 6px rgba(0,0,0,0.3);
        letter-spacing: 2px;
    }
    
    .main-header p {
        font-size: 1.4rem;
        margin-top: 0.5rem;
        opacity: 0.95;
        font-weight: 300;
    }
    
    .tool-card {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        border-left: 6px solid var(--accent-color);
        margin-bottom: 1.5rem;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
    }
    
    .tool-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg, transparent 0%, var(--accent-color) 100%);
        opacity: 0;
        transition: opacity 0.4s;
    }
    
    .tool-card:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 20px 50px rgba(0,0,0,0.25);
    }
    
    .tool-card:hover::before {
        opacity: 0.05;
    }
    
    .tool-card h3 {
        font-size: 1.5rem;
        font-weight: 700;
        margin: 0 0 1rem 0;
        color: #2d3436;
        position: relative;
        z-index: 1;
    }
    
    .tool-card p {
        color: #636e72;
        margin: 0.3rem 0;
        font-size: 0.95rem;
        position: relative;
        z-index: 1;
    }
    
    .stButton>button {
        background: linear-gradient(135deg, var(--accent-color) 0%, var(--accent-color-dark) 100%);
        color: black;
        border: none;
        padding: 0.9rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 15px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
        transition: all 0.3s;
        width: 100%;
        margin-top: 1rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(0,0,0,0.3);
    }
    
    .stCode {
        background: #f8f9fa !important;
        border-radius: 10px;
        border-left: 4px solid var(--accent-color);
        font-size: 0.85rem;
        margin-top: 0.5rem;
    }
    
    hr {
        margin: 1.5rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #dfe6e9, transparent);
    }
    
    .debug-section {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        margin-top: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    }
    
    .debug-section h2 {
        color: #2d3436;
        font-weight: 700;
        margin-bottom: 1.5rem;
    }
    
    .launched-tools {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin-top: 2rem;
    }
    
    .launched-tools h3 {
        margin: 0 0 1rem 0;
        font-weight: 700;
    }
    
    .instructions {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        margin-top: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    }
    
    .instructions h3 {
        color: #2d3436;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Top Navigation Bar
st.markdown("""
<div class="top-navbar">
    <div class="logo">💼 FinBuddy Pro</div>
    <div class="nav-links">
        <a href="/" target="_self">Home</a>
        <a href="/about_us" target="_self">About Us</a>
        <a href="#contact">Contact Us</a>
        <a href="#signin" class="signin-btn">Sign In</a>
    </div>
</div>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>💼 FinBuddy Pro</h1>
    <p>🚀 Complete Financial Automation Suite - 12 Powerful Tools</p>
</div>
""", unsafe_allow_html=True)

# Complete tool list - All 12 tools
TOOLS = [
    {
        "name": "IPO Manager",
        "folder": "##ipo_manager_all",
        "file": "app.py",
        "icon": "📊",
        "color": "#3498db"
    },
    {
        "name": "Money Manager",
        "folder": "#money_manager",
        "file": "app.py",
        "icon": "💰",
        "color": "#27ae60"
    },
    {
        "name": "WhatsApp Automation",
        "folder": "aut_whtspp_msg",
        "file": "whatsapp_invoice_sender.py", 
        "icon": "💬",
        "color": "#25d366"
    },
    {
        "name": "Email Automation",
        "folder": "auto_mail_sending",
        "file": "bulk_mailer.py",
        "icon": "📧", 
        "color": "#f39c12"
    },
    {
        "name": "Form Filler Extension",
        "folder": "auto-form-filler-extension/AutoFiller_Exctension/GUI",
        "file": "excel_to_json_gui.py",
        "icon": "📝",
        "color": "#9b59b6"
    },
    {
        "name": "Excel Merger",
        "folder": "excel-merger",
        "file": "merge_excels.py",
        "icon": "🔗",
        "color": "#1abc9c"
    },
    {
        "name": "GST Invoice Scanner",
        "folder": "GST-NO-SCANNER", 
        "file": "dashboard.py",
        "icon": "🧾",
        "color": "#e74c3c"
    },
    {
        "name": "IPO Details Fetcher",
        "folder": "IPO Details fetch from SS/SS-to-excel/_IPO_DASHBOARD",
        "file": "ipo_dashboard.py",
        "icon": "📈",
        "color": "#fd79a8"
    },
    {
        "name": "GST Reconciliation",
        "folder": "reco",
        "file": "complete_dashboard.py",
        "icon": "📋",
        "color": "#00b894"
    },
    {
        "name": "Screenshot Cropper",
        "folder": "SS_cropper",
        "file": "gui_cropper.py",
        "icon": "✂️",
        "color": "#6c5ce7"
    },
    {
        "name": "Simple Invoice Generator",
        "folder": "GST-NO-SCANNER",
        "file": "simple_invoice_generator.py",
        "icon": "📄",
        "color": "#e67e22"
    },
    {
        "name": "Simple OCR Extractor",
        "folder": "GST-NO-SCANNER",
        "file": "simple_ocr_extractor.py",
        "icon": "🔍",
        "color": "#8e44ad"
    }
]


def launch_tool_fixed(tool):
    """Launch tool in its correct folder"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    tool_path = os.path.join(base_dir, tool["folder"], tool["file"])
    tool_dir = os.path.dirname(tool_path)

    if not os.path.exists(tool_path):
        st.error(f"❌ Tool not found: {tool_path}")
        return False

    try:
        # Streamlit apps special case
        if tool["file"].endswith(".py"):
            try:
                with open(tool_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    is_streamlit = "streamlit" in content
            except:
                is_streamlit = False
            
            if is_streamlit:
                subprocess.Popen(
                    ["cmd", "/k", f"cd /d {tool_dir} && streamlit run {tool['file']}"],
                    creationflags=subprocess.CREATE_NEW_CONSOLE
                )
                st.success(f"✅ {tool['name']} (Streamlit) started!")
                return True

        # Flask / Normal Python apps
        subprocess.Popen(
    [os.path.join(os.path.dirname(sys.executable), "python.exe"), tool["file"]],
    cwd=tool_dir,
    creationflags=subprocess.CREATE_NEW_CONSOLE
)

    except Exception as e:
        st.error(f"❌ Failed to launch {tool['name']}: {str(e)}")
        return False

    """Fixed tool launching with multiple methods"""
    
    tool_path = os.path.join(os.path.dirname(__file__), tool["folder"], tool["file"])
    tool_dir = os.path.dirname(tool_path)
    
    if not os.path.exists(tool_path):
        st.error(f"❌ Tool not found: {tool_path}")
        return False
    
    try:
        # Special handling for GST Reconciliation (Streamlit app)
        if tool["name"] == "GST Reconciliation":
            cmd = f'start "GST Reconciliation" /D "{tool_dir}" streamlit run "{tool["file"]}"'
            os.system(cmd)
            st.success(f"✅ {tool['name']} launched with Streamlit!")
            st.info("🌐 GST Reconciliation will open in browser at http://localhost:8502")
            return True
        
        # Method 1: Use start command (Windows specific) for other tools
        elif os.name == 'nt':  # Windows
            cmd = f'start "FinBuddy Tool" /D "{tool_dir}" python "{tool["file"]}"'
            os.system(cmd)
            st.success(f"✅ {tool['name']} launched with start command!")
            return True
        else:
            # Method 2: Subprocess with detach
            process = subprocess.Popen(
                [sys.executable, tool_path],
                cwd=tool_dir,
                creationflags=subprocess.CREATE_NEW_CONSOLE | subprocess.DETACHED_PROCESS,
                shell=False
            )
            st.success(f"✅ {tool['name']} launched! PID: {process.pid}")
            return True
            
    except Exception as e:
        st.error(f"❌ Failed to launch {tool['name']}: {str(e)}")
        return False

# Session state
if 'launched_tools' not in st.session_state:
    st.session_state.launched_tools = []

# Tool grid - 3 columns for better layout
st.markdown('<div style="background: white; padding: 2rem; border-radius: 20px; margin-bottom: 2rem;">', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3, gap="large")

for i, tool in enumerate(TOOLS):
    current_col = col1 if i % 3 == 0 else col2 if i % 3 == 1 else col3
    
    with current_col:
        st.markdown(f"""
        <div class="tool-card" style="--accent-color: {tool['color']}; --accent-color-dark: {tool['color']}dd;">
            <h3>{tool['icon']} {tool['name']}</h3>
            <p>📁 <strong>Folder:</strong> {tool['folder']}</p>
            <p>📄 <strong>File:</strong> {tool['file']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Launch button
        if st.button(f"🚀 LAUNCH", key=f"btn_{i}"):
            if launch_tool_fixed(tool):
                st.session_state.launched_tools.append(tool['name'])
                time.sleep(1)
                st.rerun()
        
        st.markdown("<br>", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Show launched tools
if st.session_state.launched_tools:
    st.markdown("""
    <div class="launched-tools">
        <h3>🚀 Active Tools</h3>
    """, unsafe_allow_html=True)
    for tool in st.session_state.launched_tools:
        st.markdown(f"✅ **{tool}** is running")
    st.markdown('</div>', unsafe_allow_html=True)


import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="GST Reconciliation", page_icon="📋", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(102, 126, 234, 0.4);
    }
    
    .main-header h1 {
        font-size: 3rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        font-size: 1.3rem;
        margin-top: 0.5rem;
        opacity: 0.95;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: linear-gradient(90deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 10px;
        border-radius: 15px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        background: white;
        border-radius: 12px;
        padding: 0 30px;
        font-size: 1.1rem;
        font-weight: 600;
        border: 2px solid transparent;
        transition: all 0.3s;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: 2px solid #667eea;
    }
    
    .upload-box {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        margin-bottom: 1rem;
        box-shadow: 0 8px 25px rgba(245, 87, 108, 0.3);
    }
    
    .upload-box h3 {
        margin: 0 0 1rem 0;
        font-size: 1.5rem;
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        border-left: 5px solid;
        transition: transform 0.3s;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 12px;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.6);
    }
    
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }
    
    .success-box {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        font-size: 1.2rem;
        font-weight: 600;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>📋 GST Reconciliation Pro</h1>
    <p>🚀 Smart GSTR-2A/2B vs Purchase Register Comparison</p>
</div>
""", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["📤 Upload Files", "🔍 Reconciliation", "📊 Reports"])

with tab1:
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div class="upload-box">
            <h3>📥 GSTR-2A/2B File</h3>
            <p>Upload your GSTR return file</p>
        </div>
        """, unsafe_allow_html=True)
        
        gstr_file = st.file_uploader("Choose GSTR File", type=['xlsx', 'xls', 'csv'], key="gstr", label_visibility="collapsed")
        
        if gstr_file:
            try:
                if gstr_file.name.endswith('.csv'):
                    df_gstr = pd.read_csv(gstr_file)
                else:
                    df_gstr = pd.read_excel(gstr_file)
                st.markdown(f'<div class="success-box">✅ Loaded {len(df_gstr)} records from GSTR</div>', unsafe_allow_html=True)
                with st.expander("👁️ Preview Data", expanded=False):
                    st.dataframe(df_gstr.head(10), use_container_width=True)
                st.session_state['df_gstr'] = df_gstr
            except Exception as e:
                st.error(f"❌ Error: {e}")
    
    with col2:
        st.markdown("""
        <div class="upload-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
            <h3>📥 Purchase Register</h3>
            <p>Upload your purchase register file</p>
        </div>
        """, unsafe_allow_html=True)
        
        pr_file = st.file_uploader("Choose PR File", type=['xlsx', 'xls', 'csv'], key="pr", label_visibility="collapsed")
        
        if pr_file:
            try:
                if pr_file.name.endswith('.csv'):
                    df_pr = pd.read_csv(pr_file)
                else:
                    df_pr = pd.read_excel(pr_file)
                st.markdown(f'<div class="success-box">✅ Loaded {len(df_pr)} records from PR</div>', unsafe_allow_html=True)
                with st.expander("👁️ Preview Data", expanded=False):
                    st.dataframe(df_pr.head(10), use_container_width=True)
                st.session_state['df_pr'] = df_pr
            except Exception as e:
                st.error(f"❌ Error: {e}")

with tab2:
    if 'df_gstr' in st.session_state and 'df_pr' in st.session_state:
        df_gstr = st.session_state['df_gstr']
        df_pr = st.session_state['df_pr']
        
        st.markdown("### 🎯 Map Your Columns")
        
        col1, col2 = st.columns(2, gap="large")
        
        with col1:
            st.markdown("#### 📊 GSTR Columns")
            gstr_cols = df_gstr.columns.tolist()
            gstr_gstin = st.selectbox("🏢 GSTIN Column", gstr_cols, key="gstr_gstin")
            gstr_invoice = st.selectbox("📄 Invoice Number", gstr_cols, key="gstr_inv")
            gstr_amount = st.selectbox("💰 Taxable Amount", gstr_cols, key="gstr_amt")
        
        with col2:
            st.markdown("#### 📊 Purchase Register Columns")
            pr_cols = df_pr.columns.tolist()
            pr_gstin = st.selectbox("🏢 GSTIN Column", pr_cols, key="pr_gstin")
            pr_invoice = st.selectbox("📄 Invoice Number", pr_cols, key="pr_inv")
            pr_amount = st.selectbox("💰 Taxable Amount", pr_cols, key="pr_amt")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_btn1, col_btn2, col_btn3 = st.columns([1,1,1])
        with col_btn2:
            if st.button("🚀 START RECONCILIATION", type="primary", use_container_width=True):
                with st.spinner("⚡ Processing reconciliation..."):
                    # Create comparison keys
                    df_gstr['key'] = df_gstr[gstr_gstin].astype(str) + "_" + df_gstr[gstr_invoice].astype(str)
                    df_pr['key'] = df_pr[pr_gstin].astype(str) + "_" + df_pr[pr_invoice].astype(str)
                    
                    # Find matches and mismatches
                    matched = df_gstr[df_gstr['key'].isin(df_pr['key'])]
                    not_in_pr = df_gstr[~df_gstr['key'].isin(df_pr['key'])]
                    not_in_gstr = df_pr[~df_pr['key'].isin(df_gstr['key'])]
                    
                    st.session_state['matched'] = matched
                    st.session_state['not_in_pr'] = not_in_pr
                    st.session_state['not_in_gstr'] = not_in_gstr
                    
                    st.markdown('<div class="success-box">🎉 Reconciliation Completed Successfully!</div>', unsafe_allow_html=True)
                    
                    # Summary with beautiful cards
                    st.markdown("### 📊 Reconciliation Summary")
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.markdown(f"""
                        <div class="metric-card" style="border-left-color: #667eea;">
                            <h2 style="color: #667eea; margin: 0;">{len(df_gstr)}</h2>
                            <p style="margin: 0.5rem 0 0 0; color: #666;">Total GSTR</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col2:
                        st.markdown(f"""
                        <div class="metric-card" style="border-left-color: #4facfe;">
                            <h2 style="color: #4facfe; margin: 0;">{len(df_pr)}</h2>
                            <p style="margin: 0.5rem 0 0 0; color: #666;">Total PR</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col3:
                        st.markdown(f"""
                        <div class="metric-card" style="border-left-color: #38ef7d;">
                            <h2 style="color: #38ef7d; margin: 0;">{len(matched)}</h2>
                            <p style="margin: 0.5rem 0 0 0; color: #666;">✅ Matched</p>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with col4:
                        st.markdown(f"""
                        <div class="metric-card" style="border-left-color: #f5576c;">
                            <h2 style="color: #f5576c; margin: 0;">{len(not_in_pr) + len(not_in_gstr)}</h2>
                            <p style="margin: 0.5rem 0 0 0; color: #666;">❌ Mismatched</p>
                        </div>
                        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align: center; padding: 4rem; background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); border-radius: 20px;">
            <h2 style="color: #d63031;">⚠️ Files Not Uploaded</h2>
            <p style="font-size: 1.2rem; color: #2d3436;">Please upload both GSTR and Purchase Register files in the Upload Files tab</p>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    if 'matched' in st.session_state:
        tab_match, tab_gstr_only, tab_pr_only = st.tabs(["✅ Matched Records", "📤 GSTR Only", "📥 PR Only"])
        
        with tab_match:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); padding: 1.5rem; border-radius: 15px; color: white; margin-bottom: 1rem;">
                <h2 style="margin: 0;">✅ Matched Records</h2>
                <p style="margin: 0.5rem 0 0 0; font-size: 1.2rem;">Total: {len(st.session_state['matched'])} records</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.dataframe(st.session_state['matched'], use_container_width=True, height=400)
            
            csv = st.session_state['matched'].to_csv(index=False)
            st.download_button("📥 Download Matched Records", csv, "matched_records.csv", "text/csv", use_container_width=True)
        
        with tab_gstr_only:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 1.5rem; border-radius: 15px; color: white; margin-bottom: 1rem;">
                <h2 style="margin: 0;">📤 Present in GSTR Only</h2>
                <p style="margin: 0.5rem 0 0 0; font-size: 1.2rem;">Total: {len(st.session_state['not_in_pr'])} records not found in Purchase Register</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.dataframe(st.session_state['not_in_pr'], use_container_width=True, height=400)
            
            csv = st.session_state['not_in_pr'].to_csv(index=False)
            st.download_button("📥 Download GSTR Only Records", csv, "gstr_only.csv", "text/csv", use_container_width=True)
        
        with tab_pr_only:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); padding: 1.5rem; border-radius: 15px; color: white; margin-bottom: 1rem;">
                <h2 style="margin: 0;">📥 Present in PR Only</h2>
                <p style="margin: 0.5rem 0 0 0; font-size: 1.2rem;">Total: {len(st.session_state['not_in_gstr'])} records not found in GSTR</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.dataframe(st.session_state['not_in_gstr'], use_container_width=True, height=400)
            
            csv = st.session_state['not_in_gstr'].to_csv(index=False)
            st.download_button("📥 Download PR Only Records", csv, "pr_only.csv", "text/csv", use_container_width=True)
    else:
        st.markdown("""
        <div style="text-align: center; padding: 4rem; background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); border-radius: 20px;">
            <h2 style="color: #2d3436;">📊 No Reports Available</h2>
            <p style="font-size: 1.2rem; color: #636e72;">Complete the reconciliation process first to view reports</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 2rem; border-radius: 20px; color: white;">
    <h2 style="margin: 0 0 1rem 0;">📝 How to Use</h2>
    <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem;">
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px;">
            <h3 style="margin: 0;">1️⃣ Upload Files</h3>
            <p style="margin: 0.5rem 0 0 0;">Upload GSTR-2A/2B and Purchase Register</p>
        </div>
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px;">
            <h3 style="margin: 0;">2️⃣ Map Columns</h3>
            <p style="margin: 0.5rem 0 0 0;">Select GSTIN, Invoice, Amount columns</p>
        </div>
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px;">
            <h3 style="margin: 0;">3️⃣ Reconcile</h3>
            <p style="margin: 0.5rem 0 0 0;">Click Start Reconciliation button</p>
        </div>
        <div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px;">
            <h3 style="margin: 0;">4️⃣ Download</h3>
            <p style="margin: 0.5rem 0 0 0;">Get reports from Reports tab</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

import streamlit as st

st.set_page_config(page_title="Contact Us - FinBuddy", page_icon="📞", layout="wide")

st.markdown("""
<style>
    .contact-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }
    .contact-card {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="contact-header"><h1>📞 Contact Us</h1><p>Get in touch with the FinBuddy team</p></div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="contact-card">', unsafe_allow_html=True)
    st.subheader("📧 Send us a message")
    
    with st.form("contact_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        subject = st.text_input("Subject")
        message = st.text_area("Message", height=150)
        
        if st.form_submit_button("Send Message"):
            if name and email and message:
                st.success("✅ Message sent successfully! We'll get back to you soon.")
            else:
                st.error("❌ Please fill in all required fields.")
    
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="contact-card">', unsafe_allow_html=True)
    st.subheader("📍 Contact Information")
    
    st.markdown("""
    **Email:** support@finbuddy.com
    
    **Phone:** +91 XXXXX XXXXX
    
    **Address:**  
    FinBuddy Headquarters  
    Business District  
    City, State - 000000
    
    **Business Hours:**  
    Monday - Friday: 9:00 AM - 6:00 PM  
    Saturday: 10:00 AM - 4:00 PM  
    Sunday: Closed
    """)
    
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: #666;'>© 2024 FinBuddy. All rights reserved.</p>", unsafe_allow_html=True)

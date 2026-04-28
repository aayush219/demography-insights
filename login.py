import streamlit as st

# Dummy user credentials
users = {
    "admin": "admin123",
    "abc": "abc123",
    "xyz": "xyz123"
}

# Page configuration
st.set_page_config(page_title="Demografy Insight Login", layout="centered")


st.markdown("""
    <style>
    /* Target the form container to make its border rounded */
    [data-testid="stForm"] {
        border-radius: 32px !important; /* Matches your 'rounded-[32px]' reference */
        border: 1px solid #e5e7eb !important; /* Optional: light border for visibility */
        padding: 2rem !important;
        background-color: white !important;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1) !important;
    }
    </style>
    """, unsafe_allow_html=True)
with st.form("login form"):
    st.space("medium")
        
    # Center the content using columns
    col1, col2, col3 = st.columns([1, 7, 1])  # center column is wider
            
    with col2:

        col11, col12, col13 = st.columns([1, 2, 1])

        with col12:
            # place everything in the center column
            st.image("https://www.demografy.com.au/assets/logo-Ds8JU9Fb.svg", width=250)
            #st.title("🔐 :color[D]{foreground='#ad46ff'}emografy User Login")
        
        st.space("xxsmall")
        st.markdown('<p style="background-color: #ede9fe; color: #8b5cf6; display: inline-block; padding: 2px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 0.18em; text-transform: uppercase;">● Secure Portal</p>', unsafe_allow_html=True)
        st.header("Welcome Back")
        st.text("Log in to explore growth indicators, shortlist suburbs, and chat with Insight Chatbot.")

        st.space("xsmall")

        u_id = st.text_input("User ID", placeholder="Enter your User ID")

        st.space("xxsmall")

        st.markdown("""
    <style>
    /* 1. Base Button Styling */
    div.stFormSubmitButton > button {
        width: 100% !important;
        border-radius: 12px !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 500 !important;
        color: white !important;
        background: linear-gradient(#9b72f7 0%, #8b5cf6 100%) !important;
        border: none !important;
        box-shadow: 0 4px 6px 0 rgba(30, 7, 81, 0.12) !important;
        
        /* This handles the smoothness of the expansion */
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }

    /* 2. Expansion Hover Effect */
    div.stFormSubmitButton > button:hover {
        box-shadow: 0 8px 15px 0 rgba(30, 7, 81, 0.2) !important;
        
        /* Makes the button slightly larger */
        transform: scale(1.02) !important; 
        
        /* Expands the text slightly for a premium feel */
        letter-spacing: 0.5px !important;
    }
    
    /* 3. Active (Click) Effect */
    div.stFormSubmitButton > button:active {
        transform: scale(0.98) !important; /* Slight "press" effect when clicked */
    }
    </style>
    """, unsafe_allow_html=True)

        login1 = st.form_submit_button("Log in ->", use_container_width=True) 

        st.space("medium")

        if login1:
            if not user_id:
                st.warning("⚠️ Please fill in both username and password.")
            elif user_id in users:
                st.success(f"✅ Welcome User, {user_id}!")
                st.balloons()
            else:
                st.error("❌ Invalid username or password.")


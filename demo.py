import streamlit as st
import json
import os
from datetime import datetime, timedelta

# --- 1. CONFIG & DUMMY DATA ---
st.set_page_config(page_title="Demografy Insight", layout="centered")

USERS = {
    "admin": "admin123",
    "abc": "abc123",
    "xyz": "xyz123"
}
DATA_FILE = "user_database.json"

# --- 2. DATA PERSISTENCE FUNCTIONS ---
def load_db():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_db(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_user_data(username):
    db = load_db()
    now = datetime.now()
    
    if username not in db:
        db[username] = {
            "questions_asked": 0,
            "reset_time": now.isoformat(),
            "chat_history": []
        }
    
    user_data = db[username]
    reset_time = datetime.fromisoformat(user_data["reset_time"])
    
    # Reset limit if 24 hours have passed
    if now > reset_time + timedelta(hours=24):
        user_data["questions_asked"] = 0
        user_data["reset_time"] = now.isoformat()
        db[username] = user_data
        save_db(db)
        
    return db, user_data

# --- 3. SESSION STATE MANAGEMENT ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = None

# --- 4. LOGIN PAGE UI ---
if not st.session_state.logged_in:

    st.set_page_config(page_title="Demografy Insight Login", layout="centered")

    st.markdown("""
        <style>
        [data-testid="stForm"] {
            border-radius: 32px;
            border: 1px solid #e5e7eb;
            padding: 2rem;
            background-color: white;
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
        }
        </style>
        """, unsafe_allow_html=True)

    with st.form("login form"):
        st.space("medium")
            
        col1, col2, col3 = st.columns([1, 7, 1])  
                
        with col2:

            col11, col12, col13 = st.columns([1, 2, 1])

            with col12:

                st.image("https://www.demografy.com.au/assets/logo-Ds8JU9Fb.svg", width=250)
            
            st.space("xxsmall")
            st.markdown('<p style="background-color: #ede9fe; color: #8b5cf6; display: inline-block; padding: 2px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 0.18em; text-transform: uppercase;">● Secure Portal</p>', unsafe_allow_html=True)
            st.header("Welcome Back")
            st.text("Log in to explore growth indicators, shortlist suburbs, and chat with Insight Chatbot.")

            st.space("xsmall")

            input_id = st.text_input("User ID", placeholder="Enter your User ID")

            st.space("xxsmall")

            st.markdown("""
        <style>
        /* 1. Base Button Styling */
        div.stFormSubmitButton > button {
            width: 100%;
            border-radius: 12px;
            padding: 0.75rem 1.5rem;
            font-weight: 500;
            color: white;
            background: linear-gradient(#9b72f7 0%, #8b5cf6 100%);
            border: none;
            box-shadow: 0 4px 6px 0 rgba(30, 7, 81, 0.12);
            
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        div.stFormSubmitButton > button:hover {
            box-shadow: 0 8px 15px 0 rgba(30, 7, 81, 0.2);
            transform: scale(1.05); 
            letter-spacing: 0.6px;
        }
        
        div.stFormSubmitButton > button:active {
            transform: scale(0.98); 
        }
        </style>
        """, unsafe_allow_html=True)

            submit = st.form_submit_button("Log in ->", use_container_width=True) 

            st.space("medium")

        if submit:
            if input_id in USERS:
                st.session_state.logged_in = True
                st.session_state.current_user = input_id
                st.rerun()
            else:
                st.error("❌ Invalid User ID or Password")

# --- 5. CHATBOT PAGE UI (LOGGED IN) ---
else:
    username = st.session_state.current_user
    db, user_data = get_user_data(username)
    
    # Sidebar for logout and info
    with st.sidebar:
        st.title("User Profile")
        st.write(f"Logged in as: **{username}**")
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.current_user = None
            st.rerun()

    st.title("💬 Demografy Insight Chatbot")
    
    # Display Chat History
    for message in user_data["chat_history"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Limit Logic
    remaining = 3 - user_data["questions_asked"]
    
    if remaining > 0:
        if prompt := st.chat_input("Ask a question about suburb growth..."):
            # Update history locally and display
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Simple AI Response Simulation
            response = f"I've analysed the data for your query: '{prompt}'. Based on current trends, this area shows high growth potential."
            
            with st.chat_message("assistant"):
                st.markdown(response)

            # Update DB
            user_data["chat_history"].append({"role": "user", "content": prompt})
            user_data["chat_history"].append({"role": "assistant", "content": response})
            user_data["questions_asked"] += 1
            
            db[username] = user_data
            save_db(db)
            st.rerun()
    else:
        st.warning("⚠️ **Daily Limit Reached.** You have used your 3 questions for the next 24 hours.")
        next_reset = datetime.fromisoformat(user_data["reset_time"]) + timedelta(hours=24)
        st.info(f"Come back after: {next_reset.strftime('%Y-%m-%d %H:%M')}")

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


else:

        # --- 1. INITIALIZE DATA & LIMITS ---
    username = st.session_state.current_user
    db, user_data = get_user_data(username)
    
    TOTAL_LIMIT = 10 
    remaining = TOTAL_LIMIT - user_data["questions_asked"]

    # --- 2. DYNAMIC COLOR LOGIC FOR METRICS ---
    def get_status_color(rem):
        percent = (rem / TOTAL_LIMIT) * 100
        if percent > 70: return "#22c55e"   # Healthy Green
        if percent > 40: return "#f59e0b"   # Warning Orange
        if percent > 15: return "#ef4444"   # Danger Red
        return "#7f1d1d"                   # Critical Dark Red

    status_color = get_status_color(remaining)

    # --- 3. CUSTOM UI STYLING ---
    st.markdown(f"""
        <style>
        /* Sidebar Metric Card */
        .side-metric {{
            background: white;
            padding: 1rem;
            border-radius: 16px;
            border-left: 10px solid {status_color};
            border-right: 10px solid {status_color};
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
            margin-bottom: 1.2rem;
            text-align: center;
        }}
        .metric-label {{ color: #6b7280; font-size: 0.8rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; display:block; margin-bottom:4px; }}
        .metric-value {{ font-size: 1.2rem; font-weight: 800; color: {status_color}; display:block;}}
        
        /* Glossary Cards */
        .glossary-card {{
            background: white;
            padding: 1rem;
            border-radius: 12px;
            border: 1px solid #f3f4f6;
            margin-bottom: 0.75rem;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }}
        .glossary-term {{ color: #8b5cf6; font-weight: 700; font-size: 0.9rem; }}
        .glossary-desc {{ color: #4b5563; font-size: 0.8rem; line-height: 1.4; }}
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <style>
        /* Remove huge gaps at the edges of the screen */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 0rem;
            padding-left: 2rem;  
            padding-right: 2rem !important; /* Brings glossary closer to right edge */
            max-width: 100%;
        }
        
        /* Ensure the main app uses full width without forced centering */
        .stMainBlockContainer {
            width: 100% !important;
        }
        </style>
    """, unsafe_allow_html=True)
    # --- 4. SIDEBAR (User Profile, Metrics, & Controls) ---

    with st.sidebar:
        # 1. Branding & Animated Status
        st.image("https://www.demografy.com.au/assets/logo-Ds8JU9Fb.svg", width=200)
        
        used = user_data["questions_asked"]
        limit = TOTAL_LIMIT
        remaining = limit - used
        pct_used = int((used / limit) * 100)

        # Dynamic logic for colors
        if pct_used < 50: status_color = "#22c55e" # Green
        elif pct_used < 80: status_color = "#f59e0b" # Orange
        else: status_color = "#ef4444" # Red

        st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 10px; margin-top: 20px;">
                <div style="background: #ede9fe; color: #8b5cf6; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 0.1em;">
                    STANDARD RESEARCH TIER
                </div>
                <div style="width: 10px; height: 10px; background: {status_color}; border-radius: 50%; box-shadow: 0 0 12px {status_color}; animation: pulse 2s infinite;"></div>
            </div>
            <style>
                @keyframes pulse {{
                    0% {{ transform: scale(0.95); opacity: 1; }}
                    70% {{ transform: scale(1.1); opacity: 0.7; }}
                    100% {{ transform: scale(0.95); opacity: 1; }}
                }}
            </style>
        """, unsafe_allow_html=True)

        st.markdown(f"<h2 style='margin: 0; font-size: 24px; color: #1e1b4b;'>{username}</h2>", unsafe_allow_html=True)

        # 2. Premium Metric Card & Gradient Progress Bar
        st.markdown(f"""
            <div style="background: linear-gradient(180deg, #ffffff 0%, #faf5ff 100%); border: 1px solid #e9d5ff; padding: 22px; border-radius: 24px; margin-top: 20px; box-shadow: 0 10px 25px -5px rgba(139, 92, 246, 0.1);">
                <div style="display: flex; justify-content: space-between; align-items: baseline;">
                    <span style="color: #6b7280; font-weight: 600; font-size: 12px; text-transform: uppercase;">Portal Usage</span>
                    <span style="color: #8b5cf6; font-weight: 800; font-size: 24px;">{remaining}<small style="color: #a78bfa; font-size: 14px;">/{limit}</small></span>
                </div>
                <div style="background: #f3f4f6; border-radius: 12px; height: 10px; margin-top: 15px; overflow: hidden;">
                    <div style="background: linear-gradient(90deg, #8b5cf6 0%, #d8b4fe {pct_used}%, #f3f4f6 {pct_used}%); height: 100%; transition: width 0.8s ease;"></div>
                </div>
                <div style="display: flex; justify-content: space-between; margin-top: 8px;">
                    <small style="color: #94a3b8;">{pct_used}% exhausted</small>
                    <small style="color: #94a3b8;">{remaining} left</small>
                </div>
            </div>
        """, unsafe_allow_html=True)

        # 3. High-Visibility Warning (The "Unmissable" Box)
        if pct_used >= 80 and remaining > 0:
            st.markdown(f"""
                <div style="background: #fff1f2; border: 2px solid #fb7185; padding: 16px; border-radius: 16px; margin-top: 20px; position: relative; overflow: hidden;">
                    <div style="position: absolute; top: 0; left: 0; width: 6px; height: 100%; background: #e11d48;"></div>
                    <p style="margin: 0; color: #9f1239; font-weight: 700; font-size: 14px;">⚠️ Action Required</p>
                    <p style="margin: 4px 0 0 0; color: #be123c; font-size: 12px; line-height: 1.4;">
                        You have used <b>{used} of {limit}</b> questions. Your standard research tier credits are nearly exhausted. 
                        <b>Reset:</b> 24h from last login.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        elif remaining == 0:
            st.markdown("""
                <div style="background: #1e1b4b; padding: 16px; border-radius: 16px; margin-top: 20px; text-align: center;">
                    <p style="margin: 0; color: #d8b4fe; font-weight: 700; font-size: 14px;">ACCESS LOCKED</p>
                    <p style="margin: 4px 0 0 0; color: #a5b4fc; font-size: 11px;">Limit reached. Please wait for the daily reset.</p>
                </div>
            """, unsafe_allow_html=True)

        st.divider()

        # --- 3. HIGH-READABILITY UPGRADE CARD ---
        st.markdown("""
            <div style="background-color: #ffffff; 
                        padding: 16px; 
                        border-radius: 12px; 
                        border: 1px solid #ddd6fe; 
                        border-left: 5px solid #8b5cf6;
                        margin-top: 20px;
                        box-shadow: 0 2px 4px rgba(0,0,0,0.05);">
                <p style="margin: 0; font-size: 14px; color: #1e1b4b; font-weight: 800;">
                    🚀 Upgrade to Premium
                </p>
                <div style="margin: 8px 0; height: 1px; background-color: #f3f4f6;"></div>
                <p style="margin: 0; font-size: 12px; color: #4b5563; line-height: 1.5;">
                    Unlock <b>unlimited queries</b>, CSV data exports, and priority suburb analysis.
                </p>
                <p style="margin-top: 10px; font-size: 13px; color: #7c3aed; font-weight: 700;">
                    Contact support to upgrade →
                </p>
            </div>
        """, unsafe_allow_html=True)


        st.space("medium")



        # 5. Sidebar Buttons
        if st.button("🗑️ Clear History", use_container_width=True):
            user_data["chat_history"] = []
            db[username] = user_data
            save_db(db)
            st.rerun()
            
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.rerun()

 

   # --- 5. MAIN CONTENT LAYOUT ---
    chat_col, spacer, glossary_col = st.columns([3.5,0.2, 1.3], gap=None)

    with chat_col:
        st.title("💬 Demography Insight Chatbot")
        st.markdown("Your AI assistant for Australian demographic and property trends.")
        
        # Scrollable Chat History
        chat_container = st.container(height=600, border=True)
        with chat_container:
            if not user_data["chat_history"]:
                st.info("👋 The chat is empty. Ask me about suburb growth, yields, or demographics!")
            else:
                for msg in user_data["chat_history"]:
                    with st.chat_message(msg["role"]):
                        st.markdown(msg["content"])

        # Chat Input Area
        if remaining > 0:
            if prompt := st.chat_input("Ask about a suburb (e.g., 'Growth in New South Wales')..."):
                # Append User Message
                user_data["chat_history"].append({"role": "user", "content": prompt})
                
                # Bot Response logic
                with st.spinner("Analyzing market data..."):
                    response = f"Analysis for **{prompt}**: Current indicators show a positive trend in this region for the upcoming quarter. Yields remain stable compared to the state average."
                    user_data["chat_history"].append({"role": "assistant", "content": response})
                
                # Update DB
                user_data["questions_asked"] += 1
                db[username] = user_data
                save_db(db)
                st.rerun()
        else:
            st.error("🚫 **Daily limit reached.** You have used your 10 queries for today.")
            st.info("You can still view your chat history above, or return after the 24-hour reset.")

    with glossary_col:
        st.markdown("### 🛠️ Resources")
        
        # 1. Demo Queries (Interactive!)
        with st.expander("💡 Demo Questions", expanded=True):
            st.caption("Copy and edit these question in chat to save credits:")
            demo_queries = [
                "Top 5 growth suburbs in Sydney",
                "What is the vacancy rate in Brisbane?",
                "Median house price in Melbourne 2024",
                "High yield suburbs for units"
            ]
            # Displaying demo queries as code blocks makes them easy to copy-paste
            for query in demo_queries:
                st.code(query, language=None)

        # 2. Collapsible Glossary
        with st.expander("📚 Glossary"):
            glossary = {
                "Yield": "Annual rental income / Property value.",
                "Vacancy Rate": "Percentage of unoccupied rentals.",
                "Capital Growth": "Increase in property value over time."
            }
            for term, desc in glossary.items():
                st.markdown(f"**{term}**: {desc}")

        # 3. Pro-Tip Card (Static)
        st.markdown("""
            <div style="background: #ede9fe; padding: 12px; border-radius: 10px; border: 1px solid #8b5cf6;">
                <small style="color: #8b5cf6; font-weight: 700;">PRO TIP</small><br>
                <span style="font-size: 0.8rem; color: #4c1d95;">Ask about specific <b>Suburbs and Index</b> for more accurate yield data.</span>
            </div>
        """, unsafe_allow_html=True)
        

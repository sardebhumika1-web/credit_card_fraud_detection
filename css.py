# LOGIN BACKGROUND
import base64
import streamlit as st

def set_login_bg():
    with open("login_bg.png", "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>
    /* Background */
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}
    /* REMOVE ALL MARGINS & PADDING */
.block-container {{
    padding-top: 0rem;
    padding-bottom: 0rem;
    padding-left: 0rem;
    padding-right: 0rem;
}}

/* Remove top space (header gap) */
header {{
    visibility: hidden;
}}

/* Remove default margin */
[data-testid="stAppViewContainer"] > .main {{
    padding: 0rem;
}}

    /* Center Panel */
    .login-box {{
    padding: 30px;
    border-radius: 15px;
    text-align: center;
}} 

    
    /* Inputs */
    .stTextInput input {{
        background-color: rgba(255,255,255,0.9);
        border-radius: 8px;
    }}

    /* Button */
    .stButton button {{
        width: 100%;
        border-radius: 8px;
        background-color: #4CAF50;
        color: white;
    }}
    </style>
    """, unsafe_allow_html=True)


    
#  MAIN APP BACKGROUND
def set_main_bg():
    with open("backbank.jpg", "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    .block-container {{
    padding-top: 0rem;
    padding-bottom: 0rem;
    padding-left: 0rem;
    padding-right: 0rem;
}}

/* Remove top space (header gap) */
header {{
    visibility: hidden;
}}

/* Remove default margin */
[data-testid="stAppViewContainer"] > .main {{
    padding: 0rem;
}}


    /* Main container styling */
    .main-container {{
        padding: 20px;
        border-radius: 15px;
        background: rgba(255,255,255,0.85);
    }}
    </style>
    """, unsafe_allow_html=True)
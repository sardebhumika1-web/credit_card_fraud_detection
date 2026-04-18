import streamlit as st
from db import verify_user, add_user
from css import set_login_bg

# ---------------- LOGIN ----------------
def login_page():
    set_login_bg()

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)

        st.markdown("## 🔐 Login")
        
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if verify_user(username, password):
                # ✅ store username
                st.session_state["username"] = username
                st.session_state["logged_in"] = True

                st.success("Login Successful ✅")
                st.rerun()
            else:
                st.error("Invalid Username or Password")
        st.markdown(
    "<p style='color:red; text-align:center;'>"
    "Don't have an account? Please sign up for further process."
    "</p>",
    unsafe_allow_html=True
)
        if st.button("Create Account"):
            st.session_state["page"] = "signup"
            st.rerun()
        

        st.markdown('</div>', unsafe_allow_html=True)


# ---------------- SIGNUP ----------------
def signup_page():
    set_login_bg()

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)

        st.markdown("## 📝 Sign Up")

        username = st.text_input("New Username")
        password = st.text_input("New Password", type="password")

        if st.button("Sign Up"):
            if username == "" or password == "":
                st.warning("Fill all fields")
            else:
                success = add_user(username, password)

                if success:
                    st.success("Account Created ✅")
                    st.session_state["page"] = "login"
                    st.rerun()
                else:
                    st.error("Username already exists")

        if st.button("Back to Login"):
            st.session_state["page"] = "login"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)
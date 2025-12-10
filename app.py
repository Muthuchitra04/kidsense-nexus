import streamlit as st
from utils.auth import login_user, create_user
from config.db_config import init_database

# Initialize database on first run
init_database()

# Page configuration
st.set_page_config(
    page_title="KidSense Nexus",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #FF6B6B;
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 1rem;
    }
    .sub-title {
        text-align: center;
        color: #4ECDC4;
        font-size: 1.3rem;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FF6B6B;
        color: white;
        border-radius: 10px;
        padding: 0.5rem;
        font-size: 1.1rem;
        border: none;
    }
    .stButton>button:hover {
        background-color: #FF5252;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'user_email' not in st.session_state:
    st.session_state.user_email = None

# Main function
def main():
    if st.session_state.logged_in:
        # Redirect to dashboard
        st.switch_page("pages/1_📘_Dashboard.py")
    else:
        show_auth_page()

def show_auth_page():
    st.markdown('<div class="main-title">🧠KidSense Nexus</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">Helping Kids Learn Better, One Step at a Time</div>', unsafe_allow_html=True)
    
    # Create tabs for Login and Signup
    tab1, tab2 = st.tabs(["🔑 Login", "📝 Sign Up"])
    
    with tab1:
        show_login()
    
    with tab2:
        show_signup()

def show_login():
    st.subheader("Welcome Back! 👋")
    
    with st.form("login_form"):
        email = st.text_input("📧 Email", placeholder="Enter your email")
        password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
        submit = st.form_submit_button("Login")
        
        if submit:
            if not email or not password:
                st.error("Please fill in all fields")
            else:
                success, result = login_user(email, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.user_id = result['id']
                    st.session_state.user_email = result['email']
                    st.success("Login successful! Redirecting...")
                    st.rerun()
                else:
                    st.error(f"Login failed: {result}")

def show_signup():
    st.subheader("Create New Account 🎉")
    
    with st.form("signup_form"):
        email = st.text_input("📧 Email", placeholder="Enter your email")
        password = st.text_input("🔒 Password", type="password", placeholder="Create a password")
        confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Confirm your password")
        submit = st.form_submit_button("Sign Up")
        
        if submit:
            if not email or not password or not confirm_password:
                st.error("Please fill in all fields")
            elif password != confirm_password:
                st.error("Passwords do not match")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters")
            else:
                success, result = create_user(email, password)
                if success:
                    st.success("Account created successfully! Please login.")
                else:
                    st.error(f"Signup failed: {result}")

if __name__ == "__main__":
    main()
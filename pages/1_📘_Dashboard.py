import streamlit as st

# Check if user is logged in
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="KidSense Nexus Dashboard", page_icon="🧠", layout="wide")

# Custom CSS - Perfect equal sizing and alignment
st.markdown("""
<style>
    /* Main container styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Title styling */
    .dashboard-title {
        text-align: center;
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Make all buttons equal height and width */
    div[data-testid="column"] {
        display: flex;
        flex-direction: column;
    }
    
    div[data-testid="column"] > div {
        flex: 1;
    }
    
    /* Button styling */
    .stButton > button {
        width: 100% !important;
        height: 180px !important;
        white-space: pre-wrap !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 12px !important;
        border: 2px solid #e0e0e0 !important;
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%) !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
        transition: all 0.3s ease !important;
        padding: 1.5rem !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        text-align: center !important;
        color: #2c3e50 !important;
        line-height: 1.5 !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-5px) !important;
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2) !important;
        border-color: #667eea !important;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
    }
    
    /* Metric styling */
    div[data-testid="stMetricValue"] {
        font-size: 1.5rem !important;
        font-weight: bold !important;
    }
    
    /* Remove extra padding */
    .element-container {
        margin-bottom: 0 !important;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🧠 KidSense Nexus")
    st.write(f"👤 **User:** {st.session_state.user_email}")
    st.divider()
    
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user_id = None
        st.session_state.user_email = None
        st.switch_page("app.py")

# Main Dashboard Title
st.markdown('<div class="dashboard-title">🎯 Welcome to KidSense Nexus Dashboard</div>', unsafe_allow_html=True)

st.write("### 🚀 Choose a Feature:")
st.write("")  # Add spacing

# ROW 1 - 4 equal cards
col1, col2, col3, col4 = st.columns(4, gap="medium")

with col1:
    if st.button("🧠\n\nLearning Difficulty\nDetector\n\nDetect learning challenges", key="btn1"):
        st.switch_page("pages/2_🧠_Learning_Difficulty_Detector.py")

with col2:
    if st.button("💡\n\nSmart Study\nTips\n\nGet personalized advice", key="btn2"):
        st.switch_page("pages/3_💡_Smart_Study_Tips.py")

with col3:
    if st.button("👨‍👩‍👧\n\nParent\nInsights\n\nUnderstand your child", key="btn3"):
        st.switch_page("pages/4_👨👩👧_Parent_Insights.py")

with col4:
    if st.button("🍎\n\nHealthy Food\nAdvisor\n\nCheck food health", key="btn4"):
        st.switch_page("pages/5_🍎_Healthy_Food_Advisor.py")

st.write("")  # Add spacing between rows

# ROW 2 - 4 equal cards
col5, col6, col7, col8 = st.columns(4, gap="medium")

with col5:
    if st.button("🥗\n\nKids Recipe\nPlanner\n\nPlan healthy meals", key="btn5"):
        st.switch_page("pages/6_🥗_Kids_Recipe_Planner.py")

with col6:
    if st.button("🎮\n\nKids Mini\nGames\n\nPlay educational games", key="btn6"):
        st.switch_page("pages/7_🎮_Kids_Mini_Games.py")

with col7:
    if st.button("📚\n\nStory\nGenerator\n\nCreate emotion stories", key="btn7"):
        st.switch_page("pages/8_📚_Emotion_Story_Generator.py")

with col8:
    if st.button("📊\n\nHistory\n\nView past activities", key="btn8"):
        st.switch_page("pages/9_📊_History.py")

st.divider()
st.info("👆 **Click any card above to access that feature!**")

# Quick stats
st.write("### 📈 Quick Overview")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Features", "8", "All Active ✅")

with col2:
    st.metric("AI Powered", "5", "Advanced 🚀")

with col3:
    st.metric("Languages", "2", "English + Tamil 🌐")

with col4:
    st.metric("Status", "Active", "Logged In ✅")
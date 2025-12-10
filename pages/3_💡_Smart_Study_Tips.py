import streamlit as st
from utils.tips_generator import get_random_tips, get_tips_by_difficulty, generate_study_schedule
from utils.auth import get_user_children
from utils.history_manager import save_to_history

# Check login
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Smart Study Tips", page_icon="💡", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .tip-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: #FFFFFF;
        border-left: 6px solid #FF9800;
        margin: 0.8rem 0;
        font-size: 1.15rem;
        color: #333333;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .tip-card strong {
        color: #FF6B6B;
    }
    .motivation-box {
        padding: 2rem;
        border-radius: 15px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        text-align: center;
        font-size: 1.4rem;
        font-weight: bold;
        color: white;
        margin: 1.5rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
    }
    .schedule-box {
        padding: 1.5rem;
        border-radius: 12px;
        background: #FFFFFF;
        border: 3px solid #9C27B0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .schedule-box h3 {
        color: #9C27B0;
        margin-bottom: 1rem;
    }
    .schedule-box p {
        color: #333333;
        font-size: 1.1rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🧠 KidCare+ AI")
    st.write(f"👤 {st.session_state.user_email}")
    if st.button("🏠 Back to Dashboard"):
        st.switch_page("pages/1_📘_Dashboard.py")

# Main content
st.title("💡 Smart Study Tips Generator")
st.write("### Get personalized study advice! 📚")

# Get children
children = get_user_children(st.session_state.user_id)

if not children:
    st.warning("👶 Please add a child profile first from the Dashboard!")
    st.stop()

# Select child
child_options = {f"{c['name']} (Age {c['age']})": c for c in children}
selected_child_name = st.selectbox("Select Child", list(child_options.keys()))
selected_child = child_options[selected_child_name]

st.divider()

# Two options: By subject or by difficulty
tab1, tab2 = st.tabs(["📖 By Subject", "🎯 By Learning Challenge"])

with tab1:
    st.write("### Choose a Subject:")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📐 Math", use_container_width=True):
            st.session_state.selected_subject = "Math"
    
    with col2:
        if st.button("🔬 Science", use_container_width=True):
            st.session_state.selected_subject = "Science"
    
    with col3:
        if st.button("📝 English", use_container_width=True):
            st.session_state.selected_subject = "English"
    
    with col4:
        if st.button("🏛️ History", use_container_width=True):
            st.session_state.selected_subject = "History"
    
    col5, col6, col7 = st.columns(3)
    
    with col5:
        if st.button("🧠 Memory", use_container_width=True):
            st.session_state.selected_subject = "Memory"
    
    with col6:
        if st.button("🎯 Focus", use_container_width=True):
            st.session_state.selected_subject = "Focus"
    
    with col7:
        if st.button("💪 Confidence", use_container_width=True):
            st.session_state.selected_subject = "Confidence"
    
    # Display tips if subject selected
    if 'selected_subject' in st.session_state:
        subject = st.session_state.selected_subject
        
        st.success(f"✨ Showing tips for: **{subject}**")
        st.divider()
        
        tips, motivation, duration = get_random_tips(subject, count=6)
        
        # Display tips with better formatting
        st.write("### 📚 Your Personalized Study Tips:")
        for i, tip in enumerate(tips, 1):
            st.markdown(f'<div class="tip-card"><strong>💡 Tip {i}:</strong> {tip}</div>', unsafe_allow_html=True)
        
        st.divider()
        
        # Motivation
        st.markdown(f'<div class="motivation-box">{motivation}</div>', unsafe_allow_html=True)
        
        # Study duration
        st.info(f"⏰ **Recommended Study Time:** {duration}")
        
        # AUTO-SAVE
        save_to_history(
            selected_child['id'],
            "study_tips",
            {"subject": subject},
            {"tips": tips, "motivation": motivation}
        )
        
        st.caption("💾 Tips automatically saved to history")
        
        # Refresh button
        col1, col2 = st.columns([1, 3])
        with col1:
            if st.button("🔄 Get New Tips"):
                st.rerun()

with tab2:
    st.write("### Select Your Challenge:")
    
    difficulties = [
        "Math Difficulty",
        "Reading Difficulty",
        "Memory Issues",
        "Lack of Focus",
        "Low Confidence",
        "Confusion",
        "Stress",
        "Overthinking"
    ]
    
    selected_difficulty = st.selectbox("What are you struggling with?", difficulties)
    
    if st.button("🔍 Get Tips", type="primary"):
        st.success(f"✨ Showing tips for: **{selected_difficulty}**")
        st.divider()
        
        tips, motivation, duration = get_tips_by_difficulty(selected_difficulty)
        
        # Display tips
        st.write("### 🎯 Your Personalized Tips:")
        for i, tip in enumerate(tips, 1):
            st.markdown(f'<div class="tip-card"><strong>💡 Tip {i}:</strong> {tip}</div>', unsafe_allow_html=True)
        
        st.divider()
        
        # Motivation
        st.markdown(f'<div class="motivation-box">{motivation}</div>', unsafe_allow_html=True)
        
        # Study duration
        st.info(f"⏰ **Recommended Study Time:** {duration}")
        
        # AUTO-SAVE
        save_to_history(
            selected_child['id'],
            "study_tips",
            {"difficulty": selected_difficulty},
            {"tips": tips, "motivation": motivation}
        )
        
        st.caption("💾 Tips automatically saved to history")

# Study schedule
st.divider()
st.write("## 📅 Personalized Study Schedule")

schedule = generate_study_schedule(selected_child['age'])

st.markdown(f"""
<div class="schedule-box">
    <h3>📚 Study Schedule for {selected_child['name']} (Age {selected_child['age']})</h3>
    <p>⏱️ <strong>Session Length:</strong> {schedule['session_length']}</p>
    <p>☕ <strong>Break Length:</strong> {schedule['break_length']}</p>
    <p>📚 <strong>Sessions Per Day:</strong> {schedule['total_sessions']}</p>
    <p>🕐 <strong>Best Time:</strong> {schedule['best_time']}</p>
</div>
""", unsafe_allow_html=True)

st.divider()
st.info("💡 **Tip:** Click subject buttons multiple times to get different random tips!")
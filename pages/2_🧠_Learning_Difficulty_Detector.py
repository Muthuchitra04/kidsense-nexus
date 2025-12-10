import streamlit as st
from utils.difficulty_detector import detect_difficulty, generate_tasks
from utils.history_manager import save_to_history
from utils.auth import get_user_children, add_child

# Check login
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Learning Difficulty Detector", page_icon="🧠", layout="wide")

# Custom CSS
# Custom CSS
st.markdown("""
<style>
    .result-box {
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    .advice-box {
        padding: 1.5rem;
        border-radius: 10px;
        background: #FFF9C4;
        border-left: 5px solid #FFC107;
        margin: 1rem 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.15);
    }
    .advice-box h3 {
        color: #F57F17;
        margin-top: 0;
    }
    .advice-box p {
        color: #333333;
        font-weight: 500;
    }
    .parent-box {
        padding: 1.5rem;
        border-radius: 10px;
        background: #B3E5FC;
        border-left: 5px solid #0288D1;
        margin: 1rem 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.15);
    }
    .parent-box h3 {
        color: #01579B;
        margin-top: 0;
    }
    .parent-box p {
        color: #263238;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🧠 KidCare+ AI")
    st.write(f"👤 **User:** {st.session_state.user_email}")
    if st.button("🏠 Back to Dashboard"):
        st.switch_page("pages/1_📘_Dashboard.py")

# Main content
st.title("🧠 Learning Difficulty Detector")
st.write("### Tell us what you're struggling with, and we'll help! 💪")

# Get or create child profile
children = get_user_children(st.session_state.user_id)

if not children:
    st.info("👶 First, let's add your child's profile:")
    with st.form("add_child_form"):
        child_name = st.text_input("Child's Name", placeholder="e.g., Alex")
        child_age = st.number_input("Age", min_value=5, max_value=18, value=10)
        child_grade = st.text_input("Grade (optional)", placeholder="e.g., 5th")
        submit = st.form_submit_button("Add Child")
        
        if submit and child_name:
            success, child_id = add_child(st.session_state.user_id, child_name, child_age, child_grade)
            if success:
                st.success(f"✅ {child_name}'s profile added!")
                st.rerun()
else:
    # Select child
    child_options = {f"{c['name']} (Age {c['age']})": c['id'] for c in children}
    selected_child = st.selectbox("Select Child", list(child_options.keys()))
    child_id = child_options[selected_child]
    
    st.divider()
    
    # Input area
    st.write("### 📝 Describe your challenge:")
    user_input = st.text_area(
        "What are you finding difficult?",
        placeholder="Example: I don't understand how to solve math word problems. I get confused with the numbers...",
        height=150
    )
    
    col1, col2 = st.columns([1, 4])
    with col1:
        analyze_button = st.button("🔍 Analyze", type="primary", use_container_width=True)
    
    if analyze_button and user_input:
        with st.spinner("Analyzing..."):
            difficulty, confidence, advice, parent_tip = detect_difficulty(user_input)
            
            if difficulty:
                # Display results
                st.markdown(f"""
                <div class="result-box">
                    <h2>📊 Detected Difficulty</h2>
                    <h1>{difficulty}</h1>
                    <p>Confidence: {confidence}%</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Kid's advice
                st.markdown(f"""
                <div class="advice-box">
                    <h3>💡 Advice for You:</h3>
                    <p style="font-size: 1.2rem; color: #333;">{advice}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Actionable tasks
                tasks = generate_tasks(difficulty)
                st.write("### ✅ Try These Small Tasks:")
                for i, task in enumerate(tasks, 1):
                    st.success(f"{i}. {task}")
                
                # Parent tip
                st.markdown(f"""
                <div class="parent-box">
                    <h3>👨‍👩‍👧 Note for Parents:</h3>
                    <p style="font-size: 1.1rem; color: #333;">{parent_tip}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # AUTO-SAVE to history (no button needed)
                save_to_history(
                    child_id,
                    "difficulty_detection",
                    {"input": user_input},
                    {
                        "difficulty": difficulty,
                        "confidence": confidence,
                        "advice": advice,
                        "parent_tip": parent_tip
                    }
                )
                
                st.caption("💾 Analysis automatically saved to history")
import streamlit as st
from utils.food_advisor import analyze_food_text, get_healthy_alternatives
from utils.auth import get_user_children
from utils.history_manager import save_to_history

# Check login
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Healthy Food Advisor", page_icon="🍎", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .food-result {
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 1.5rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .food-result h1 {
        margin: 0;
        font-size: 4rem;
    }
    .food-result h2 {
        margin: 0.5rem 0;
    }
    .advice-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: #FFFFFF;
        border-left: 6px solid #4CAF50;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .alternative-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: #E8F5E9;
        border-left: 6px solid #4CAF50;
        margin: 1rem 0;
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
st.title("🍎 Healthy Food Advisor")
st.write("### Check if your food is healthy! 🥗")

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

# Input method
st.write("### 🍽️ What did you eat?")

food_input = st.text_area(
    "Describe your food/snack:",
    placeholder="Example: I ate chips and soda\nExample: I had an apple and some carrots",
    height=120
)

col1, col2 = st.columns([1, 3])
with col1:
    analyze_btn = st.button("🔍 Check Health", type="primary", use_container_width=True)

if analyze_btn and food_input:
    with st.spinner("Analyzing your food..."):
        category, rating, emoji, color, advice, benefits = analyze_food_text(food_input)
        
        if category:
            # Display result
            st.markdown(f"""
            <div class="food-result" style="background-color: {color}; color: white;">
                <h1>{emoji}</h1>
                <h2>{rating}</h2>
            </div>
            """, unsafe_allow_html=True)
            
            # Advice
            st.markdown(f"""
            <div class="advice-card">
                <h3>💡 Advice:</h3>
                <p style="font-size: 1.2rem; color: #333;">{advice}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Benefits/Info
            st.info(f"ℹ️ **Health Info:** {benefits}")
            
            # If unhealthy, suggest alternatives
            if category == "unhealthy":
                st.divider()
                st.write("### 🌟 Try These Healthier Options:")
                alternative = get_healthy_alternatives(food_input)
                st.markdown(f"""
                <div class="alternative-card">
                    <h4>Instead of what you ate, try:</h4>
                    <p style="font-size: 1.15rem; color: #2E7D32;">{alternative}</p>
                </div>
                """, unsafe_allow_html=True)
            
            # Educational message
            st.divider()
            st.success("🎓 **Remember:** Eating healthy helps you think better, study longer, and feel great!")
            
            # AUTO-SAVE to history
            save_to_history(
                selected_child['id'],
                "food_analysis",
                {"food": food_input},
                {
                    "category": category,
                    "rating": rating,
                    "advice": advice
                }
            )
            
            st.caption("💾 Analysis automatically saved to history")

# Quick reference
st.divider()
st.write("## 📚 Food Guide for Kids")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("""
    **🌟 Always Great:**
    - Fresh fruits
    - Vegetables
    - Whole grains
    - Lean proteins
    - Water
    """)

with col2:
    st.warning("""
    **⚠️ Sometimes Okay:**
    - Bread & pasta
    - Cheese
    - Pancakes
    - Homemade treats
    """)

with col3:
    st.error("""
    **❌ Limit These:**
    - Chips & candy
    - Soda
    - Fried foods
    - Junk food
    """)

st.divider()
st.info("💡 **Tip:** Balance is key! It's okay to have treats sometimes!")
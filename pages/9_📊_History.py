import streamlit as st
from utils.auth import get_user_children
from utils.history_manager import get_history
from collections import Counter
from datetime import datetime
import json

if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="History", page_icon="📊", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .stat-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🧠 KidCare+ AI")
    st.write(f"👤 {st.session_state.user_email}")
    if st.button("🏠 Back to Dashboard", use_container_width=True):
        st.switch_page("pages/1_📘_Dashboard.py")

# Main content
st.title("📊 Activity History")
st.write("### View your child's learning journey! 📚")

# Get children
children = get_user_children(st.session_state.user_id)
if not children:
    st.warning("👶 Add a child profile first!")
    st.stop()

# Select child
child_opts = {f"{c['name']} (Age {c['age']})": c for c in children}
sel_name = st.selectbox("Select Child", list(child_opts.keys()))
sel_child = child_opts[sel_name]

st.divider()

# Get history
history = get_history(sel_child['id'])

if not history:
    st.info("📝 No activities recorded yet. Start using features to build history!")
    st.stop()

# Activity icons and colors
activity_icons = {
    "difficulty_detection": "🧠",
    "study_tips": "💡",
    "food_analysis": "🍎",
    "saved_recipe": "🥗",
    "story_generated": "📚"
}

# Statistics
st.write("## 📈 Overview")

col1, col2, col3, col4 = st.columns(4)

activity_counts = Counter([h['activity_type'] for h in history])

with col1:
    st.markdown(f"""
    <div class="stat-card">
        <h1>{len(history)}</h1>
        <p>Total Activities</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    difficulty_count = activity_counts.get('difficulty_detection', 0)
    st.markdown(f"""
    <div class="stat-card">
        <h1>{difficulty_count}</h1>
        <p>Learning Checks</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    story_count = activity_counts.get('story_generated', 0)
    st.markdown(f"""
    <div class="stat-card">
        <h1>{story_count}</h1>
        <p>Stories</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    dates = [datetime.fromisoformat(h['created_at'].replace('Z', '+00:00')).date() for h in history]
    unique_days = len(set(dates))
    st.markdown(f"""
    <div class="stat-card">
        <h1>{unique_days}</h1>
        <p>Days Active</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Filter
st.write("## 🔍 Filter History")
filter_type = st.selectbox(
    "Filter by Activity Type:",
    ["All"] + list(set([h['activity_type'] for h in history]))
)

filtered_history = history if filter_type == "All" else [h for h in history if h['activity_type'] == filter_type]

st.divider()

# Display history
st.write(f"## 📚 Activity Timeline ({len(filtered_history)} items)")

for item in filtered_history:
    activity_type = item['activity_type']
    icon = activity_icons.get(activity_type, "📌")
    readable_type = activity_type.replace('_', ' ').title()
    date = datetime.fromisoformat(item['created_at'].replace('Z', '+00:00'))
    formatted_date = date.strftime("%B %d, %Y at %I:%M %p")
    
    with st.expander(f"{icon} {readable_type} - {formatted_date}"):
        
        if activity_type == "difficulty_detection":
            result = item['result']
            st.markdown(f"**Detected:** {result.get('difficulty', 'N/A')}")
            st.markdown(f"**Confidence:** {result.get('confidence', 0)}%")
            st.info(f"**Advice:** {result.get('advice', 'N/A')}")
        
        elif activity_type == "study_tips":
            result = item['result']
            if 'tips' in result:
                st.write("**Tips:**")
                for i, tip in enumerate(result['tips'], 1):
                    st.write(f"{i}. {tip}")
        
        elif activity_type == "food_analysis":
            result = item['result']
            st.markdown(f"**Category:** {result.get('category', 'N/A')}")
            st.markdown(f"**Rating:** {result.get('rating', 'N/A')}")
        
        elif activity_type == "story_generated":
            data = item['activity_data']
            st.markdown(f"**Title:** {data.get('title', 'Story')}")
            st.markdown(f"**Emotion:** {data.get('emotion', 'N/A')}")
            st.markdown(f"**Language:** {data.get('language', 'english').title()}")
            
            if st.button(f"View Story", key=f"view_{item['id']}"):
                st.session_state.full_story = item['result']['story']
                st.session_state.story_language = data.get('language', 'english')
                st.switch_page("pages/10_Story_Reading.py")
        
        else:
            st.json(item['result'])

st.success("💡 **Tip:** All activities are automatically saved - no manual saving needed!")
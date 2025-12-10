import streamlit as st
from utils.auth import get_user_children
from utils.history_manager import get_history
import json
from collections import Counter
from datetime import datetime, timedelta

# Check login
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Parent Insights", page_icon="👨‍👩‍👧", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .insight-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: #E8F5E9;
        border-left: 6px solid #4CAF50;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .insight-card h3 {
        color: #2E7D32;
        margin-bottom: 0.5rem;
    }
    .insight-card p {
        color: #1B5E20;
        font-size: 1.1rem;
    }
    .warning-card {
        padding: 1.5rem;
        border-radius: 12px;
        background: #FFF3E0;
        border-left: 6px solid #FF9800;
        margin: 1rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .warning-card h4 {
        color: #E65100;
        margin-top: 0;
    }
    .warning-card p, .warning-card ul {
        color: #424242;
    }
    .stat-box {
        padding: 1.5rem;
        border-radius: 12px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
    }
    .stat-box h2 {
        margin: 0;
        font-size: 2.5rem;
    }
    .stat-box p {
        margin: 0.5rem 0 0 0;
        font-size: 1rem;
    }
    .recommendation {
        padding: 1rem;
        background: #C8E6C9;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #4CAF50;
        color: #1B5E20;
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
st.title("👨‍👩‍👧 Parent Insights Panel")
st.write("### Understanding Your Child's Learning Journey 📊")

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

# Get history
history = get_history(selected_child['id'])

if not history:
    st.info("📝 No activity recorded yet. Start using the Learning Difficulty Detector to generate insights!")
    st.stop()

# Analyze history
difficulty_detections = [h for h in history if h['activity_type'] == 'difficulty_detection']
study_tips = [h for h in history if h['activity_type'] == 'study_tips']

# Quick Stats
st.write("## 📊 Quick Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="stat-box">
        <h2>{len(history)}</h2>
        <p>Total Activities</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stat-box">
        <h2>{len(difficulty_detections)}</h2>
        <p>Difficulty Checks</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-box">
        <h2>{len(study_tips)}</h2>
        <p>Study Sessions</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    # Get recent activity (last 7 days)
    week_ago = datetime.now() - timedelta(days=7)
    recent = [h for h in history if datetime.fromisoformat(h['created_at'].replace('Z', '+00:00')).replace(tzinfo=None) > week_ago]
    st.markdown(f"""
    <div class="stat-box">
        <h2>{len(recent)}</h2>
        <p>This Week</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Difficulty Analysis
if difficulty_detections:
    st.write("## 🧠 Learning Difficulty Analysis")
    
    # Extract all detected difficulties
    difficulties = [d['result']['difficulty'] for d in difficulty_detections]
    difficulty_counts = Counter(difficulties)
    
    # Most common difficulty
    most_common = difficulty_counts.most_common(1)[0]
    
    st.markdown(f"""
    <div class="insight-card">
        <h3>🎯 Primary Challenge</h3>
        <p style="font-size: 1.3rem; color: #333;"><strong>{most_common[0]}</strong></p>
        <p style="color: #666;">Detected {most_common[1]} time(s)</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Show all difficulties
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("### 📋 All Detected Difficulties:")
        for difficulty, count in difficulty_counts.most_common():
            st.info(f"**{difficulty}**: {count} time(s)")
    
    with col2:
        st.write("### 📈 Trend Chart:")
        st.bar_chart(difficulty_counts)
    
    st.divider()
    
    # Recommendations based on most common difficulty
    st.write("## 💡 Parent Recommendations")
    
    recommendations = {
        "Math Difficulty": [
            "Use hands-on materials like blocks or coins for math problems",
            "Practice mental math for 5-10 minutes daily",
            "Break complex problems into smaller, manageable steps",
            "Celebrate small wins to build confidence",
            "Consider educational math apps or games"
        ],
        "Reading Difficulty": [
            "Read together for 15-20 minutes before bedtime",
            "Let your child choose books they're interested in",
            "Point to words while reading to improve tracking",
            "Discuss the story to check comprehension",
            "Use audiobooks alongside physical books"
        ],
        "Confusion": [
            "Ask your child to explain concepts back to you",
            "Use visual aids and diagrams to clarify topics",
            "Break learning into smaller chunks",
            "Encourage questions without judgment",
            "Connect new concepts to familiar ones"
        ],
        "Stress": [
            "Reduce homework pressure - quality over quantity",
            "Ensure 8-10 hours of sleep",
            "Encourage physical activity and outdoor play",
            "Create a calm, organized study space",
            "Teach breathing exercises for stress management"
        ],
        "Lack of Focus": [
            "Minimize distractions during study time",
            "Use shorter study sessions (15-20 minutes)",
            "Allow movement breaks between tasks",
            "Check for adequate sleep and nutrition",
            "Consider background white noise or calm music"
        ],
        "Low Confidence": [
            "Focus on effort, not just results",
            "Share your own learning struggles and how you overcame them",
            "Set achievable goals and celebrate progress",
            "Avoid comparisons with siblings or peers",
            "Use growth mindset language ('You can't do it YET')"
        ],
        "Memory Issues": [
            "Use multi-sensory learning (visual, auditory, kinesthetic)",
            "Practice information retrieval, not just re-reading",
            "Ensure adequate sleep for memory consolidation",
            "Use mnemonic devices and memory techniques",
            "Review material at spaced intervals"
        ],
        "Overthinking": [
            "Set time limits for decision-making",
            "Encourage 'good enough' mindset for practice work",
            "Reduce perfectionist pressure",
            "Teach problem-solving frameworks",
            "Model confident decision-making"
        ]
    }
    
    current_recommendations = recommendations.get(most_common[0], recommendations["Confusion"])
    
    st.write(f"### Based on **{most_common[0]}**, here's how you can help:")
    
    for i, rec in enumerate(current_recommendations, 1):
        st.markdown(f'<div class="recommendation">✅ <strong>{i}.</strong> {rec}</div>', unsafe_allow_html=True)
    
    st.divider()
    
    # Warning signs
    st.write("## ⚠️ Things to Monitor")
    
    # Check for stress indicators
    stress_related = ['Stress', 'Overthinking', 'Low Confidence']
    stress_count = sum(difficulty_counts.get(s, 0) for s in stress_related)
    
    if stress_count >= 3:
        st.markdown("""
        <div class="warning-card">
            <h4>⚠️ High Stress Indicators</h4>
            <p>Your child shows signs of stress or anxiety related to learning. Consider:</p>
            <ul>
                <li>Consulting with their teacher about workload</li>
                <li>Evaluating overall daily schedule and commitments</li>
                <li>Ensuring adequate rest and recreation time</li>
                <li>Seeking professional guidance if stress persists</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Check for repeated same difficulty
    if most_common[1] >= 5:
        st.markdown(f"""
        <div class="warning-card">
            <h4>🔄 Persistent Challenge</h4>
            <p><strong>{most_common[0]}</strong> has been detected {most_common[1]} times. This suggests a consistent challenge that may benefit from:</p>
            <ul>
                <li>One-on-one tutoring or additional support</li>
                <li>Evaluation for specific learning needs</li>
                <li>Modified teaching approaches</li>
                <li>More structured practice in this area</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

else:
    st.info("📝 No difficulty detections yet. Encourage your child to use the Learning Difficulty Detector!")

st.divider()

# General tips
st.write("## 🌟 General Parenting Tips for Learning Support")

general_tips = [
    "**Create a routine**: Consistent study times help build habits",
    "**Stay positive**: Your attitude toward learning influences your child's",
    "**Limit screen time**: Especially 1 hour before bedtime",
    "**Healthy lifestyle**: Good sleep, nutrition, and exercise boost learning",
    "**Stay involved**: Show interest in what they're learning",
    "**Encourage curiosity**: Support exploration and questions",
    "**Model learning**: Let your child see you reading and learning too"
]

cols = st.columns(2)
for i, tip in enumerate(general_tips):
    with cols[i % 2]:
        st.success(tip)
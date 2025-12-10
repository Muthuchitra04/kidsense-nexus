import streamlit as st
from utils.story_generator import generate_full_story
from utils.auth import get_user_children
from utils.history_manager import save_to_history

if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Story Generator", page_icon="📚", layout="wide")

# Sidebar
with st.sidebar:
    st.title("🧠 KidCare+ AI")
    st.write(f"👤 {st.session_state.user_email}")
    if st.button("🏠 Back to Dashboard", use_container_width=True):
        st.switch_page("pages/1_📘_Dashboard.py")

# Main content
st.title("📚 Emotion-Based Story Generator")
st.write("### Create magical bedtime stories! ✨")

# Get children
children = get_user_children(st.session_state.user_id)
if not children:
    st.warning("👶 Add a child profile first!")
    st.stop()

child_opts = {f"{c['name']} (Age {c['age']})": c for c in children}
sel_name = st.selectbox("Select Child", list(child_opts.keys()))
sel_child = child_opts[sel_name]

st.divider()

# Story customization
st.write("### 🎨 Customize Your Story")

col1, col2 = st.columns(2)

with col1:
    child_name = st.text_input("Child's Name (for the story):", value=sel_child['name'])

with col2:
    character = st.selectbox(
        "Favorite Character/Friend:",
        ["Teddy Bear", "Bunny", "Puppy", "Kitty", "Dragon", "Unicorn", "Robot", "Superhero"]
    )

st.divider()

# Language Selection - SEPARATE BUTTONS
st.write("### 🌐 Choose Story Language")

col_lang1, col_lang2 = st.columns(2)

with col_lang1:
    st.markdown("""
    <div style='text-align:center; padding:2rem; background:#4CAF50; border-radius:12px; color:white;'>
        <div style='font-size:3rem;'>🇬🇧</div>
        <div style='font-weight:bold; font-size:1.5rem; margin-top:1rem;'>English Stories</div>
        <div style='margin-top:0.5rem;'>With English Voice</div>
    </div>
    """, unsafe_allow_html=True)
    
    english_button = st.button("📖 Read English Story", type="primary", use_container_width=True)

with col_lang2:
    st.markdown("""
    <div style='text-align:center; padding:2rem; background:#FF6B6B; border-radius:12px; color:white;'>
        <div style='font-size:3rem;'>🇮🇳</div>
        <div style='font-weight:bold; font-size:1.5rem; margin-top:1rem;'>தமிழ் கதைகள்</div>
        <div style='margin-top:0.5rem;'>Tamil Voice இல்</div>
    </div>
    """, unsafe_allow_html=True)
    
    tamil_button = st.button("📖 தமிழ் கதை படி", type="primary", use_container_width=True)

# If English button clicked
if english_button:
    st.session_state.selected_language = "english"
    st.session_state.show_emotions = True
    st.rerun()

# If Tamil button clicked
if tamil_button:
    st.session_state.selected_language = "tamil"
    st.session_state.show_emotions = True
    st.rerun()

# Show emotion selection after language is chosen
if 'show_emotions' in st.session_state and st.session_state.show_emotions:
    
    st.divider()
    
    # Display selected language
    if st.session_state.selected_language == "tamil":
        st.success("🇮🇳 **Selected:** தமிழ் (Tamil) - கதை தமிழில் இருக்கும்")
    else:
        st.success("🇬🇧 **Selected:** English - Story will be in English")
    
    st.divider()
    
    # Emotion selection
    st.write("### 😊 Choose Story Type / கதை வகையை தேர்வு செய்யுங்கள்")
    
    emotions = {
        "Happy": {"emoji": "😊", "color": "#FFD700", "tamil": "மகிழ்ச்சி"},
        "Motivational": {"emoji": "💪", "color": "#FF6B6B", "tamil": "ஊக்கம்"},
        "Sleepy": {"emoji": "😴", "color": "#9B59B6", "tamil": "தூக்கம்"},
        "Adventure": {"emoji": "🗺️", "color": "#3498DB", "tamil": "சாகசம்"},
        "Funny": {"emoji": "😂", "color": "#F39C12", "tamil": "வேடிக்கை"}
    }
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    for i, (emotion, data) in enumerate(emotions.items()):
        with [col1, col2, col3, col4, col5][i]:
            
            # Show both English and Tamil names
            display_name = f"{emotion}\n{data['tamil']}" if st.session_state.selected_language == "tamil" else emotion
            
            st.markdown(f"""
            <div style='text-align:center; padding:1.5rem; background:{data['color']}; border-radius:12px; color:white;'>
                <div style='font-size:4rem;'>{data['emoji']}</div>
                <div style='font-weight:bold; font-size:1rem; white-space:pre-line;'>{display_name}</div>
            </div>
            """, unsafe_allow_html=True)
            
            button_text = f"படி {data['tamil']}" if st.session_state.selected_language == "tamil" else f"Read {emotion}"
            
            if st.button(button_text, key=f"em_{emotion}", use_container_width=True):
                # Store story details
                st.session_state.story_emotion = emotion
                st.session_state.story_character = character
                st.session_state.story_child_name = child_name
                st.session_state.story_child_id = sel_child['id']
                st.session_state.story_language = st.session_state.selected_language
                
                # Generate full story
                with st.spinner("Creating your magical story... / உங்கள் மாயாஜால கதையை உருவாக்குகிறது..."):
                    full_story = generate_full_story(
                        child_name, 
                        emotion, 
                        character.lower(), 
                        st.session_state.selected_language
                    )
                    st.session_state.full_story = full_story
                
                # Navigate to reading page
                st.switch_page("pages/10_Story_Reading.py")

st.divider()

# Story preview/features
st.write("### 🌟 Story Features / கதை அம்சங்கள்")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
    **📚 Complete Stories**
    - Multiple chapters
    - 10-minute read
    - Beautiful layout
    
    **📚 முழுமையான கதைகள்**
    - பல அத்தியாயங்கள்
    - 10 நிமிட வாசிப்பு
    - அழகான தளவமைப்பு
    """)

with col2:
    st.success("""
    **🎤 Voice Narration**
    - English voice
    - Tamil voice (தமிழ் குரல்)
    - Auto-play option
    
    **🎤 குரல் விவரிப்பு**
    - ஆங்கில குரல்
    - தமிழ் குரல்
    - தானியங்கி இயக்கம்
    """)

with col3:
    st.warning("""
    **✨ Benefits**
    - Emotional learning
    - Language skills
    - Bonding time
    
    **✨ நன்மைகள்**
    - உணர்ச்சி கற்றல்
    - மொழி திறன்கள்
    - பிணைப்பு நேரம்
    """)
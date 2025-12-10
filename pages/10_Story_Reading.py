import streamlit as st
from utils.story_generator import text_to_speech
import os

if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

if 'full_story' not in st.session_state:
    st.warning("No story loaded. Please generate a story first!")
    if st.button("Go Back"):
        st.switch_page("pages/8_📚_Emotion_Story_Generator.py")
    st.stop()

st.set_page_config(page_title="Story Time", page_icon="📖", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .story-title {
        text-align: center;
        font-size: 2.5rem;
        color: #FF6B6B;
        margin: 2rem 0;
    }
    .chapter-box {
        padding: 2rem;
        border-radius: 15px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .chapter-emoji {
        font-size: 4rem;
        text-align: center;
        margin-bottom: 1rem;
    }
    .chapter-title {
        font-size: 1.8rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 1rem;
    }
    .chapter-content {
        font-size: 1.3rem;
        line-height: 1.8;
        text-align: justify;
    }
</style>
""", unsafe_allow_html=True)

story = st.session_state.full_story
language = st.session_state.get('story_language', 'english')

# Header
st.markdown(f"<div class='story-title'>📖 {story['title']}</div>", unsafe_allow_html=True)

# Show language badge
if language == "tamil":
    st.info("🇮🇳 **Language:** தமிழ் (Tamil)")
else:
    st.info("🇬🇧 **Language:** English")

# Navigation
col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    if st.button("◀ Back", use_container_width=True):
        if 'show_emotions' in st.session_state:
            del st.session_state.show_emotions
        st.switch_page("pages/8_📚_Emotion_Story_Generator.py")

with col3:
    st.info("💾 Auto-saved")

st.divider()

# VOICE NARRATION SECTION
st.write("### 🎤 Voice Narration")

col_voice1, col_voice2 = st.columns(2)

with col_voice1:
    if st.button("🔊 Play Full Story Voice", type="primary", use_container_width=True):
        # Combine all chapters
        full_text = f"{story['title']}. "
        for chapter in story['chapters']:
            full_text += f"{chapter.get('title', '')}. {chapter['content']} "
        
        with st.spinner("Generating voice..."):
            audio_file = text_to_speech(full_text, language, "full_story.mp3")
            
            if audio_file and os.path.exists(audio_file):
                st.session_state.story_audio = audio_file
                st.success("✅ Voice ready!")
                st.rerun()
            else:
                st.error("❌ Could not generate voice")

with col_voice2:
    reading_time = len(story['chapters']) * 1.5
    st.metric("Reading Time", f"~{int(reading_time)} min")

# Display audio player if generated
if 'story_audio' in st.session_state and os.path.exists(st.session_state.story_audio):
    st.audio(st.session_state.story_audio, format='audio/mp3')
    
    if st.button("🔄 Regenerate Voice"):
        if 'story_audio' in st.session_state:
            del st.session_state.story_audio
        st.rerun()

st.divider()

# Display chapters
st.write("### 📖 Story")

for i, chapter in enumerate(story['chapters'], 1):
    st.markdown(f"""
    <div class="chapter-box">
        <div class="chapter-emoji">{chapter['emoji']}</div>
        <div class="chapter-title">{chapter.get('title', f'Chapter {i}')}</div>
        <div class="chapter-content">{chapter['content']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Chapter voice option
    with st.expander(f"🎤 Play Chapter {i} Voice"):
        if st.button(f"Generate Voice", key=f"ch_{i}"):
            chapter_text = f"{chapter.get('title', '')}. {chapter['content']}"
            
            with st.spinner("Generating..."):
                chapter_audio = text_to_speech(chapter_text, language, f"chapter_{i}.mp3")
                
                if chapter_audio and os.path.exists(chapter_audio):
                    st.audio(chapter_audio, format='audio/mp3')
                else:
                    st.error("Could not generate audio")

st.divider()

# Story options
st.write("### 🎯 Story Options")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🔄 New Story", use_container_width=True):
        for key in ['full_story', 'story_audio', 'show_emotions']:
            if key in st.session_state:
                del st.session_state[key]
        st.switch_page("pages/8_📚_Emotion_Story_Generator.py")

with col2:
    if st.button("📋 Copy Text", use_container_width=True):
        full_text = f"{story['title']}\n\n"
        for chapter in story['chapters']:
            full_text += f"{chapter.get('title', '')}\n{chapter['content']}\n\n"
        st.text_area("Copy:", full_text, height=200)

with col3:
    if st.button("🏠 Dashboard", use_container_width=True):
        st.switch_page("pages/1_📘_Dashboard.py")

with col4:
    st.metric("Chapters", len(story['chapters']))

st.divider()

# Reading tips
if language == "tamil":
    st.success("""
    💡 **வாசிப்பு உதவிக்குறிப்பு:** ஒவ்வொரு அத்தியாயத்துடனும் நேரத்தை எடுத்துக்கொள்ளுங்கள்!
    """)
else:
    st.success("""
    💡 **Reading Tip:** Take your time with each chapter. Ask your child questions about the story!
    """)
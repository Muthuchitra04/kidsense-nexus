from datetime import datetime, timedelta
import streamlit as st

def initialize_game_timer(time_limit_minutes=10):
    """Initialize game timer"""
    if 'game_start_time' not in st.session_state:
        st.session_state.game_start_time = datetime.now()
        st.session_state.game_time_limit = time_limit_minutes
        st.session_state.game_active = True

def get_remaining_time():
    """Get remaining game time in seconds"""
    if 'game_start_time' not in st.session_state:
        return 0
    
    elapsed = (datetime.now() - st.session_state.game_start_time).total_seconds()
    total_limit = st.session_state.game_time_limit * 60
    remaining = total_limit - elapsed
    
    return max(0, int(remaining))

def is_time_up():
    """Check if game time is up"""
    return get_remaining_time() <= 0

def reset_game_timer():
    """Reset the game timer"""
    if 'game_start_time' in st.session_state:
        del st.session_state.game_start_time
    if 'game_active' in st.session_state:
        del st.session_state.game_active

def format_time(seconds):
    """Format seconds to MM:SS"""
    minutes = seconds // 60
    secs = seconds % 60
    return f"{minutes:02d}:{secs:02d}"
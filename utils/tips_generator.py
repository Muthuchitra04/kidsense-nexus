import json
import random
from pathlib import Path

def load_tips():
    """Load tips from JSON file"""
    tips_path = Path(__file__).parent.parent / "data" / "tips.json"
    with open(tips_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_tips_for_subject(subject):
    """Get study tips for a specific subject"""
    all_tips = load_tips()
    
    if subject in all_tips:
        return all_tips[subject]
    else:
        return all_tips["General"]

def get_random_tips(subject, count=5):
    """Get random tips from a subject"""
    tips_data = get_tips_for_subject(subject)
    tips = tips_data["tips"]
    
    # Return random selection
    selected = random.sample(tips, min(count, len(tips)))
    return selected, tips_data["motivation"], tips_data["study_duration"]

def get_tips_by_difficulty(difficulty_type):
    """Map difficulty type to appropriate tips category"""
    difficulty_mapping = {
        "Math Difficulty": "Math",
        "Reading Difficulty": "English",
        "Memory Issues": "Memory",
        "Lack of Focus": "Focus",
        "Low Confidence": "Confidence",
        "Confusion": "General",
        "Stress": "General",
        "Overthinking": "Focus"
    }
    
    subject = difficulty_mapping.get(difficulty_type, "General")
    return get_random_tips(subject)

def generate_study_schedule(age):
    """Generate age-appropriate study schedule"""
    if age <= 8:
        return {
            "session_length": "15 minutes",
            "break_length": "5 minutes",
            "total_sessions": "2-3 per day",
            "best_time": "After school snack, before dinner"
        }
    elif age <= 12:
        return {
            "session_length": "25 minutes",
            "break_length": "5 minutes",
            "total_sessions": "3-4 per day",
            "best_time": "After 30-min break from school"
        }
    else:
        return {
            "session_length": "30-40 minutes",
            "break_length": "10 minutes",
            "total_sessions": "4-5 per day",
            "best_time": "Evening, after physical activity"
        }
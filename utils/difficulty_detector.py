from utils.text_cleaning import clean_text, count_keywords

# Define keyword patterns for different difficulties
DIFFICULTY_PATTERNS = {
    "Confusion": {
        "keywords": ["confused", "don't understand", "not clear", "what does", "how to", "i dont know", 
                     "confusing", "unclear", "lost", "cant understand", "doesn't make sense"],
        "advice": "Try breaking down the problem into smaller parts. Ask your teacher to explain it differently!",
        "parent_tip": "Your child needs clearer explanations. Try using real-life examples or visual aids."
    },
    "Stress": {
        "keywords": ["stressed", "pressure", "worried", "anxious", "nervous", "too much", "overwhelming",
                     "cant handle", "too hard", "scary", "afraid", "panicking"],
        "advice": "Take a deep breath! It's okay to take breaks. You're doing great! 💪",
        "parent_tip": "Your child is feeling overwhelmed. Reduce workload and encourage breaks."
    },
    "Lack of Focus": {
        "keywords": ["distracted", "cant focus", "cant concentrate", "bored", "tired", "sleepy",
                     "not interested", "keep forgetting", "mind wandering", "losing attention"],
        "advice": "Try studying in a quiet place. Take 5-minute breaks every 20 minutes!",
        "parent_tip": "Create a distraction-free study environment. Short, focused sessions work better."
    },
    "Low Confidence": {
        "keywords": ["cant do", "too difficult", "im bad at", "i fail", "not good", "give up",
                     "impossible", "cant learn", "not smart", "everyone else", "too stupid"],
        "advice": "You CAN do this! Every expert was once a beginner. Keep trying! 🌟",
        "parent_tip": "Build confidence through small wins. Celebrate every small achievement!"
    },
    "Math Difficulty": {
        "keywords": ["math", "numbers", "calculate", "equation", "formula", "multiply", "divide",
                     "addition", "subtraction", "algebra", "geometry"],
        "advice": "Practice with simple examples first. Use drawings or objects to visualize!",
        "parent_tip": "Use hands-on activities and real-world examples to teach math concepts."
    },
    "Reading Difficulty": {
        "keywords": ["reading", "words", "sentence", "paragraph", "book", "story", "cant read",
                     "letters", "spelling", "vocabulary"],
        "advice": "Read slowly and sound out each word. It's okay to read the same sentence twice!",
        "parent_tip": "Read together daily. Let your child follow along with their finger."
    },
    "Memory Issues": {
        "keywords": ["forget", "remember", "memory", "cant recall", "memorize", "learning but forgetting"],
        "advice": "Try making fun rhymes or songs to remember things! Repeat 3 times before sleeping.",
        "parent_tip": "Use memory games, repetition, and mnemonics to help retention."
    },
    "Overthinking": {
        "keywords": ["thinking too much", "overanalyze", "second guessing", "doubt", "unsure",
                     "keep changing", "too many options"],
        "advice": "Trust your first answer! Don't overthink. You know more than you think! ✨",
        "parent_tip": "Encourage decision-making skills. Sometimes 'good enough' is perfect."
    }
}

def detect_difficulty(user_input):
    """
    Analyze text and detect learning difficulty
    Returns: difficulty_type, confidence_score, advice, parent_tip
    """
    if not user_input or len(user_input.strip()) < 5:
        return None, 0, "Please describe what you're struggling with.", ""
    
    cleaned_text, tokens = clean_text(user_input)
    
    # Score each difficulty type
    scores = {}
    for difficulty_type, data in DIFFICULTY_PATTERNS.items():
        score = count_keywords(user_input, data["keywords"])
        scores[difficulty_type] = score
    
    # Get the highest scoring difficulty
    if max(scores.values()) == 0:
        return "General Learning Challenge", 50, \
               "Keep practicing! Break tasks into smaller steps and ask for help when needed.", \
               "Monitor your child's study habits and provide support where needed."
    
    detected_difficulty = max(scores, key=scores.get)
    confidence = min(100, scores[detected_difficulty] * 25)  # Scale confidence
    
    advice = DIFFICULTY_PATTERNS[detected_difficulty]["advice"]
    parent_tip = DIFFICULTY_PATTERNS[detected_difficulty]["parent_tip"]
    
    return detected_difficulty, confidence, advice, parent_tip

def generate_tasks(difficulty_type):
    """Generate small actionable tasks based on difficulty"""
    tasks = {
        "Confusion": [
            "Write down exactly what confuses you",
            "Watch a YouTube video on the topic",
            "Ask someone to explain it in a different way"
        ],
        "Stress": [
            "Take 3 deep breaths",
            "Do 5 jumping jacks",
            "Study for just 10 minutes, then break"
        ],
        "Lack of Focus": [
            "Put away phone and other distractions",
            "Set a timer for 15 minutes of focused work",
            "Study in a different, quieter location"
        ],
        "Low Confidence": [
            "Solve 3 easy problems first",
            "Write down 3 things you DID learn today",
            "Remember: mistakes help you learn!"
        ],
        "Math Difficulty": [
            "Draw a picture of the problem",
            "Try solving a simpler version first",
            "Check your answer step by step"
        ],
        "Reading Difficulty": [
            "Read one paragraph slowly",
            "Underline words you don't know",
            "Summarize what you read in your own words"
        ],
        "Memory Issues": [
            "Create a silly story to remember facts",
            "Write it down 3 times",
            "Test yourself before sleeping"
        ],
        "Overthinking": [
            "Set a 2-minute decision timer",
            "Write your first idea and stick with it",
            "Ask: 'Is this good enough?' If yes, move on!"
        ]
    }
    
    return tasks.get(difficulty_type, [
        "Take a short break",
        "Try a different approach",
        "Ask for help from a teacher or parent"
    ])
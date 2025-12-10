import json
from pathlib import Path

def load_food_data():
    """Load food classification data"""
    food_path = Path(__file__).parent.parent / "data" / "food_labels.json"
    with open(food_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def analyze_food_text(food_text):
    """
    Analyze food description and classify as healthy/moderate/unhealthy
    Returns: category, rating, emoji, color, advice, benefits
    """
    if not food_text or len(food_text.strip()) < 2:
        return None, None, None, None, "Please describe what you ate.", ""
    
    food_data = load_food_data()
    food_lower = food_text.lower()
    
    # Score each category
    scores = {
        "healthy": 0,
        "moderate": 0,
        "unhealthy": 0
    }
    
    for category, data in food_data.items():
        for item in data["items"]:
            if item in food_lower:
                scores[category] += 1
    
    # Determine category
    if max(scores.values()) == 0:
        return "unknown", "Unknown Food", "❓", "#9E9E9E", \
               "I'm not sure about this food. Try to eat more fruits and vegetables!", \
               "Focus on whole foods like fruits, vegetables, and lean proteins."
    
    detected_category = max(scores, key=scores.get)
    data = food_data[detected_category]
    
    return detected_category, data["rating"], data["emoji"], data["color"], \
           data["advice"], data["benefits"]

def get_healthy_alternatives(unhealthy_food):
    """Suggest healthy alternatives for unhealthy foods"""
    alternatives = {
        "chips": "Air-popped popcorn, veggie sticks with hummus, or roasted chickpeas",
        "chocolate": "Dark chocolate (70%+ cocoa), fruit dipped in yogurt, or dates",
        "candy": "Fresh fruit, frozen grapes, or homemade fruit popsicles",
        "soda": "Water with lemon, herbal tea, or homemade fruit-infused water",
        "cookies": "Oatmeal with honey, homemade energy balls, or whole grain crackers",
        "ice cream": "Frozen yogurt, banana 'nice cream', or smoothie bowls",
        "french fries": "Baked sweet potato fries, roasted vegetables, or air-fried veggies",
        "pizza": "Whole wheat pita pizza with veggies, or cauliflower crust pizza"
    }
    
    food_lower = unhealthy_food.lower()
    for key, alternative in alternatives.items():
        if key in food_lower:
            return alternative
    
    return "Fresh fruits, vegetables, nuts, or yogurt"

def analyze_food_image(image):
    """
    Placeholder for image analysis
    In a full implementation, this would use a CNN model
    For now, returns a message to use text input
    """
    return "text_input_needed", "Image analysis coming soon! Please describe the food in the text box below.", \
           "📸", "#2196F3", "Use the text input to describe what you see in the image.", ""
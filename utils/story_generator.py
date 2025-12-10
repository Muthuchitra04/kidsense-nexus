import json
from pathlib import Path
import random
from gtts import gTTS
import os

def load_story_templates():
    """Load story templates"""
    template_path = Path(__file__).parent.parent / "data" / "story_templates.json"
    with open(template_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def generate_short_story(child_name, emotion, character="teddy bear", language="english"):
    """Generate a simple story based on emotion"""
    templates = load_story_templates()
    emotion_templates = templates.get(emotion.lower(), templates["happy"])
    
    if language == "tamil":
        template = random.choice(emotion_templates.get("tamil_templates", emotion_templates["templates"]))
        objects = ["வானவில்", "நட்சத்திரம்", "பூ", "பலூன்", "காத்தாடி", "புதையல்"]
        places = ["கனவுலகம்", "மாயாஜால காடு", "மேக கோட்டை", "வானவில் பள்ளத்தாக்கு"]
        activities = ["நடனம் ஆடுவது", "பாடுவது", "வரைவது", "விளையாடுவது"]
    else:
        template = random.choice(emotion_templates["templates"])
        objects = ["rainbow", "star", "flower", "balloon", "kite", "treasure", "book"]
        places = ["Dreamland", "Magic Forest", "Cloud Castle", "Rainbow Valley"]
        activities = ["dance", "sing", "paint", "play", "explore"]
    
    story = template.format(
        name=child_name,
        character=character,
        object=random.choice(objects),
        place=random.choice(places),
        activity=random.choice(activities)
    )
    
    return story

def generate_full_story(child_name, emotion, character="teddy bear", language="english"):
    """Generate a full chapter-based story - FIXED VERSION"""
    
    # If Tamil, use Tamil stories
    if language == "tamil":
        return generate_tamil_story(child_name, emotion, character)
    
    # English stories
    stories = {
        "happy": {
            "title": f"{child_name} and the Magical Garden",
            "chapters": [
                {
                    "title": "Chapter 1: A Sunny Morning",
                    "emoji": "🌅",
                    "content": f"One beautiful sunny morning, {child_name} woke up feeling extra happy! The birds were singing, and {character} was waiting by the window with a big smile. 'Today is going to be special!' said {character}. {child_name} jumped out of bed, excited to see what adventures the day would bring."
                },
                {
                    "title": "Chapter 2: The Secret Door",
                    "emoji": "🚪",
                    "content": f"{child_name} and {character} went to the backyard to play. That's when they noticed something amazing - a small door hidden behind the roses! It was glowing with golden light. 'Should we open it?' whispered {child_name}. {character} nodded excitedly. Together, they turned the tiny handle..."
                },
                {
                    "title": "Chapter 3: The Magical Garden",
                    "emoji": "🌈",
                    "content": f"Behind the door was the most beautiful garden {child_name} had ever seen! There were flowers in every color of the rainbow, butterflies that sparkled like diamonds, and trees that grew candy instead of fruit! 'Welcome to the Magical Garden!' said a friendly butterfly."
                },
                {
                    "title": "The End",
                    "emoji": "🌙",
                    "content": f"That night, {child_name} fell asleep with a big smile, dreaming of the magical garden. Sweet dreams, {child_name}!"
                }
            ]
        },
        "motivational": {
            "title": f"{child_name}'s Big Challenge",
            "chapters": [
                {
                    "title": "Chapter 1: A Difficult Task",
                    "emoji": "🎯",
                    "content": f"{child_name} wanted to learn something new - riding a bicycle! But every time {child_name} tried, it seemed too hard. {character} watched and said, 'Don't give up! Every expert was once a beginner, just like you.'"
                },
                {
                    "title": "Chapter 2: Never Give Up",
                    "emoji": "💪",
                    "content": f"Day after day, {child_name} practiced. Some days were hard, and {child_name} wanted to quit. But {character} always said, 'You're getting better every day! I believe in you!' And it was true - each day was a little easier."
                },
                {
                    "title": "Chapter 3: Success!",
                    "emoji": "🎉",
                    "content": f"Then, on a beautiful afternoon, something amazing happened - {child_name} rode the bike all the way down the street! {character} cheered! 'You did it!' {child_name} smiled. All that practice paid off!"
                },
                {
                    "title": "The End",
                    "emoji": "🌟",
                    "content": f"From that day on, {child_name} knew: if you keep trying, you can do anything! You are stronger than you think, {child_name}!"
                }
            ]
        },
        "sleepy": {
            "title": f"{child_name}'s Dreamland Journey",
            "chapters": [
                {
                    "title": "Chapter 1: Bedtime",
                    "emoji": "🌙",
                    "content": f"The day was ending, and {child_name} was getting ready for bed. {character} was tucked in, waiting. 'It's time for sweet dreams,' whispered {character}."
                },
                {
                    "title": "Chapter 2: Dream Cloud",
                    "emoji": "☁️",
                    "content": f"As {child_name} closed their eyes, a soft cloud appeared. 'Hop on!' it said. {child_name} and {character} climbed on and floated up into the starry sky."
                },
                {
                    "title": "The End",
                    "emoji": "💤",
                    "content": f"{child_name} drifted into peaceful sleep, dreaming of clouds and stars. Sleep tight, {child_name}... Goodnight..."
                }
            ]
        },
        "adventure": {
            "title": f"{child_name} and the Treasure Hunt",
            "chapters": [
                {
                    "title": "Chapter 1: The Map",
                    "emoji": "🗺️",
                    "content": f"{child_name} found an old treasure map! {character} said, 'Let's go on an adventure!' And so they began their journey."
                },
                {
                    "title": "Chapter 2: The Forest",
                    "emoji": "🌲",
                    "content": f"They entered the Whispering Forest. A wise owl said, 'Follow the golden path!' {child_name} and {character} walked bravely forward."
                },
                {
                    "title": "The End",
                    "emoji": "⭐",
                    "content": f"They found the treasure - a magical storybook! {child_name} learned that the best treasure is friendship. What an adventure!"
                }
            ]
        },
        "funny": {
            "title": f"{child_name}'s Silly Day",
            "chapters": [
                {
                    "title": "Chapter 1: Silly Morning",
                    "emoji": "😂",
                    "content": f"One morning, everything was backwards! {character} wore pants on its head! {child_name} couldn't stop laughing!"
                },
                {
                    "title": "Chapter 2: Crazy Fun",
                    "emoji": "🎉",
                    "content": f"Pancakes floated, dogs meowed, and cats barked! Everything was silly and funny! {child_name} and {character} had the best time!"
                },
                {
                    "title": "The End",
                    "emoji": "😄",
                    "content": f"{child_name} went to bed giggling. Remember, laughter makes every day brighter! Keep smiling, {child_name}!"
                }
            ]
        }
    }
    
    return stories.get(emotion.lower(), stories["happy"])

def generate_tamil_story(child_name, emotion, character):
    """Generate Tamil language stories"""
    
    tamil_stories = {
        "happy": {
            "title": f"{child_name} மற்றும் மாயாஜால தோட்டம்",
            "chapters": [
                {
                    "title": "அத்தியாயம் 1: சூரிய காலை",
                    "emoji": "🌅",
                    "content": f"ஒரு அழகான சூரிய காலை, {child_name} மிகவும் மகிழ்ச்சியாக எழுந்தார்! பறவைகள் பாடிக்கொண்டிருந்தன, {character} ஜன்னலில் பெரிய புன்னகையுடன் காத்திருந்தது. 'இன்று சிறப்பாக இருக்கும்!' என்றது {character}."
                },
                {
                    "title": "அத்தியாயம் 2: ரகசிய கதவு",
                    "emoji": "🚪",
                    "content": f"{child_name} மற்றும் {character} விளையாட முற்றத்திற்கு சென்றனர். அப்போது அவர்கள் ஒரு சிறிய மாயாஜால கதவைக் கண்டனர்! அது தங்க ஒளியில் பிரகாசித்தது."
                },
                {
                    "title": "அத்தியாயம் 3: மாயாஜால தோட்டம்",
                    "emoji": "🌈",
                    "content": f"கதவுக்குப் பின்னால் மிக அழகான தோட்டம் இருந்தது! வானவில் நிறங்களில் பூக்கள், பட்டாம்பூச்சிகள், மற்றும் மிட்டாய் மரங்கள்! 'வரவேற்பு!' என்று பட்டாம்பூச்சி சொன்னது."
                },
                {
                    "title": "முடிவு",
                    "emoji": "🌙",
                    "content": f"அன்று இரவு, {child_name} பெரிய புன்னகையுடன் தூங்கினார். இனிய கனவுகள், {child_name}!"
                }
            ]
        },
        "motivational": {
            "title": f"{child_name} இன் பெரிய சவால்",
            "chapters": [
                {
                    "title": "அத்தியாயம் 1: கடினமான பணி",
                    "emoji": "🎯",
                    "content": f"{child_name} சைக்கிள் ஓட்ட கற்க விரும்பினார்! ஆனால் அது மிகவும் கடினமாக இருந்தது. {character} சொன்னது, 'கைவிடாதே! ஒவ்வொரு நிபுணரும் ஒரு காலத்தில் ஆரம்பிப்பவராக இருந்தார்கள்.'"
                },
                {
                    "title": "அத்தியாயம் 2: விடாமுயற்சி",
                    "emoji": "💪",
                    "content": f"நாளுக்கு நாள், {child_name} பயிற்சி செய்தார். {character} எப்போதும் சொன்னது, 'நீ ஒவ்வொரு நாளும் சிறப்பாக செய்கிறாய்!' அது உண்மைதான்."
                },
                {
                    "title": "அத்தியாயம் 3: வெற்றி!",
                    "emoji": "🎉",
                    "content": f"பின்னர், ஒரு அழகான மதியம், {child_name} சைக்கிளை வெற்றிகரமாக ஓட்டினார்! {character} ஆரவாரித்தது! 'நீ செய்தாய்!' எல்லா பயிற்சியும் பலன் அளித்தது!"
                },
                {
                    "title": "முடிவு",
                    "emoji": "🌟",
                    "content": f"அன்று முதல், {child_name} அறிந்தார்: நீ தொடர்ந்து முயற்சி செய்தால், எதையும் செய்ய முடியும்! நீ வலிமையானவர், {child_name}!"
                }
            ]
        },
        "sleepy": {
            "title": f"{child_name} இன் கனவுலக பயணம்",
            "chapters": [
                {
                    "title": "அத்தியாயம் 1: தூக்க நேரம்",
                    "emoji": "🌙",
                    "content": f"நாள் முடிந்தது, {child_name} படுக்கைக்கு தயாராகினார். {character} காத்திருந்தது. 'இனிய கனவுகளுக்கு நேரம்,' என்று கிசுகிசுத்தது."
                },
                {
                    "title": "அத்தியாயம் 2: கனவு மேகம்",
                    "emoji": "☁️",
                    "content": f"{child_name} கண்களை மூடியதும், மென்மையான மேகம் தோன்றியது. {child_name} மற்றும் {character} மேகத்தில் ஏறி நட்சத்திர வானில் மிதந்தனர்."
                },
                {
                    "title": "முடிவு",
                    "emoji": "💤",
                    "content": f"{child_name} அமைதியான உறக்கத்தில் மூழ்கினார். நல்ல தூக்கம், {child_name}... இனிய இரவு..."
                }
            ]
        },
        "adventure": {
            "title": f"{child_name} மற்றும் புதையல் தேடல்",
            "chapters": [
                {
                    "title": "அத்தியாயம் 1: வரைபடம்",
                    "emoji": "🗺️",
                    "content": f"{child_name} ஒரு பழைய புதையல் வரைபடத்தைக் கண்டுபிடித்தார்! {character} சொன்னது, 'சாகசத்திற்கு செல்வோம்!' அவர்கள் பயணம் தொடங்கினர்."
                },
                {
                    "title": "அத்தியாயம் 2: காடு",
                    "emoji": "🌲",
                    "content": f"அவர்கள் கிசுகிசுக்கும் காட்டில் நுழைந்தனர். ஒரு ஆந்தை சொன்னது, 'தங்க பாதையைப் பின்பற்றுங்கள்!' {child_name} மற்றும் {character} தைரியமாக நடந்தனர்."
                },
                {
                    "title": "முடிவு",
                    "emoji": "⭐",
                    "content": f"அவர்கள் புதையலைக் கண்டனர் - ஒரு மாயாஜால புத்தகம்! {child_name} கற்றுக்கொண்டார்: சிறந்த புதையல் நட்பு. என்ன சாகசம்!"
                }
            ]
        },
        "funny": {
            "title": f"{child_name} மற்றும் வேடிக்கையான நாள்",
            "chapters": [
                {
                    "title": "அத்தியாயம் 1: வேடிக்கை காலை",
                    "emoji": "😂",
                    "content": f"ஒரு காலை, எல்லாம் வேடிக்கையாக இருந்தது! {character} தலையில் பேண்ட் அணிந்திருந்தது! {child_name} சிரிப்பை நிறுத்த முடியவில்லை!"
                },
                {
                    "title": "அத்தியாயம் 2: பைத்தியம் வேடிக்கை",
                    "emoji": "🎉",
                    "content": f"பான்கேக்குகள் மிதந்தன, நாய்கள் மியாவ் என்றன! எல்லாம் வேடிக்கையாக இருந்தது! {child_name} மற்றும் {character} சிறந்த நேரத்தை கழித்தனர்!"
                },
                {
                    "title": "முடிவு",
                    "emoji": "😄",
                    "content": f"{child_name} சிரித்துக்கொண்டே படுக்கைக்குச் சென்றார். நினைவில் கொள்ளுங்கள், சிரிப்பு ஒவ்வொரு நாளையும் பிரகாசமாக்குகிறது! சிரித்துக்கொண்டே இரு, {child_name}!"
                }
            ]
        }
    }
    
    return tamil_stories.get(emotion.lower(), tamil_stories["happy"])

def text_to_speech(text, language="english", filename="story_audio.mp3"):
    """Convert text to speech"""
    try:
        # Set language code
        lang_code = "ta" if language == "tamil" else "en"
        
        # Generate speech
        tts = gTTS(text=text, lang=lang_code, slow=False)
        
        # Save to assets folder
        assets_dir = Path(__file__).parent.parent / "assets"
        assets_dir.mkdir(exist_ok=True)
        audio_path = assets_dir / filename
        
        tts.save(str(audio_path))
        
        return str(audio_path)
    except Exception as e:
        print(f"Error generating speech: {e}")
        return None
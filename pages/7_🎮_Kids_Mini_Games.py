import streamlit as st
import random
from utils.game_timer import initialize_game_timer, get_remaining_time, is_time_up, reset_game_timer, format_time
from utils.auth import get_user_children

if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Kids Mini Games", page_icon="🎮", layout="wide")

# Sidebar
with st.sidebar:
    st.title("🧠 KidCare+ AI")
    st.write(f"👤 {st.session_state.user_email}")
    if st.button("🏠 Back to Dashboard", use_container_width=True):
        st.switch_page("pages/1_📘_Dashboard.py")

st.title("🎮 Kids Mini Games")
st.write("### Fun & Educational Games! 🌟")

children = get_user_children(st.session_state.user_id)
if not children:
    st.warning("👶 Add a child profile first!")
    st.stop()

child_opts = {f"{c['name']} (Age {c['age']})": c for c in children}
sel_name = st.selectbox("Select Child", list(child_opts.keys()))
sel_child = child_opts[sel_name]

st.divider()

# TIMER CONTROLS ON MAIN PAGE
st.write("### ⏰ Game Timer Control (For Parents)")

col1, col2, col3, col4 = st.columns(4)

with col1:
    time_limit = st.selectbox("Time Limit", [5, 10, 15, 20, 30], index=1)

with col2:
    if st.button("🎮 Start Game Session", type="primary", use_container_width=True):
        initialize_game_timer(time_limit)
        st.success(f"✅ Started!")
        st.rerun()

with col3:
    if st.button("⏹️ Stop Timer", use_container_width=True):
        reset_game_timer()
        st.info("⏹️ Stopped")
        st.rerun()

with col4:
    if 'game_start_time' in st.session_state:
        remaining = get_remaining_time()
        st.metric("Time Left", format_time(remaining))

st.divider()

# Check timer status
if 'game_start_time' in st.session_state:
    remaining = get_remaining_time()
    
    if is_time_up():
        st.error("⏰ Game time is up! Take a break! 🌟")
        st.info("💡 **Tip:** Click 'Start Game Session' above to play again!")
        st.stop()
    else:
        st.progress(remaining / (st.session_state.game_time_limit * 60))
else:
    st.warning("⏰ Click '🎮 Start Game Session' above to begin playing!")
    st.stop()

# Game selection
st.write("### 🎯 Choose a Game:")

game_tab1, game_tab2, game_tab3, game_tab4, game_tab5, game_tab6 = st.tabs([
    "🃏 Memory",
    "🎨 Colors",
    "🔢 Math",
    "📝 Words",
    "😊 Emoji",
    "🧩 Pattern"
])

# GAME 1: Memory Match
with game_tab1:
    st.write("## 🃏 Memory Card Game")
    st.write("Find matching pairs!")
    
    if 'memory_cards' not in st.session_state:
        emojis = ["🍎", "🌟", "🎈", "🐶", "🌈", "⚽"]
        st.session_state.memory_cards = emojis + emojis
        random.shuffle(st.session_state.memory_cards)
        st.session_state.revealed = [False] * 12
        st.session_state.first_pick = None
        st.session_state.matches = 0
    
    cols = st.columns(4)
    for i in range(12):
        with cols[i % 4]:
            if st.session_state.revealed[i]:
                st.button(st.session_state.memory_cards[i], key=f"mem_{i}", disabled=True, use_container_width=True)
            else:
                if st.button("❓", key=f"mem_{i}", use_container_width=True):
                    if st.session_state.first_pick is None:
                        st.session_state.first_pick = i
                        st.session_state.revealed[i] = True
                    else:
                        st.session_state.revealed[i] = True
                        if st.session_state.memory_cards[i] == st.session_state.memory_cards[st.session_state.first_pick]:
                            st.session_state.matches += 1
                        else:
                            import time
                            time.sleep(0.3)
                            st.session_state.revealed[i] = False
                            st.session_state.revealed[st.session_state.first_pick] = False
                        st.session_state.first_pick = None
                    st.rerun()
    
    st.info(f"✨ Matches: {st.session_state.matches} / 6")
    
    if st.session_state.matches == 6:
        st.balloons()
        st.success("🎉 You won! All pairs matched!")
        if st.button("🔄 Play Again", use_container_width=True):
            del st.session_state.memory_cards
            del st.session_state.revealed
            del st.session_state.first_pick
            del st.session_state.matches
            st.rerun()

# GAME 2: Color Quiz
with game_tab2:
    st.write("## 🎨 Color Quiz")
    
    colors = {"Red": "🔴", "Blue": "🔵", "Green": "🟢", "Yellow": "🟡", "Purple": "🟣", "Orange": "🟠"}
    
    if 'color_quiz' not in st.session_state:
        st.session_state.color_quiz = random.choice(list(colors.keys()))
        st.session_state.color_score = 0
    
    st.markdown(f"<h1 style='text-align:center;font-size:120px;'>{colors[st.session_state.color_quiz]}</h1>", unsafe_allow_html=True)
    st.write("### What color is this?")
    
    col1, col2, col3 = st.columns(3)
    options = list(colors.keys())
    random.shuffle(options)
    
    for i, option in enumerate(options[:3]):
        with [col1, col2, col3][i]:
            if st.button(option, key=f"color_{option}", use_container_width=True):
                if option == st.session_state.color_quiz:
                    st.success("✅ Correct!")
                    st.session_state.color_score += 1
                else:
                    st.error(f"❌ It was {st.session_state.color_quiz}")
                st.session_state.color_quiz = random.choice(list(colors.keys()))
                import time
                time.sleep(1)
                st.rerun()
    
    st.info(f"Score: {st.session_state.color_score}")

# GAME 3: Math Challenge
with game_tab3:
    st.write("## 🔢 Math Challenge")
    
    if 'math_quiz' not in st.session_state:
        st.session_state.math_a = random.randint(1, 10)
        st.session_state.math_b = random.randint(1, 10)
        st.session_state.math_score = 0
    
    st.markdown(f"<h1 style='text-align:center; font-size:60px;'>{st.session_state.math_a} + {st.session_state.math_b} = ?</h1>", unsafe_allow_html=True)
    
    answer = st.number_input("Your answer:", min_value=0, max_value=100, step=1, key="math_ans")
    
    if st.button("✓ Check", type="primary", use_container_width=True):
        correct = st.session_state.math_a + st.session_state.math_b
        if answer == correct:
            st.success("✅ Correct!")
            st.session_state.math_score += 1
        else:
            st.error(f"❌ Answer: {correct}")
        st.session_state.math_a = random.randint(1, 10)
        st.session_state.math_b = random.randint(1, 10)
        import time
        time.sleep(1)
        st.rerun()
    
    st.info(f"Score: {st.session_state.math_score}")

# GAME 4: Word Builder
with game_tab4:
    st.write("## 📝 Word Builder")
    
    words = ["APPLE", "HAPPY", "SMILE", "STAR", "DREAM", "FRIEND", "MAGIC"]
    
    if 'word_quiz' not in st.session_state:
        word = random.choice(words)
        st.session_state.word_original = word
        st.session_state.word_scrambled = ''.join(random.sample(word, len(word)))
        st.session_state.word_score = 0
    
    st.markdown(f"<h2 style='text-align:center; color:#FF6B6B;'>Scrambled: {st.session_state.word_scrambled}</h2>", unsafe_allow_html=True)
    
    answer = st.text_input("Unscramble:", key="word_ans").upper()
    
    if st.button("✓ Check Word", type="primary", use_container_width=True):
        if answer == st.session_state.word_original:
            st.success(f"✅ Correct: {st.session_state.word_original}")
            st.session_state.word_score += 1
        else:
            st.error(f"❌ Answer: {st.session_state.word_original}")
        
        word = random.choice(words)
        st.session_state.word_original = word
        st.session_state.word_scrambled = ''.join(random.sample(word, len(word)))
        import time
        time.sleep(1)
        st.rerun()
    
    st.info(f"Score: {st.session_state.word_score}")

# GAME 5: Emoji Guess
with game_tab5:
    st.write("## 😊 Emoji Guess")
    
    emoji_meanings = {"🍎": "Apple", "🐶": "Dog", "🌈": "Rainbow", "⚽": "Ball", "🌟": "Star", "🎈": "Balloon"}
    
    if 'emoji_quiz' not in st.session_state:
        st.session_state.emoji_current = random.choice(list(emoji_meanings.keys()))
        st.session_state.emoji_score = 0
    
    st.markdown(f"<h1 style='text-align:center;font-size:150px;'>{st.session_state.emoji_current}</h1>", unsafe_allow_html=True)
    
    options = [emoji_meanings[st.session_state.emoji_current]]
    while len(options) < 4:
        opt = random.choice(list(emoji_meanings.values()))
        if opt not in options:
            options.append(opt)
    random.shuffle(options)
    
    col1, col2 = st.columns(2)
    for i, option in enumerate(options):
        with [col1, col2][i % 2]:
            if st.button(option, key=f"emoji_{i}", use_container_width=True):
                if option == emoji_meanings[st.session_state.emoji_current]:
                    st.success("✅ Correct!")
                    st.session_state.emoji_score += 1
                else:
                    st.error(f"❌ It's {emoji_meanings[st.session_state.emoji_current]}")
                st.session_state.emoji_current = random.choice(list(emoji_meanings.keys()))
                import time
                time.sleep(1)
                st.rerun()
    
    st.info(f"Score: {st.session_state.emoji_score}")

# GAME 6: Pattern
with game_tab6:
    st.write("## 🧩 Pattern Game")
    
    patterns = [
        (["🔴", "🔵", "🔴", "🔵", "🔴"], "🔵"),
        (["⭐", "⭐", "🌙", "⭐", "⭐"], "🌙"),
        (["🍎", "🍊", "🍎", "🍊", "🍎"], "🍊"),
    ]
    
    if 'pattern_quiz' not in st.session_state:
        pattern = random.choice(patterns)
        st.session_state.pattern_seq = pattern[0]
        st.session_state.pattern_ans = pattern[1]
        st.session_state.pattern_score = 0
    
    st.markdown(f"<h2 style='text-align:center;'>{' '.join(st.session_state.pattern_seq)} ❓</h2>", unsafe_allow_html=True)
    
    all_opts = set()
    for p in patterns:
        all_opts.update(p[0])
    
    col1, col2, col3 = st.columns(3)
    for i, opt in enumerate(list(all_opts)[:6]):
        with [col1, col2, col3][i % 3]:
            if st.button(opt, key=f"pat_{i}", use_container_width=True):
                if opt == st.session_state.pattern_ans:
                    st.success("✅ Correct!")
                    st.session_state.pattern_score += 1
                else:
                    st.error(f"❌ Answer: {st.session_state.pattern_ans}")
                
                pattern = random.choice(patterns)
                st.session_state.pattern_seq = pattern[0]
                st.session_state.pattern_ans = pattern[1]
                import time
                time.sleep(1)
                st.rerun()
    
    st.info(f"Score: {st.session_state.pattern_score}")

st.divider()
st.success("💡 **Parent Tip:** Games boost memory, logic & problem-solving!")
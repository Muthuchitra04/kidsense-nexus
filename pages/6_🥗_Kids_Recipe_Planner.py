import streamlit as st
import random
from utils.recipe_loader import get_age_appropriate_recipes, search_recipes, get_quick_recipes, filter_recipes_by_type
from utils.auth import get_user_children
from utils.history_manager import save_to_history

if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first")
    st.stop()

st.set_page_config(page_title="Kids Recipe Planner", page_icon="🥗", layout="wide")

def show_recipe(recipe, child_id):
    if recipe.get('type') == 'vegetarian':
        badge = "🌱 Vegetarian"
        badge_color = "#4CAF50"
    else:
        badge = "🍖 Non-Vegetarian"
        badge_color = "#FF6B6B"
    
    col_e, col_t = st.columns([1, 5])
    with col_e:
        st.markdown(f"<h1 style='font-size:4rem;'>{recipe['emoji']}</h1>", unsafe_allow_html=True)
    with col_t:
        st.markdown(f"### {recipe['name']}")
        st.markdown(f"<span style='background:{badge_color};color:white;padding:0.3rem 0.8rem;border-radius:15px;font-size:0.85rem;'>{badge}</span>", unsafe_allow_html=True)
        st.caption(f"⏰ {recipe['time']} | 👶 Age {recipe['age']}")
    
    st.divider()
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🥘 Ingredients:")
        for ing in recipe['ingredients']:
            st.write(f"• {ing}")
    
    with col2:
        st.markdown("#### 👨‍🍳 Instructions:")
        for line in recipe["instructions"].split('\n'):
            if line.strip():
                st.write(line)
    
    st.success(f"💪 **Benefits:** {recipe['benefits']}")
    
    btn_key = f"save_{recipe['name'].replace(' ', '_')}_{child_id}_{random.randint(1000,9999)}"
    if st.button("💾 Save", key=btn_key):
        save_to_history(child_id, "saved_recipe", {"recipe_name": recipe['name']}, recipe)
        st.success("✅ Saved!")
    
    st.markdown("---")

with st.sidebar:
    st.title("🧠 KidCare+ AI")
    st.write(f"👤 {st.session_state.user_email}")
    if st.button("🏠 Dashboard"):
        st.switch_page("pages/1_📘_Dashboard.py")

st.title("🥗 Kids Recipe Planner")
st.write("### Healthy & Easy Recipes! 👨‍🍳")

children = get_user_children(st.session_state.user_id)
if not children:
    st.warning("👶 Add a child profile first!")
    st.stop()

child_opts = {f"{c['name']} (Age {c['age']})": c for c in children}
sel_name = st.selectbox("Select Child", list(child_opts.keys()))
sel_child = child_opts[sel_name]

st.divider()

st.write("### 🍽️ Diet Preference:")
c1, c2, c3 = st.columns(3)

if c1.button("🌍 All Recipes", use_container_width=True):
    st.session_state.diet_filter = "all"
if c2.button("🌱 Vegetarian", use_container_width=True):
    st.session_state.diet_filter = "vegetarian"
if c3.button("🍖 Non-Veg", use_container_width=True):
    st.session_state.diet_filter = "non-vegetarian"

if 'diet_filter' not in st.session_state:
    st.session_state.diet_filter = "all"

if st.session_state.diet_filter != "all":
    filter_txt = "🌱 Vegetarian" if st.session_state.diet_filter == "vegetarian" else "🍖 Non-Vegetarian"
    st.info(f"Showing: {filter_txt}")

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["🍽️ Meal Type", "⚡ Quick", "🔍 Search", "🎲 Random"])

with tab1:
    st.write("### Choose Meal Type:")
    c1, c2, c3, c4 = st.columns(4)
    
    if c1.button("🌅 Breakfast", use_container_width=True):
        st.session_state.meal = "breakfast"
    if c2.button("🌞 Lunch", use_container_width=True):
        st.session_state.meal = "lunch"
    if c3.button("🌙 Dinner", use_container_width=True):
        st.session_state.meal = "dinner"
    if c4.button("🍪 Snacks", use_container_width=True):
        st.session_state.meal = "snacks"
    
    if 'meal' in st.session_state:
        st.success(f"✨ {st.session_state.meal.title()}")
        recs = get_age_appropriate_recipes(st.session_state.meal, sel_child['age'])
        filt = filter_recipes_by_type(recs, st.session_state.diet_filter)
        
        if filt:
            for r in filt:
                show_recipe(r, sel_child['id'])
        else:
            st.warning("No recipes match your preference")

with tab2:
    st.write("### ⚡ Quick (15 min)")
    quick = get_quick_recipes(15)
    filt = filter_recipes_by_type(quick, st.session_state.diet_filter)
    
    if filt:
        for r in filt:
            show_recipe(r, sel_child['id'])
    else:
        st.warning("No quick recipes match")

with tab3:
    st.write("### 🔍 Search")
    q = st.text_input("Search:", placeholder="banana, chicken...")
    if q:
        res = search_recipes(q)
        filt = filter_recipes_by_type(res, st.session_state.diet_filter)
        
        if filt:
            for r in filt:
                show_recipe(r, sel_child['id'])
        else:
            st.warning("No results")

with tab4:
    st.write("### 🎲 Random")
    c1, c2, c3, c4 = st.columns(4)
    
    if c1.button("🌅 Breakfast", key="rb"):
        recs = get_age_appropriate_recipes("breakfast", sel_child['age'])
        filt = filter_recipes_by_type(recs, st.session_state.diet_filter)
        if filt:
            st.balloons()
            show_recipe(random.choice(filt), sel_child['id'])
    
    if c2.button("🌞 Lunch", key="rl"):
        recs = get_age_appropriate_recipes("lunch", sel_child['age'])
        filt = filter_recipes_by_type(recs, st.session_state.diet_filter)
        if filt:
            st.balloons()
            show_recipe(random.choice(filt), sel_child['id'])
    
    if c3.button("🌙 Dinner", key="rd"):
        recs = get_age_appropriate_recipes("dinner", sel_child['age'])
        filt = filter_recipes_by_type(recs, st.session_state.diet_filter)
        if filt:
            st.balloons()
            show_recipe(random.choice(filt), sel_child['id'])
    
    if c4.button("🍪 Snacks", key="rs"):
        recs = get_age_appropriate_recipes("snacks", sel_child['age'])
        filt = filter_recipes_by_type(recs, st.session_state.diet_filter)
        if filt:
            st.balloons()
            show_recipe(random.choice(filt), sel_child['id'])

st.divider()
st.write("## 🌟 Nutrition Tips")
c1, c2, c3 = st.columns(3)
c1.success("**🥗 Balanced:**\n- 1/2 veggies\n- 1/4 protein\n- 1/4 grains")
c2.info("**💧 Hydration:**\n- Water best\n- Limit juice\n- No soda")
c3.warning("**🍽️ Tips:**\n- Eat together\n- No screens\n- Make fun!")
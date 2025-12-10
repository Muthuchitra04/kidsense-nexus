import json
from pathlib import Path
import random

def load_recipes():
    """Load recipes from JSON file"""
    recipe_path = Path(__file__).parent.parent / "data" / "recipes.json"
    with open(recipe_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_recipes_by_meal(meal_type):
    """Get all recipes for a specific meal type"""
    all_recipes = load_recipes()
    return all_recipes.get(meal_type.lower(), [])

def get_random_recipe(meal_type):
    """Get a random recipe for a meal type"""
    recipes = get_recipes_by_meal(meal_type)
    if recipes:
        return random.choice(recipes)
    return None

def get_age_appropriate_recipes(meal_type, age):
    """Filter recipes by age"""
    recipes = get_recipes_by_meal(meal_type)
    
    age_appropriate = []
    for recipe in recipes:
        min_age = int(recipe['age'].replace('+', ''))
        if age >= min_age:
            age_appropriate.append(recipe)
    
    return age_appropriate

def search_recipes(query):
    """Search recipes by name or ingredient"""
    all_recipes = load_recipes()
    results = []
    
    query_lower = query.lower()
    
    for meal_type, recipes in all_recipes.items():
        for recipe in recipes:
            if query_lower in recipe['name'].lower():
                results.append({**recipe, "meal_type": meal_type})
            elif any(query_lower in ing.lower() for ing in recipe['ingredients']):
                results.append({**recipe, "meal_type": meal_type})
    
    return results

def get_quick_recipes(max_time=15):
    """Get recipes that can be made quickly"""
    all_recipes = load_recipes()
    quick_recipes = []
    
    for meal_type, recipes in all_recipes.items():
        for recipe in recipes:
            time_minutes = int(recipe['time'].split()[0])
            if time_minutes <= max_time:
                quick_recipes.append({**recipe, "meal_type": meal_type})
    
    return quick_recipes

def filter_recipes_by_type(recipes, diet_type):
    """Filter recipes by vegetarian/non-vegetarian"""
    if diet_type == "all":
        return recipes
    return [r for r in recipes if r.get('type', 'vegetarian') == diet_type]
import bcrypt
from config.db_config import get_connection

def hash_password(password):
    """Hash a password"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, hashed):
    """Verify password against hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def create_user(email, password):
    """Create new user"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        hashed_pw = hash_password(password)
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (?, ?)",
            (email, hashed_pw)
        )
        
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return True, user_id
    except Exception as e:
        return False, str(e)

def login_user(email, password):
    """Authenticate user"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        conn.close()
        
        if user and verify_password(password, user['password']):
            return True, dict(user)
        return False, "Invalid credentials"
    except Exception as e:
        return False, str(e)

def add_child(user_id, name, age, grade=""):
    """Add child profile"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO children (user_id, name, age, grade) VALUES (?, ?, ?, ?)",
            (user_id, name, age, grade)
        )
        
        conn.commit()
        child_id = cursor.lastrowid
        conn.close()
        return True, child_id
    except Exception as e:
        return False, str(e)

def get_user_children(user_id):
    """Get all children for a user"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM children WHERE user_id = ?", (user_id,))
    children = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return children
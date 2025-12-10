import json
from datetime import datetime
from config.db_config import get_connection

def save_to_history(child_id, activity_type, activity_data, result):
    """Save activity to history"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Convert data to JSON string
        data_json = json.dumps(activity_data)
        result_json = json.dumps(result)
        
        cursor.execute("""
            INSERT INTO history (child_id, activity_type, activity_data, result)
            VALUES (?, ?, ?, ?)
        """, (child_id, activity_type, data_json, result_json))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error saving history: {e}")
        return False

def get_history(child_id, activity_type=None):
    """Get history for a child"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        if activity_type:
            cursor.execute("""
                SELECT * FROM history 
                WHERE child_id = ? AND activity_type = ?
                ORDER BY created_at DESC
            """, (child_id, activity_type))
        else:
            cursor.execute("""
                SELECT * FROM history 
                WHERE child_id = ?
                ORDER BY created_at DESC
            """, (child_id,))
        
        history = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        # Parse JSON strings back to objects
        for item in history:
            try:
                item['activity_data'] = json.loads(item['activity_data'])
            except:
                item['activity_data'] = {}
            
            try:
                item['result'] = json.loads(item['result'])
            except:
                item['result'] = {}
        
        return history
    except Exception as e:
        print(f"Error getting history: {e}")
        return []
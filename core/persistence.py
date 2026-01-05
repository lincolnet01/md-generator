# core/persistence.py

import json
import os
from datetime import datetime, timezone
from config.settings import API_KEYS_FILE, SESSION_HISTORY_DIR
import uuid

def load_api_keys():
    """Load API keys from JSON file."""
    if not os.path.exists(API_KEYS_FILE):
        return []
    try:
        with open(API_KEYS_FILE, 'r') as f:
            data = json.load(f)
            return data.get('keys', [])
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_api_keys(keys):
    """Save API keys to JSON file."""
    os.makedirs(os.path.dirname(API_KEYS_FILE), exist_ok=True)
    data = {'keys': keys}
    with open(API_KEYS_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def load_session(session_id):
    """Load a session by ID."""
    session_file = os.path.join(SESSION_HISTORY_DIR, f"{session_id}.json")
    if not os.path.exists(session_file):
        return None
    try:
        with open(session_file, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return None

def save_session(session_id, session_data):
    """Save a session."""
    os.makedirs(SESSION_HISTORY_DIR, exist_ok=True)
    session_file = os.path.join(SESSION_HISTORY_DIR, f"{session_id}.json")
    with open(session_file, 'w') as f:
        json.dump(session_data, f, indent=2, default=str)

def create_session(project_title, initial_prompt):
    """Create a new session."""
    session_id = str(uuid.uuid4())
    session_data = {
        'session_id': session_id,
        'project_title': project_title,
        'initial_prompt': initial_prompt,
        'start_time': datetime.now(timezone.utc).isoformat(),
        'last_updated_time': datetime.now(timezone.utc).isoformat(),
        'status': 'IN_PROGRESS',
        'conversation_turns': []
    }
    save_session(session_id, session_data)
    return session_data

def update_session(session_id, updates):
    """Update session with new data."""
    session_data = load_session(session_id)
    if session_data:
        session_data.update(updates)
        session_data['last_updated_time'] = datetime.now(timezone.utc).isoformat()
        save_session(session_id, session_data)
    return session_data

def add_conversation_turn(session_id, speaker, content, is_ai_suggestion=False):
    """Add a conversation turn to the session."""
    session_data = load_session(session_id)
    if session_data:
        turn = {
            'sequence_number': len(session_data['conversation_turns']) + 1,
            'speaker': speaker,
            'content': content,
            'timestamp': datetime.now(timezone.utc).isoformat(),
            'is_ai_suggestion': is_ai_suggestion
        }
        session_data['conversation_turns'].append(turn)
        save_session(session_id, session_data)
    return session_data

def get_last_session():
    """Get the most recently updated session."""
    if not os.path.exists(SESSION_HISTORY_DIR):
        return None
    sessions = []
    for filename in os.listdir(SESSION_HISTORY_DIR):
        if filename.endswith('.json'):
            session_id = filename[:-5]
            session_data = load_session(session_id)
            if session_data:
                sessions.append(session_data)
    if not sessions:
        return None
    # Sort by last_updated_time descending
    sessions.sort(key=lambda s: s['last_updated_time'], reverse=True)
    return sessions[0]
# auth.py
USERS = {
    "admin": "admin123",
    "teacher": "teach123"
}

def authenticate(username, password):
    """Return True if credentials are valid."""
    return username in USERS and USERS[username] == password

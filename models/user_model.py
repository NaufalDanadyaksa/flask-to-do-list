from db import get_db
from flask_login import  UserMixin

class User(UserMixin):
    def __init__(self, id, username, password=None):
        self.id = id
        self.username = username
        self.password = password


def get_user_by_id(user_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM users WHERE id = %s",
        (user_id,)
    )
    row = cursor.fetchone()
    cursor.close()
    db.close()

    if not row:
        return None

    return User(row['id'], row['username'], row['password'])

def create_user(username, hashed_password):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, hashed_password)
    )
    db.commit()
    cursor.close()
    db.close()

def get_user(username):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM users WHERE username = %s",
        (username,)
    )
    row = cursor.fetchone()
    cursor.close()
    db.close()

    if not row:
        return None

    return User(row['id'], row['username'], row['password'])

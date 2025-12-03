from db import get_db


def get_all_tasks():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tasks")
    data = cursor.fetchall()
    cursor.close()
    db.close()
    return data

def create_task(title, description):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description) VALUES (%s, %s)",
        (title, description)
    )
    db.commit()
    cursor.close()
    db.close()    

def get_task(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT id, title, description FROM tasks WHERE id = %s",
        (id,)
    )
    data = cursor.fetchone()
    cursor.close()
    db.close()
    return data

def update_task(id, title, description):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE tasks SET title = %s, description = %s WHERE id = %s",
        (title, description, id)
    )
    db.commit()
    cursor.close()
    db.close()

def mark_task_completed(status, id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE tasks SET is_complete = %s WHERE id = %s",
        (status, id)
    )
    db.commit()
    cursor.close()
    db.close()

def delete_task(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (id,)
    )
    db.commit()
    cursor.close()
    db.close()


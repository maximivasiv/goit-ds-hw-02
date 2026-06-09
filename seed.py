import sqlite3
import random
from faker import Faker

fake = Faker()

def seed_database():
    conn = sqlite3.connect('uaf_database.db')
    cursor = conn.cursor()
    
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS status (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR(50) UNIQUE NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title VARCHAR(100) NOT NULL,
        description TEXT,
        status_id INTEGER,
        user_id INTEGER,
        FOREIGN KEY (status_id) REFERENCES status (id) ON DELETE SET NULL,
        FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
    );
    """)
    
    statuses = [('new',), ('in progress',), ('completed',)]
    cursor.executemany("INSERT OR IGNORE INTO status (name) VALUES (?);", statuses)
    
    users_data = []
    for _ in range(10):
        fullname = fake.name()
        email = fake.unique.email()
        users_data.append((fullname, email))
    cursor.executemany("INSERT OR IGNORE INTO users (fullname, email) VALUES (?, ?);", users_data)
    

    cursor.execute("SELECT id FROM users;")
    user_ids = [row[0] for row in cursor.fetchall()]
    
    cursor.execute("SELECT id FROM status;")
    status_ids = [row[0] for row in cursor.fetchall()]
    
    tasks_data = []
    for _ in range(30):
        title = fake.sentence(nb_words=4)
        description = fake.text(max_nb_chars=100) if random.random() > 0.2 else None
        status_id = random.choice(status_ids)
        user_id = random.choice(user_ids)
        tasks_data.append((title, description, status_id, user_id))
        
    cursor.executemany(
        "INSERT INTO tasks (title, description, status_id, user_id) VALUES (?, ?, ?, ?);", 
        tasks_data
    )
    
    conn.commit()
    conn.close()
    print("Базу даних успішно створено та заповнено випадковими даними!")

if __name__ == "__main__":
    seed_database()
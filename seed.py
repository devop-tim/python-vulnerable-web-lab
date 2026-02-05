
print("👉 seed.py started")
from db import get_db, create_users_table

def seed_users():
    create_users_table()
    conn = get_db()
    cursor = conn.cursor()

    users = [
        ("admin@test.com", "admin123", "admin"),
        ("user1@test.com", "password123", "user"),
        ("user2@test.com", "password123", "user")
        
        ]
    cursor.executemany(
        "INSERT OR IGNORE INTO users (email, password, role) VALUES (?,?,?)",
        users
    )

    conn.commit()
    conn.close()
    print("✅ Database seeded with dummy users")


if __name__ == "__main__":
    seed_users()
import sqlite3
import os

# Connect to existing database
db_path = os.path.join(os.path.dirname(__file__), 'flowers_store.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check if image_url column exists
cursor.execute("PRAGMA table_info(Flowers)")
columns = [column[1] for column in cursor.fetchall()]

if 'image_url' not in columns:
    # Add image_url column
    cursor.execute('ALTER TABLE Flowers ADD COLUMN image_url TEXT')
    conn.commit()
    print("Column 'image_url' added successfully!")
else:
    print("Column 'image_url' already exists.")

conn.close()

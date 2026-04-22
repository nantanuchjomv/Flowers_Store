import sqlite3

# Connect to SQLite database (creates the file if it doesn't exist)
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
)
''')

# Create Flowers table with Foreign Key
cursor.execute('''
CREATE TABLE IF NOT EXISTS Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    price REAL NOT NULL,
    description TEXT,
    stock INTEGER NOT NULL,
    FOREIGN KEY (category_id) REFERENCES Categories (id)
)
''')

# Insert sample data into Categories
categories_data = [
    ('Seasonal Flowers',),
    ('Exotic Flowers',),
    ('Indoor Plants',)
]

cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories_data)

# Insert sample data into Flowers
flowers_data = [
    ('Rose', 1, 50.0, 'Beautiful red rose', 100),
    ('Tulip', 1, 30.0, 'Colorful tulip', 50),
    ('Orchid', 2, 100.0, 'Rare orchid', 20),
    ('Sunflower', 1, 25.0, 'Bright sunflower', 75),
    ('Cactus', 3, 15.0, 'Low maintenance cactus', 30)
]

cursor.executemany('INSERT INTO Flowers (name, category_id, price, description, stock) VALUES (?, ?, ?, ?, ?)', flowers_data)

# Commit the changes and close the connection
conn.commit()
conn.close()

print("Database 'flowers_store.db' created successfully with tables and sample data.")
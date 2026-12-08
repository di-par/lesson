table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        description TEXT,
        photo TEXT
    )
"""

insert_product = """
    INSERT INTO products (name, price, description, photo)
    VALUES (?, ?, ?, ?)
"""

table_booking = """
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        guests TEXT,
        date TEXT,
        time TEXT,
        place TEXT,
        wishes TEXT
    )
"""

insert_booking = """
    INSERT INTO bookings (name, guests, date, time, place, wishes)
    VALUES (?, ?, ?, ?, ?, ?)
"""
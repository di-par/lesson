table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        photo TEXT,
        product_id INTEGER NOT NULL
    )
"""
insert_product = "INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?)"


table_products_detail = """
    CREATE TABLE IF NOT EXISTS products_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        product_id INTEGER NOT NULL
    )
"""
insert_product_detail = "INSERT INTO products_detail (category, description, product_id) VALUES (?, ?, ?)"


get_products = """
SELECT name, price, description, category, pr.product_id, pr.photo 
FROM products pr
INNER JOIN products_detail prd on pr.product_id = prd.product_id;
"""



table_booking = """
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        guests TEXT,
        date TEXT,
        time TEXT,
        booking_id INTEGER NOT NULL
    )
"""
insert_booking = "INSERT INTO bookings (name, guests, date, time, booking_id) VALUES (?, ?, ?, ?, ?)"


table_booking_details = """
    CREATE TABLE IF NOT EXISTS bookings_details (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        place TEXT,
        wishes TEXT,
        booking_id INTEGER NOT NULL
    )
"""
insert_booking_details = "INSERT INTO bookings_details (place, wishes, booking_id) VALUES (?, ?, ?)"


get_bookings = """
SELECT name, guests, date, time, place, wishes, b.booking_id
FROM bookings b
INNER JOIN bookings_details bd on b.booking_id = bd.booking_id
"""

update_product = 'UPDATE {table} SET {field} = ? WHERE product_id = ?'

delete_product_detail = "DELETE FROM products_detail WHERE product_id = ?"

delete_product = "DELETE FROM products WHERE product_id = ?"



table_staff = """
    CREATE TABLE IF NOT EXISTS staff (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL UNIQUE,
        full_name TEXT,
        added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
"""

insert_staff = "INSERT INTO staff (user_id, full_name) VALUES (?, ?)"

check_staff = "SELECT 1 FROM staff WHERE user_id = ?"

get_staff_list = "SELECT user_id, full_name FROM staff"

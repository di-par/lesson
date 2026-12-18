import aiosqlite
from database import queries

path_db = "database/bot.db"

async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_products)
        await conn.execute(queries.table_products_detail)
        await conn.execute(queries.table_booking)
        await conn.execute(queries.table_booking_details)
        await conn.execute(queries.table_staff)
        await conn.commit()

    print("База данных подключена!")


async def add_product_db(name, price, photo, category, description, product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product, (name, price, photo, product_id))
        await conn.execute(queries.insert_product_detail, (category, description, product_id))
        await conn.commit()

async def get_products_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_products)
        products = await cursor.fetchall()
    return products

async def update_product_db(field, value, product_id):
    if field in ['name', 'price']:
        table = 'products'
    elif field in ['description', 'category']:
        table = 'products_detail'
    else:
        print(f'Нет таблицы для вашего поля {field}')
        return

    query = queries.update_product.format(table=table, field=field)

    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(query, (value, product_id))
        await conn.commit()




async def add_booking_db(name, guests, date, time,place, wishes, booking_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_booking, (name, guests, date, time, booking_id))
        await conn.execute(queries.insert_booking_details, (place, wishes, booking_id))
        await conn.commit()

async def get_bookings_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_bookings)
        bookings = await cursor.fetchall()

    return bookings


async def delete_product_db(product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.delete_product_detail, (product_id,))
        await conn.execute(queries.delete_product, (product_id,))
        await conn.commit()


async def add_staff_db(user_id, full_name):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_staff, (user_id, full_name))
        await conn.commit()


async def is_staff_db(user_id):
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.check_staff, (user_id, ))
        row = await cursor.fetchone()
    return row is not None


async def get_staff_list_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_staff_list)
        staff_list = await cursor.fetchall()
        return staff_list
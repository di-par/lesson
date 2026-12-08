import aiosqlite
from database import queries

path_db = "database/bot.db"

async def create_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_products)
        await conn.execute(queries.table_booking)
        await conn.commit()

    print("База данных подключена!")


async def add_product_db(name, price, description, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product, (name, price, description, photo))
        await conn.commit()


async def add_booking_db(name, guests, date, time, place, wishes):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_booking, (name, guests, date, time, place, wishes))
        await conn.commit()
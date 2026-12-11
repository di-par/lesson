import asyncio
import logging

from handlers import commands, echo, fsm_add_products, about, fsm_booking
from config import bot, dp
from database.main_db import create_table
from aiogram.types import BotCommand

async def set_commands():
    commands = [
        BotCommand(command='start', description='Запустить бота'),
        BotCommand(command='mem', description='Получить мем'),
        BotCommand(command='add_product', description='Добавить товар'),
        BotCommand(command='products', description='Просмотр товара'),
        BotCommand(command='booking', description='Забронировать столик')
        BotCommand(command='bookings', description='Просмотр бронирований')
    ]
    await bot.set_my_commands(commands)


async def on_startup():
    await create_table()
    await set_commands()
    await bot.send_message(
        chat_id=5113069838,
        text="Бот включен!"
    )


dp.include_router(commands.router_commands)
dp.include_router(fsm_add_products.router_fsm)
dp.include_router(fsm_booking.router_booking)
dp.include_router(about.router_about)

dp.include_router(echo.router_echo)

dp.startup.register(on_startup)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))
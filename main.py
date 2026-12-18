import asyncio
import logging

from handlers import commands, echo, fsm_add_products, about, fsm_booking
from config import bot, dp
from database.main_db import create_table
from aiogram.types import BotCommand
from handlers import fsm_edit_products, fsm_delete_products, fsm_registration_staff

async def set_commands():
    commands = [
        BotCommand(command='start', description='Запустить бота'),
        BotCommand(command='mem', description='Получить мем'),
        BotCommand(command='add_product', description='Добавить товар'),
        BotCommand(command='products', description='Просмотр товара'),
        BotCommand(command='booking', description='Забронировать столик'),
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


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=fsm_booking.router_booking)
dp.include_router(router=about.router_about)
dp.include_router(router=fsm_edit_products.router_fsm_edit)
dp.include_router(router=fsm_delete_products.router_fsm_delete)
dp.include_router(router=fsm_registration_staff.router_staff)

dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))
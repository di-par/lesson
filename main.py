import asyncio
import logging

from handlers import commands, echo, fsm_add_products, about
from config import bot, dp
from database import db


async def on_startup():
    await db.init_db()
    await bot.send_message(
        chat_id=5113069838,
        text="Бот включен!"
    )


dp.include_router(commands.router_commands)
dp.include_router(fsm_add_products.router_fsm)
dp.include_router(about.router_about)
dp.include_router(echo.router_echo)

dp.startup.register(on_startup)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))
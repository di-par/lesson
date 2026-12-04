import asyncio
import logging
from handlers import commands, echo, fsm_booking
from config import bot, dp
from handlers.fsm_booking import router_booking


dp.include_router(router=commands.router_commands)
dp.include_router(router_booking)

# Эхо
dp.include_router(router=echo.router_echo)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))
from aiogram import Router, F
from aiogram.types import CallbackQuery

router_about = Router()


@router_about.callback_query(F.data == "about")
async def about_handler(call: CallbackQuery):
    await call.message.answer(
        "Мы - уютное кафе в центре города! "
    )
    await call.answer()
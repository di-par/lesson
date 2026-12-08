from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from config import bot
from handlers import buttons

router_commands = Router()


@router_commands.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Привет! Что хотел?",
        reply_markup=buttons.main_buttons
    )
    await message.answer(
        "Выбери действие:",
        reply_markup=buttons.menu_inline
    )


@router_commands.message(F.text == "привет")
async def hello_handler(message: Message):
    await message.answer(
        f"Привет. Твой телеграм ID - {message.from_user.id}"
    )


@router_commands.message(Command("mem"))
async def mem_handler(message: Message):
    photo = FSInputFile("media/image.png")
    await message.answer_photo(photo=photo, caption="Описание")

    await bot.send_message(
        chat_id=995712956,
        text="Кто-то нажал на /mem"
    )


@router_commands.message(Command("menu"))
async def menu_handler(message: Message):
    await message.answer(
        "Список команд:\n"
        "/start — запустить бота\n"
        "/menu — показать список команд\n"
        "/mem — получить мем\n"
        "/add_product — добавить напиток\n"
        "/booking — забронировать столик"
    )


@router_commands.callback_query(F.data == "mem")
async def mem_inline(call: CallbackQuery):
    photo = FSInputFile("media/image.png")
    await call.message.answer_photo(photo=photo, caption="Описание")
    await call.answer()
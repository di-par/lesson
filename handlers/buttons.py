from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/start"), KeyboardButton(text="/mem")],
        [KeyboardButton(text="/menu")]
    ],
    resize_keyboard=True
)


menu_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Мем", callback_data="mem")],
        [InlineKeyboardButton(text="О нас", callback_data="about")]
    ]
)


place_buttons = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="У окна", callback_data="window")],
        [InlineKeyboardButton(text="На террасе", callback_data="terrace")],
        [InlineKeyboardButton(text="Внутри", callback_data="inside")],
        [InlineKeyboardButton(text="Не имеет значения", callback_data="anywhere")]
    ]
)
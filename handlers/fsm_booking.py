from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from handlers.buttons import place_buttons
from database.main_db import add_booking_db

router_booking = Router()


class Booking(StatesGroup):
    name = State()
    guests = State()
    date = State()
    time = State()
    place = State()
    wishes = State()
    booking_id = State()


@router_booking.message(Command("booking"))
async def start_booking(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Добро пожаловать! Забронируем столик.\n\nКак Вас зовут?")
    await state.set_state(Booking.name)


@router_booking.message(Booking.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("На сколько гостей забронировать столик? Напишите количество числом.")
    await state.set_state(Booking.guests)


@router_booking.message(Booking.guests)
async def get_guests(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit() or int(message.text) < 1:
        await message.answer("Пожалуйста, введите корректное количество гостей. Например: 3")
        return

    await state.update_data(guests=int(message.text))
    await message.answer("На какую дату бронируем? Например: 25.12.2026")
    await state.set_state(Booking.date)


@router_booking.message(Booking.date)
async def get_date(message: Message, state: FSMContext):
    await state.update_data(date=message.text)
    await message.answer("На какое время бронируем? Например: 18:00")
    await state.set_state(Booking.time)


@router_booking.message(Booking.time)
async def get_time(message: Message, state: FSMContext):
    await state.update_data(time=message.text)
    await message.answer("Где предпочитаете сидеть?", reply_markup=place_buttons)
    await state.set_state(Booking.place)


@router_booking.callback_query(Booking.place)
async def get_place(callback: CallbackQuery, state: FSMContext):
    places = {
        "window": "У окна",
        "terrace": "На террасе",
        "inside": "Внутри",
        "anywhere": "Не имеет значения"
    }

    if callback.data not in places:
        await callback.answer()
        return

    await state.update_data(place=places[callback.data])

    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        "Есть особые пожелания? Например, украшение стола или детский стульчик.\n"
        "Если нет, напишите «Нет»."
    )

    await state.set_state(Booking.wishes)
    await callback.answer()


@router_booking.message(Booking.wishes)
async def get_wishes(message: Message, state: FSMContext):
    await state.update_data(wishes=message.text)

    await message.answer("Создайте номер бронирования:")
    await state.set_state(Booking.booking_id)


@router_booking.message(Booking.booking_id)
async def finish_booking(message: Message, state: FSMContext):
    await state.update_data(booking_id=message.text)

    data = await state.get_data()

    await add_booking_db(
        name=data['name'],
        guests=data['guests'],
        date=data['date'],
        time=data['time'],
        place=data['place'],
        wishes=data['wishes'],
        booking_id=data['booking_id']
    )

    await message.answer(
        f"ВАША ЗАЯВКА НА БРОНИРОВАНИЕ\n\n"
        f"Имя: {data['name']}\n"
        f"Количество гостей: {data['guests']}\n"
        f"Дата: {data['date']}\n"
        f"Время: {data['time']}\n"
        f"Место: {data['place']}\n"
        f"Пожелания: {data['wishes']}\n"
        f"Номер бронирования: {data['booking_id']}\n\n"
        f"Спасибо за заявку!"
    )

    await state.clear()
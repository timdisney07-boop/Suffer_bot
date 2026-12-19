import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery

# Токен берётся из переменных окружения Railway
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("Ошибка: не задан токен BOT_TOKEN!")

bot = Bot(token=TOKEN)
dp = Dispatcher()

menu_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Купить Вуффер", callback_data="buy")],
    [InlineKeyboardButton(text="Отзывы", callback_data="reviews")],
    [InlineKeyboardButton(text="Тех. поддержка", callback_data="support")],
    [InlineKeyboardButton(text="Инфо", callback_data="info")],
])

@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Добро пожаловать!\nНажми кнопку ниже, чтобы открыть меню.",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Меню", callback_data="menu")],
        ]),
    )

@dp.callback_query(F.data == "menu")
async def open_menu(callback: CallbackQuery) -> None:
    await callback.message.edit_text("Меню:", reply_markup=menu_kb)
    await callback.answer()

@dp.callback_query(F.data == "buy")
async def buy(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        "Напиши нам в личные сообщения: @вставь_свой_юз\n\n"
        "Мы ответим и оформим заказ.",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="« Назад в меню", callback_data="menu")],
        ]),
    )
    await callback.answer()

@dp.callback_query(F.data == "reviews")
async def reviews(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        "Отзывы наших клиентов появятся здесь.\n\nСкоро добавим скриншоты и ссылки.",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="« Назад в меню", callback_data="menu")],
        ]),
    )
    await callback.answer()

@dp.callback_query(F.data == "support")
async def support(callback: CallbackQuery) -> None:
    if SUPPORT_USERNAME := os.getenv("SUPPORT_USERNAME"):
        text = f"Тех. поддержка: {SUPPORT_USERNAME}\nПиши — ответим."
    else:
        text = "Тех. поддержка: юзер скоро появится.\nСкинь его — вставлю в бота."
    await callback.message.edit_text(
        text,
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="« Назад в меню", callback_data="menu")],
        ]),
    )
    await callback.answer()

@dp.callback_query(F.data == "info")
async def info(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        "Мы работаем с клиентами больше 3 лет.\nГотовы всегда помочь — по любому вопросу.\n\nОбращайтесь в тех. поддержку.",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="« Назад в меню", callback_data="menu")],
        ]),
    )
    await callback.answer()

async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

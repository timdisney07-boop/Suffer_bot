import asyncio
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart

TOKEN = os.getenv("BOT_TOKEN")
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "@FFF79RR") # Техподдержка
BUY_USERNAME = os.getenv("BUY_USERNAME", "@Gizmoxxz")         # Покупка
INFO_URL = "https://vc.ru/id1202446/429426-obhod-hwid"        # Ссылка на статью

if not TOKEN:
    raise RuntimeError("Ошибка: не задан токен BOT_TOKEN!")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Клавиатура меню (сетка 2x2)
menu_kb = types.InlineKeyboardMarkup(inline_keyboard=[
    [
        types.InlineKeyboardButton(text="Купить Вуффер", url=f"https://t.me/{BUY_USERNAME}"),
        types.InlineKeyboardButton(text="Отзывы", callback_data="reviews")
    ],
    [
        types.InlineKeyboardButton(text="Тех. поддержка", url=f"https://t.me/{SUPPORT_USERNAME}"),
        types.InlineKeyboardButton(text="Инфо", url=INFO_URL)
    ]
])

@dp.message(CommandStart())
async def cmd_start(message: types.Message) -> None:
    await message.answer(
        "Добро пожаловать!\nНажми кнопку ниже, чтобы открыть меню.",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="Меню", callback_data="menu")]
        ]),
    )

@dp.callback_query(F.data == "menu")
async def open_menu(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text("Выбери действие:", reply_markup=menu_kb)
    await callback.answer()

@dp.callback_query(F.data == "reviews")
async def reviews(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text(
        "Отзывы наших клиентов появятся здесь.\n\nСкоро добавим скриншоты и ссылки.",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="« Назад в меню", callback_data="menu")]
        ]),
    )
    await callback.answer()

async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

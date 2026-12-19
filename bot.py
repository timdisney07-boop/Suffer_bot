import asyncio
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart

# Токен берётся из переменных окружения Railway
TOKEN = os.getenv("BOT_TOKEN")
SUPPORT_USERNAME = os.getenv("SUPPORT_USERNAME", "@FFF79RR") # Техподдержка
BUY_USERNAME = os.getenv("BUY_USERNAME", "@Gizmoxxz")         # Покупка
INFO_URL = "https://vc.ru/id1202446/429426-obhod-hwid"        # Ссылка на статью

if not TOKEN:
    raise RuntimeError("Ошибка: не задан токен BOT_TOKEN!")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Клавиатура меню (сетка 2x2) — оформление эмодзи
menu_kb = types.InlineKeyboardMarkup(inline_keyboard=[
    [
        types.InlineKeyboardButton(text="💳 Купить Вуффер", url=f"https://t.me/{BUY_USERNAME}"),
        types.InlineKeyboardButton(text="🌟 Отзывы", callback_data="reviews")
    ],
    [
        types.InlineKeyboardButton(text="🛠 Тех. поддержка", url=f"https://t.me/{SUPPORT_USERNAME}"),
        types.InlineKeyboardButton(text="ℹ️ Инфо", url=INFO_URL)
    ]
])

@dp.message(CommandStart())
async def cmd_start(message: types.Message) -> None:
    await message.answer(
        f"👋 Привет, <b>{message.from_user.first_name}</b>!\n\n"
        "Добро пожаловать в сервис. Здесь ты можешь заказать Вуффер или узнать подробности.\n\n"
        "<i>Нажми кнопку ниже, чтобы открыть меню.</i>",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="📂 Меню", callback_data="menu")]
        ]),
        parse_mode="HTML"
    )

@dp.callback_query(F.data == "menu")
async def open_menu(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text(
        "📂 <b>Главное меню</b>\nВыбери нужный раздел:",
        reply_markup=menu_kb,
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "reviews")
async def reviews(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text(
        "🌟 <b>Отзывы наших клиентов</b>\n\n"
        "Мы работаем честно и быстро. Вот что пишут люди:\n\n"
        "«Всё пришло за 5 минут, работает идеально!»\n"
        "«Лучшая техподдержка, помогли настроить.»\n\n"
        "<i>Скоро добавим скриншоты и видео-отзывы.</i>",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="« Назад в меню 🔙", callback_data="menu")]
        ]),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "info")
async def info(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text(
        "ℹ️ <b>Информация о сервисе</b>\n\n"
        "Мы работаем с клиентами больше 3 лет.\nГарантия работоспособности и полная анонимность.\n\n"
        "Если возникли вопросы — пиши в техподдержку, ответим максимально быстро.",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[
            [types.InlineKeyboardButton(text="« Назад в меню 🔙", callback_data="menu")]
        ]),
        parse_mode="HTML"
    )
    await callback.answer()

async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    asyncio.run(main())

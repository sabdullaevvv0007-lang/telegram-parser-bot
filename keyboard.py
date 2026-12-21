
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔎 Начать поиск")],
        [KeyboardButton(text="📱 Категории"), KeyboardButton(text="🌐 Площадки")],
        [KeyboardButton(text="💰 Настройки цены")],
        [KeyboardButton(text="🔔 Уведомления")],
        [KeyboardButton(text="ℹ️ Помощь")]
    ],
    resize_keyboard=True
)

categories_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 iPhone и Apple")],
        [KeyboardButton(text="💻 Ноутбуки и компьютеры")],
        [KeyboardButton(text="🛠 Электроинструмент")],
        [KeyboardButton(text="🏠 Бытовая техника")],
        [KeyboardButton(text="⬅️ Назад")]
    ],
    resize_keyboard=True
)

platforms_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Авито"), KeyboardButton(text="Юла")],
        [KeyboardButton(text="Дром"), KeyboardButton(text="Другие")],
        [KeyboardButton(text="⬅️ Назад")]
    ],
    resize_keyboard=True
)

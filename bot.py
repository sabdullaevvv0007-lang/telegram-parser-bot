
import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboard import (
    main_keyboard,
    categories_keyboard,
    platforms_keyboard
)
from search import save_search, get_search, clear_search

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

waiting_for_product = set()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! 👋\n\n"
        "Я твой помощник по поиску выгодных объявлений.\n"
        "Выбирай нужный раздел:",
        reply_markup=main_keyboard
    )


@dp.message(F.text == "📱 Категории")
async def categories(message: Message):
    await message.answer(
        "Выбери категорию товаров:",
        reply_markup=categories_keyboard
    )


@dp.message(F.text == "🌐 Площадки")
async def platforms(message: Message):
    await message.answer(
        "Выбери площадки для поиска:",
        reply_markup=platforms_keyboard
    )


@dp.message(F.text == "🔎 Начать поиск")
async def search(message: Message):
    waiting_for_product.add(message.from_user.id)
    await message.answer(
        "Напиши название товара или конкретную модель.\n\n"
        "Например: iPhone 13 Pro 256 GB"
    )


@dp.message(F.text == "💰 Настройки цены")
async def price(message: Message):
    await message.answer(
        "Минимальный порог выгоды сейчас составляет 20%."
    )


@dp.message(F.text == "🔔 Уведомления")
async def notifications(message: Message):
    await message.answer(
        "Уведомления будут приходить только по подходящим объявлениям."
    )


@dp.message(F.text == "ℹ️ Помощь")
async def help_command(message: Message):
    await message.answer(
        "Выбирай товар, который хочешь найти.\n"
        "Я буду готовить поиск выгодных предложений."
    )


@dp.message(F.text == "⬅️ Назад")
async def back(message: Message):
    waiting_for_product.discard(message.from_user.id)
    await message.answer(
        "Главное меню:",
        reply_markup=main_keyboard
    )


@dp.message(F.text)
async def receive_product(message: Message):
    user_id = message.from_user.id

    if user_id not in waiting_for_product:
        return

    product = message.text.strip()

    if len(product) < 2:
        await message.answer("Напиши название товара подробнее.")
        return

    save_search(user_id, product)
    waiting_for_product.discard(user_id)

    await message.answer(
        f"✅ Товар добавлен!\n\n"
        f"Твой запрос: {get_search(user_id)}\n"
        f"Порог выгоды: 20%\n\n"
        "Следующим шагом подключим поиск объявлений.",
        reply_markup=main_keyboard
    )


async def main():
    if not TOKEN:
        raise ValueError("Не задан BOT_TOKEN в Railway Variables")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

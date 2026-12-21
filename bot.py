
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

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! 👋\n\n"
        "Я твой помощник по поиску выгодных объявлений.\n"
        "Выбирай нужный раздел в меню ниже.",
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


@dp.message(F.text == "⬅️ Назад")
async def back(message: Message):
    await message.answer(
        "Главное меню:",
        reply_markup=main_keyboard
    )


@dp.message(F.text == "🔎 Начать поиск")
async def search(message: Message):
    await message.answer(
        "Поиск пока настраивается. Скоро здесь появятся объявления!"
    )


@dp.message(F.text == "💰 Настройки цены")
async def price(message: Message):
    await message.answer(
        "Настройки цены скоро будут доступны."
    )


@dp.message(F.text == "🔔 Уведомления")
async def notifications(message: Message):
    await message.answer(
        "Уведомления будут приходить только по подходящим объявлениям."
    )


@dp.message(F.text == "ℹ️ Помощь")
async def help_command(message: Message):
    await message.answer(
        "Выбирай категорию, площадки и настройки цены.\n"
        "Я буду присылать подходящие предложения."
    )


async def main():
    if not TOKEN:
        raise ValueError("Не задан BOT_TOKEN в Railway Variables")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

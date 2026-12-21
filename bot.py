
import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! 👋\n\n"
        "Я бот для поиска выгодных объявлений.\n"
        "Скоро здесь появится поиск по Авито, Юле, Дрому и другим площадкам.\n\n"
        "Бот находится в тестовом режиме."
    )


async def main():
    if not TOKEN:
        raise ValueError("Не задан BOT_TOKEN в Railway Variables")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

import asyncio
import os
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import FSInputFile

from game import Gallows
from random_word import getRandomWord

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()
games = {}


@dp.message(CommandStart())
async def command_start(message):
    builder = InlineKeyboardBuilder()

    for i in range(1, 5):
        builder.button(text=f"{i}", callback_data=f"mode_{i}")

    builder.adjust(1)

    await message.answer(f"""Привіт, {message.from_user.full_name}!
Вітаю у грі шибениця!
Твоє завдання - відгадати слово, яке я загадав. У тебе є 6 спроб. Кожна невдала спроба наближає тебе до шибениці. Удачі!

Обери складність""", reply_markup=builder.as_markup())


@dp.callback_query(F.data.startswith("mode_"))
async def select_mode(callback):
    mode = callback.data.split("_")[1]
    id = callback.from_user.id

    await callback.answer()

    word = getRandomWord(mode)
    games[id] = Gallows(word, mode)

    await callback.message.answer(f"""Ти обрала складність {mode}! Починаємо гру...
{games[id].format_word("_")}
Твоя літера?""")


@dp.message(F.text)
async def letter_attempt(message):
    id = message.from_user.id
    drop = games.get(id)
    letter = message.text

    result = drop.guess(letter)
    await message.answer(result)

    if drop.word in result:
        await message.answer("Щоб зіграти ще раз, натисни /start")
    

async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
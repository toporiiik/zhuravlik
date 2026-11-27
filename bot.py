import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = "ТОКЕН_ОТ_BOTFATHER"
APP_URL = "https://ВАШ-САЙТ/zorkiy-ct.html"  # HTTPS-адрес, где лежит файл мини-аппа

bot = Bot(TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(m: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text="Открыть Зоркий", web_app=WebAppInfo(url=APP_URL))
    ]])
    await m.answer("Привет! Здесь ты готовишься к ЦТ: задания, предметы, прогресс.", reply_markup=kb)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

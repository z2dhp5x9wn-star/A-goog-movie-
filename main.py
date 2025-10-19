from aiogram import Bot, Dispatcher, types
import asyncio
import os

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start_handler(message: types.Message):
    await message.answer('Welcome to Luci Bot!')

async def main():
    await dp.start_polling()

if __name__ == '__main__':
    asyncio.run(main())
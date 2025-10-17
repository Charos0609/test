import asyncio
from aiogram import Bot, Dispatcher

from handlers.books import router as books_router
from handlers.books import router as books_router

# books.py dan router import qilindi

TOKEN = "7845087160:AAFlUZ01AtRPQxwS_AyB31SxkEjqh0cckJw"

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(books_router)

    print("Bot ishga tushdi!")

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

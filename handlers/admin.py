from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command

# Router yaratamiz
admin_router = Router()

# Bu yerga o'z Telegram ID'ingizni yozing
ADMIN_ID = 123456789  # <-- Buni @userinfobot dan olingan ID bilan almashtiring

# /add_book komandasi faqat admin foydalanuvchiga ishlaydi
@admin_router.message(Command("add_book"), F.from_user.id == ADMIN_ID)
async def add_book_handler(message: Message):
    await message.answer("📚 Yangi kitob qo‘shish funksiyasi hali ishlab chiqilmoqda.")



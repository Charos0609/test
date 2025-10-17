from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.filters import Command

router = Router()


BOOKS = {
    "fantastika": [
        {"title": "Hobbit", "author": "J.R.R. Tolkien"},
        {"title": "Yulduzlar urushi", "author": "George Lucas"},
        {"title": "Marslik", "author": "Andy Weir"},
        {"title": "Endi va doim", "author": "Isaac Asimov"},
        {"title": "Yulduzlar orasida", "author": "Arthur C. Clarke"},
        {"title": "Vaqt mashinasi", "author": "H.G. Wells"},
        {"title": "Frankenstein", "author": "Mary Shelley"},
        {"title": "Dunyo oxiri", "author": "Philip K. Dick"},
        {"title": "Galaktika safari", "author": "Douglas Adams"},
        {"title": "Qora tuynuk", "author": "Stephen Hawking"}
    ],
    "drama": [
        {"title": "Anna Karenina", "author": "Lev Tolstoy"},
        {"title": "Otamdan qolgan dalalar", "author": "Tohir Malik"},
        {"title": "Shum bola", "author": "G'ofur G'ulom"},
        {"title": "Hamlet", "author": "William Shakespeare"},
        {"title": "Otello", "author": "William Shakespeare"},
        {"title": "Romeo va Julieta", "author": "William Shakespeare"},
        {"title": "Makbet", "author": "William Shakespeare"},
        {"title": "Qasos", "author": "Fayzulla Xo‘jayev"},
        {"title": "Maktab yodnomasi", "author": "Anvar Obidjon"},
        {"title": "Boshqa dunyo", "author": "Abdulla Qahhor"}
    ],
    "ilmiy": [
        {"title": "Qisqa vaqt tarixi", "author": "Stephen Hawking"},
        {"title": "Koinot mo‘jizalari", "author": "Carl Sagan"},
        {"title": "Nisbiylik nazariyasi", "author": "Albert Einstein"},
        {"title": "Fizika asoslari", "author": "Richard Feynman"},
        {"title": "Kimyo sirlari", "author": "Marie Curie"},
        {"title": "Matematika dunyosi", "author": "Isaac Newton"},
        {"title": "Genetika kitobi", "author": "Gregor Mendel"},
        {"title": "Robototexnika", "author": "Isaac Asimov"},
        {"title": "Sun’iy intellekt", "author": "Stuart Russell"},
        {"title": "Astronomiya", "author": "Edwin Hubble"}
    ],
    "badiiy": [
        {"title": "O‘tkan kunlar", "author": "Abdulla Qodiriy"},
        {"title": "Mehrobdan chayon", "author": "Abdulla Qodiriy"},
        {"title": "Qizil olma", "author": "Pirimqul Qodirov"},
        {"title": "Shahzoda va badbaht", "author": "Mark Tven"},
        {"title": "Kechgan kecha", "author": "Abdulla Qahhor"},
        {"title": "Qo‘shiqchilar", "author": "Said Ahmad"},
        {"title": "Qo‘rquvlar", "author": "Erkin Vohidov"},
        {"title": "Yulduzli tunlar", "author": "Chingiz Aytmatov"},
        {"title": "Tong yulduzi", "author": "Said Ahmad"},
        {"title": "Bahor shamoli", "author": "Said Ahmad"}
    ]
}

@router.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Salom! Kitob tavsiya botiga xush kelibsiz.\n"
        "Janrlar ro'yxatini ko'rish uchun /genres komandasini yuboring."
    )

@router.message(Command("genres"))
async def genres_handler(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📘 Fantastika", callback_data="genre_fantastika")],
        [InlineKeyboardButton(text="🎭 Drama", callback_data="genre_drama")],
        [InlineKeyboardButton(text="🧪 Ilmiy", callback_data="genre_ilmiy")],
        [InlineKeyboardButton(text="📖 Badiiy", callback_data="genre_badiiy")],
    ])
    await message.answer("Quyidagi janrlardan birini tanlang:", reply_markup=keyboard)

@router.callback_query(F.data.startswith("genre_"))
async def genre_selected(callback: CallbackQuery):
    genre_key = callback.data.split("_")[1]
    books = BOOKS.get(genre_key, [])

    if books:
        text = f"📚 <b>{genre_key.capitalize()}</b> janridagi mashhur kitoblar:\n\n"
        for i, book in enumerate(books[:10], start=1):
            text += f"{i}. {book['title']} — <i>{book['author']}</i>\n"
    else:
        text = "Bu janrda kitoblar topilmadi."

    await callback.message.answer(text, parse_mode="HTML")
    await callback.answer()


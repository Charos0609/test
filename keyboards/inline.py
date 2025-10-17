from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def genres_keyboard(genres):
    keyboard = InlineKeyboardMarkup(row_width=2)
    for genre in genres:
        keyboard.insert(InlineKeyboardButton(text=genre.name, callback_data=f"genre_{genre.id}"))
    return keyboard

def books_keyboard(books):
    keyboard = InlineKeyboardMarkup(row_width=1)
    for book in books:
        keyboard.insert(InlineKeyboardButton(text=book.title, callback_data=f"book_{book.id}"))
    return keyboard

def book_detail_keyboard(book_id, is_favorite=False):
    keyboard = InlineKeyboardMarkup()
    if not is_favorite:
        keyboard.add(InlineKeyboardButton(text="Sevimlarga qo‘shish ❤️", callback_data=f"fav_add_{book_id}"))
    else:
        keyboard.add(InlineKeyboardButton(text="Sevimlardan o‘chirish ❌", callback_data=f"fav_remove_{book_id}"))
    return keyboard


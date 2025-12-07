from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

qiuu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="", callback_data="")],
    [InlineKeyboardButton(text="", callback_data="")]
])
main_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="")],
    [KeyboardButton(text="")]
], resize_keyboard=True)
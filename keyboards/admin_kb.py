"""Admin keyboards"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from locales import get_text

def get_admin_menu_keyboard(language: str):
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text=get_text(language, "btn_bot_settings"))],
        [KeyboardButton(text=get_text(language, "btn_statistics"))],
        [KeyboardButton(text=get_text(language, "btn_users"))],
        [KeyboardButton(text=get_text(language, "btn_channels"))],
        [KeyboardButton(text=get_text(language, "btn_broadcast"))],
        [KeyboardButton(text=get_text(language, "btn_back"))],
    ], resize_keyboard=True)


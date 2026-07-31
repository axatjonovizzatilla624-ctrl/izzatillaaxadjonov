"""User keyboards"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from locales import get_text

def get_language_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang_uz"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
            InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
        ]
    ])

def get_main_menu_keyboard(language: str):
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text=get_text(language, "btn_create_bot"))],
        [KeyboardButton(text=get_text(language, "btn_my_bots"))],
        [KeyboardButton(text=get_text(language, "btn_premium")), KeyboardButton(text=get_text(language, "btn_vip"))],
        [KeyboardButton(text=get_text(language, "btn_profile")), KeyboardButton(text=get_text(language, "btn_help"))],
    ], resize_keyboard=True)

def get_back_keyboard(language: str):
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=get_text(language, "btn_back"))]], resize_keyboard=True)


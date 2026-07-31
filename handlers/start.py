"""Start command handler"""
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from database.db import create_user, set_user_language
from keyboards.user_kb import get_language_keyboard, get_main_menu_keyboard
from locales import get_text

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, **kwargs):
    user_id = message.from_user.id
    username = message.from_user.username or "user"
    await create_user(user_id, username)
    await message.answer(get_text("uz", "start"), reply_markup=get_language_keyboard())

@router.callback_query(F.data.startswith("lang_"))
async def handle_language_selection(callback: CallbackQuery, **kwargs):
    user_id = callback.from_user.id
    language = callback.data.replace("lang_", "")
    await set_user_language(user_id, language)
    await callback.answer()
    await callback.message.edit_text(get_text(language, "language_selected"))
    await callback.message.answer(get_text(language, "main_menu"), reply_markup=get_main_menu_keyboard(language))


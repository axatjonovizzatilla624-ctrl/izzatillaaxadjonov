"""Help handler"""
from aiogram import Router, F, types
from locales import get_text

router = Router()

@router.message(F.text, lambda message, language: message.text == get_text(language, "btn_help"))
async def show_help(message: types.Message, language: str, **kwargs):
    await message.answer(get_text(language, "help"))


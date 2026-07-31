"""Admin panel (Super Admin only)"""
from aiogram import Router, F, types
from config import SUPER_ADMIN_ID
from keyboards.admin_kb import get_admin_menu_keyboard
from locales import get_text

router = Router()

@router.message(F.text, lambda message, language: message.text == get_text(language, "btn_back"))
async def admin_panel(message: types.Message, language: str, **kwargs):
    if message.from_user.id != SUPER_ADMIN_ID:
        await message.answer(get_text(language, "admin_only"))
        return
    await message.answer(get_text(language, "admin_menu"), reply_markup=get_admin_menu_keyboard(language))


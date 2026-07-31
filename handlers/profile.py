"""User profile"""
from aiogram import Router, F, types
from database.db import get_user
from utils.helpers import format_date
from locales import get_text

router = Router()

@router.message(F.text, lambda message, language: message.text == get_text(language, "btn_profile"))
async def show_profile(message: types.Message, language: str, **kwargs):
    user = await get_user(message.from_user.id)
    if not user:
        await message.answer("❌ Profile not found")
        return
    
    profile_text = get_text(
        language, "profile",
        user_id=user['user_id'],
        username=message.from_user.username or "N/A",
        tariff=user['tariff'],
        created_at=format_date(user['created_at'])
    )
    await message.answer(profile_text)


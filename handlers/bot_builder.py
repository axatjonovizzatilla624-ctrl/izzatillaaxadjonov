"""Bot creation handler"""
from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database.db import create_bot, get_user_bots
from utils.validators import validate_bot_token
from keyboards.user_kb import get_back_keyboard
from locales import get_text

router = Router()

class BotCreation(StatesGroup):
    waiting_for_token = State()

@router.message(F.text, lambda message, language: message.text == get_text(language, "btn_create_bot"))
async def start_bot_creation(message: types.Message, state: FSMContext, language: str, **kwargs):
    await state.set_state(BotCreation.waiting_for_token)
    await message.answer(get_text(language, "ask_token"), reply_markup=get_back_keyboard(language))

@router.message(BotCreation.waiting_for_token)
async def process_token(message: types.Message, state: FSMContext, language: str, **kwargs):
    token = message.text.strip()
    
    if token == get_text(language, "btn_back"):
        await state.clear()
        return
    
    is_valid, result = await validate_bot_token(token)
    
    if not is_valid:
        await message.answer(get_text(language, "token_invalid"))
        return
    
    bot_username = result
    existing_bots = await get_user_bots(message.from_user.id)
    for bot in existing_bots:
        if bot['bot_token'] == token:
            await message.answer(get_text(language, "bot_already_exists"))
            await state.clear()
            return
    
    try:
        await create_bot(message.from_user.id, token, bot_username)
        await message.answer(get_text(language, "token_valid"))
    except Exception as e:
        await message.answer(f"❌ Error: {str(e)}")
    
    await state.clear()


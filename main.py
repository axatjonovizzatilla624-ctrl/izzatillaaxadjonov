"""
Telegram Bot Builder — Main entry point
Powered by aiogram 3.x + aiosqlite
"""
import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN, SUPER_ADMIN_ID, ADMIN_USERNAME
from database.db import init_db
from middlewares.language import LanguageMiddleware
from middlewares.subscription import SubscriptionMiddleware
from handlers import start, admin, bot_builder, profile, help
from bot_runner.bot_manager import bot_manager

# ── Logging ─────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout,
)
logger = logging.getLogger("bot_builder")

async def main() -> None:
    """Main function"""
    # Initialize database
    await init_db()
    logger.info("✅ Database initialized")
    
    # Create bot and dispatcher
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=MemoryStorage())
    
    # ── Register middlewares ────────────────────────────────────────────────
    dp.update.middleware(LanguageMiddleware())
    dp.update.middleware(SubscriptionMiddleware())
    
    # ── Register routers ────────────────────────────────────────────────────
    dp.include_router(start.router)
    dp.include_router(bot_builder.router)
    dp.include_router(profile.router)
    dp.include_router(help.router)
    dp.include_router(admin.router)
    
    # ── Start all bots from database ────────────────────────────────────────
    await bot_manager.start_all_from_db()
    logger.info(f"🤖 Running sub-bots: {bot_manager.running_count}")
    
    # ── Notify admin on startup ─────────────────────────────────────────────
    try:
        await bot.send_message(
            SUPER_ADMIN_ID,
            f"✅ <b>Bot Builder ishga tushdi!</b>\n\n"
            f"👤 Admin: @{ADMIN_USERNAME}\n"
            f"🔐 Super Admin ID: <code>{SUPER_ADMIN_ID}</code>\n"
            f"🤖 Ishlaydigan sub-botlar: <b>{bot_manager.running_count}</b>",
        )
    except Exception as e:
        logger.warning(f"Cannot send startup message: {e}")
    
    # ── Start polling ───────────────────────────────────────────────────────
    logger.info(f"🚀 Polling started | Admin: @{ADMIN_USERNAME}")
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())

if __name__ == "__main__":
    asyncio.run(main())


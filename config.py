"""
Configuration management with environment variables
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ── Bot Configuration ───────────────────────────────────────────────────────
BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN is not set in .env file!")

SUPER_ADMIN_ID: int = int(os.getenv("SUPER_ADMIN_ID", "0"))
ADMIN_USERNAME: str = os.getenv("ADMIN_USERNAME", "admin")

# ── Database Configuration ──────────────────────────────────────────────────
DB_PATH: str = os.getenv("DB_PATH", "data/bot_builder.db")
os.makedirs(os.path.dirname(DB_PATH) if os.path.dirname(DB_PATH) else ".", exist_ok=True)

# ── Tariff Configuration ────────────────────────────────────────────────────
TARIFF_PRICES = {
    "premium": {"monthly": 10_000, "yearly": 100_000},
    "vip": {"monthly": 25_000, "yearly": 250_000},
}

TARIFF_LIMITS = {
    "free": {
        "bots_total": 3,
        "daily_actions": 5,
        "other_actions": 1,
    },
    "premium": {
        "bots_total": 15,
        "daily_actions": 15,
        "other_actions": 15,
    },
    "vip": {
        "bots_total": -1,
        "daily_actions": -1,
        "other_actions": -1,
    },
}

TARIFF_LABELS = {
    "free": {"uz": "🆓 Bepul", "ru": "🆓 Бесплатно", "en": "🆓 Free"},
    "premium": {"uz": "💎 Premium", "ru": "💎 Премиум", "en": "💎 Premium"},
    "vip": {"uz": "👑 VIP", "ru": "👑 VIP", "en": "👑 VIP"},
}

# ── Webhook Configuration (for Railway) ────────────────────────────────────
WEBHOOK_HOST: str = os.getenv("WEBHOOK_HOST", "")
WEBHOOK_PORT: int = int(os.getenv("WEBHOOK_PORT", "8000"))


# 🤖 Telegram Bot Builder

Professional Telegram Bot Builder qo'lga kiritilgan aiogram 3.x asosida.

## ✨ Features

- 🌐 **Tillar**: O'zbekcha, Русский, English
- 🔐 **Admin Panel**: Super Admin-only dashboard
- 💾 **SQLite Database**: User va bot management
- 💎 **Tarifflar**: Free, Premium, VIP
- 🎯 **Bot Creation**: BotFather tokenini qabul qilish

## 🚀 Quick Start

```bash
pip install -r requirements.txt
export BOT_TOKEN="YOUR_TOKEN"
export SUPER_ADMIN_ID="123456789"
export ADMIN_USERNAME="your_username"
python main.py
```

## 📝 Environment Variables

```env
BOT_TOKEN=YOUR_BOT_TOKEN
SUPER_ADMIN_ID=YOUR_ADMIN_ID
ADMIN_USERNAME=your_username
DB_PATH=data/bot_builder.db
```

## 📁 Project Structure

```
telegram-bot-builder/
├── main.py              # Entry point
├── config.py            # Configuration
├── requirements.txt     # Dependencies
├── database/            # SQLite operations
├── handlers/            # Message handlers
├── keyboards/           # Telegram keyboards
├── locales/             # Multi-language support
├── middlewares/         # FSM & language middleware
├── utils/               # Validators & helpers
└── bot_runner/          # Bot management
```

## 🔗 Repository

GitHub: [axatjonovizzatilla624-ctrl/izzatillaaxadjonov](https://github.com/axatjonovizzatilla624-ctrl/izzatillaaxadjonov)

## 📄 License

MIT


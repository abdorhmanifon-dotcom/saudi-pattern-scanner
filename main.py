import os

from telegram_sender import send_message


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")


send_message(
    BOT_TOKEN,
    CHAT_ID,
    "🚀 تم تشغيل Saudi Pattern Scanner بنجاح من GitHub"
)

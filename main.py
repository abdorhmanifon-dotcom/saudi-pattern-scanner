import os

from chart_generator import create_test_chart
from telegram_sender import send_photo


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

chart_path = create_test_chart()

send_photo(
    BOT_TOKEN,
    CHAT_ID,
    chart_path,
    "📈 أول شارت تجريبي من Saudi Pattern Scanner"
)

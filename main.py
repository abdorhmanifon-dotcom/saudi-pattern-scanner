import os

from stock_data import get_stock_data
from chart_generator import create_stock_chart
from telegram_sender import send_photo


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

df = get_stock_data("1120.SR")

chart_path = create_stock_chart(df)

send_photo(
    BOT_TOKEN,
    CHAT_ID,
    chart_path,
    "📈 الراجحي 1120\n\nنسخة محسنة من الشارت"
)

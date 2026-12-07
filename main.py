import os

from stock_data import get_stock_data
from patterns.fake_breakout import detect_fake_breakout
from patterns.double_bottom import detect_double_bottom

from chart_generator import create_stock_chart
from telegram_sender import send_photo


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

df = get_stock_data("1120.SR")

# فحص النماذج
fake_breakout = detect_fake_breakout(df)

double_bottom = detect_double_bottom(df)

# اختيار أول نموذج متوفر
pattern = None
pattern_name = ""

if fake_breakout["detected"]:
    pattern = fake_breakout
    pattern_name = "Fake Breakout"

elif double_bottom["detected"]:
    pattern = double_bottom
    pattern_name = "Double Bottom"

# إنشاء الشارت
chart_path = create_stock_chart(
    df,
    pattern
)

# رسالة التليجرام
caption = "📈 ALRAJHI (1120)"

if pattern:

    caption += (
        f"\n\n🚨 {pattern_name}"
        f"\nConfidence: {pattern['confidence']}%"
    )

send_photo(
    BOT_TOKEN,
    CHAT_ID,
    chart_path,
    caption
)

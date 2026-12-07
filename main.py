import os

from stock_data import get_stock_data
from patterns.fake_breakout import detect_fake_breakout
from patterns.double_bottom import detect_double_bottom

from chart_generator import create_stock_chart
from telegram_sender import send_photo

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

# تحميل البيانات
df = get_stock_data("1120.SR")

# النماذج
fake_breakout = detect_fake_breakout(df)
double_bottom = detect_double_bottom(df)

pattern = None
pattern_name = ""

# الأولوية للقاع المزدوج
if double_bottom["detected"]:
    pattern = double_bottom
    pattern_name = "DOUBLE BOTTOM"

elif fake_breakout["detected"]:
    pattern = fake_breakout
    pattern_name = "FAKE BREAKOUT"

# إنشاء الشارت
chart_path = create_stock_chart(
    df,
    pattern
)

# نص التنبيه
caption = "📈 ALRAJHI (1120)"

if pattern:

    caption += (
        f"\n\n🚨 {pattern_name}"
        f"\nConfidence: {pattern['confidence']}%"
    )

# إرسال التنبيه
send_photo(
    BOT_TOKEN,
    CHAT_ID,
    chart_path,
    caption
)

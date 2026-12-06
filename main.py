import os

from stock_data import get_stock_data
from patterns.fake_breakout import detect_fake_breakout
from chart_generator import create_stock_chart
from telegram_sender import send_photo


BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

# جلب البيانات
df = get_stock_data("1120.SR")

# فحص النموذج
pattern = detect_fake_breakout(df)

# إنشاء الشارت
chart_path = create_stock_chart(
    df,
    pattern
)

# نص الرسالة
caption = "📈 الراجحي (1120)"

if pattern["detected"]:
    caption += (
        f"\n\n🚨 Fake Breakout"
        f"\nالثقة: {pattern['confidence']}%"
        f"\nالمقاومة: {pattern['resistance']:.2f}"
    )

# إرسال الصورة
send_photo(
    BOT_TOKEN,
    CHAT_ID,
    chart_path,
    caption
)

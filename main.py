from stock_data import get_stock_data
from patterns.fake_breakout import detect_fake_breakout

df = get_stock_data("1120.SR")

result = detect_fake_breakout(df)

print(result)

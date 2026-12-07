from stock_data import get_stock_data
from patterns.fake_breakout import detect_fake_breakout

df = get_stock_data("1120.SR")

pattern = detect_fake_breakout(df)

print(pattern)

if pattern["detected"]:
    print("INDEX:", pattern["index"])
    print("ROWS:", len(df))

from stock_data import get_stock_data
from patterns.double_bottom import detect_double_bottom

df = get_stock_data("1120.SR")

result = detect_double_bottom(df)

print(result)
